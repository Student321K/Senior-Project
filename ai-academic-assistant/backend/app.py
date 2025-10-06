from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from flask_cors import CORS
import os
from dotenv import load_dotenv
import pymysql
from werkzeug.utils import secure_filename
import PyPDF2
import io
import openai
from datetime import datetime
import json

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'your-secret-key-here')
CORS(app)

# Configuration
UPLOAD_FOLDER = 'frontend/static/uploads'
ALLOWED_EXTENSIONS = {'pdf'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# OpenAI configuration
openai.api_key = os.getenv('OPENAI_API_KEY')

# Database configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_NAME', 'ai_academic_assistant'),
    'charset': 'utf8mb4'
}

def get_db_connection():
    """Create database connection"""
    try:
        connection = pymysql.connect(**DB_CONFIG)
        return connection
    except Exception as e:
        print(f"Database connection error: {e}")
        return None

def init_database():
    """Initialize database tables"""
    connection = get_db_connection()
    if not connection:
        return False
    
    try:
        with connection.cursor() as cursor:
            # Create files table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS files (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    filename VARCHAR(255) NOT NULL,
                    original_filename VARCHAR(255) NOT NULL,
                    upload_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                    file_path VARCHAR(500) NOT NULL,
                    extracted_text LONGTEXT,
                    summary LONGTEXT,
                    user_id INT DEFAULT 1
                )
            """)
            
            # Create chat_messages table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS chat_messages (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    file_id INT,
                    message TEXT NOT NULL,
                    response TEXT NOT NULL,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (file_id) REFERENCES files(id)
                )
            """)
            
            # Create quiz_questions table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS quiz_questions (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    file_id INT,
                    question TEXT NOT NULL,
                    options JSON NOT NULL,
                    correct_answer VARCHAR(10) NOT NULL,
                    explanation TEXT,
                    created_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (file_id) REFERENCES files(id)
                )
            """)
            
            # Create quiz_results table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS quiz_results (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    file_id INT,
                    user_answers JSON NOT NULL,
                    score INT NOT NULL,
                    total_questions INT NOT NULL,
                    completed_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (file_id) REFERENCES files(id)
                )
            """)
            
        connection.commit()
        print("Database initialized successfully")
        return True
    except Exception as e:
        print(f"Database initialization error: {e}")
        return False
    finally:
        connection.close()

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_pdf(file_path):
    """Extract text from PDF file"""
    try:
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
        return text.strip()
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
        return None

def generate_summary(text):
    """Generate AI summary of the text"""
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an academic assistant. Summarize the following text into clear, structured notes that would help a university student understand the key concepts."},
                {"role": "user", "content": f"Please summarize this academic content:\n\n{text[:4000]}"}  # Limit to 4000 chars
            ],
            max_tokens=1000,
            temperature=0.3
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error generating summary: {e}")
        return "Error generating summary. Please check your OpenAI API key."

def generate_quiz_questions(text, num_questions=5):
    """Generate multiple choice questions from the text"""
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": f"Generate {num_questions} multiple choice questions based on the following academic content. Return the response as a JSON array with each question having: question, options (array of 4 options), correct_answer (A, B, C, or D), and explanation."},
                {"role": "user", "content": f"Generate quiz questions from this content:\n\n{text[:3000]}"}  # Limit to 3000 chars
            ],
            max_tokens=1500,
            temperature=0.5
        )
        
        # Parse JSON response
        questions_data = json.loads(response.choices[0].message.content)
        return questions_data
    except Exception as e:
        print(f"Error generating quiz questions: {e}")
        return []

def chat_with_ai(text, user_message):
    """Generate AI response based on uploaded content and user question"""
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": f"You are an academic assistant. Answer questions based on the following content. If the question is not related to the content, politely explain that you can only help with questions about the uploaded material.\n\nContent:\n{text[:3000]}"},
                {"role": "user", "content": user_message}
            ],
            max_tokens=500,
            temperature=0.3
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error in AI chat: {e}")
        return "I'm sorry, I'm having trouble processing your request. Please check your OpenAI API key."

# Routes
@app.route('/')
def home():
    """Home page"""
    return render_template('index.html')

@app.route('/upload')
def upload_page():
    """Upload page"""
    return render_template('upload.html')

@app.route('/chat')
def chat_page():
    """Chat page"""
    return render_template('chat.html')

@app.route('/quiz')
def quiz_page():
    """Quiz page"""
    return render_template('quiz.html')

@app.route('/api/upload', methods=['POST'])
def upload_file():
    """Handle file upload and processing"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        unique_filename = f"{timestamp}_{filename}"
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        
        # Create uploads directory if it doesn't exist
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        
        # Save file
        file.save(file_path)
        
        # Extract text from PDF
        extracted_text = extract_text_from_pdf(file_path)
        if not extracted_text:
            return jsonify({'error': 'Could not extract text from PDF'}), 400
        
        # Generate summary
        summary = generate_summary(extracted_text)
        
        # Save to database
        connection = get_db_connection()
        if connection:
            try:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        INSERT INTO files (filename, original_filename, file_path, extracted_text, summary)
                        VALUES (%s, %s, %s, %s, %s)
                    """, (unique_filename, filename, file_path, extracted_text, summary))
                    file_id = cursor.lastrowid
                connection.commit()
                
                return jsonify({
                    'success': True,
                    'file_id': file_id,
                    'filename': filename,
                    'summary': summary
                })
            except Exception as e:
                print(f"Database error: {e}")
                return jsonify({'error': 'Database error'}), 500
            finally:
                connection.close()
        else:
            return jsonify({'error': 'Database connection failed'}), 500
    
    return jsonify({'error': 'Invalid file type'}), 400

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat with AI"""
    data = request.get_json()
    file_id = data.get('file_id')
    message = data.get('message')
    
    if not file_id or not message:
        return jsonify({'error': 'Missing file_id or message'}), 400
    
    # Get file content from database
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT extracted_text FROM files WHERE id = %s", (file_id,))
            result = cursor.fetchone()
            
            if not result:
                return jsonify({'error': 'File not found'}), 404
            
            text = result[0]
            ai_response = chat_with_ai(text, message)
            
            # Save chat message to database
            cursor.execute("""
                INSERT INTO chat_messages (file_id, message, response)
                VALUES (%s, %s, %s)
            """, (file_id, message, ai_response))
            connection.commit()
            
            return jsonify({
                'success': True,
                'response': ai_response
            })
    except Exception as e:
        print(f"Chat error: {e}")
        return jsonify({'error': 'Chat processing failed'}), 500
    finally:
        connection.close()

@app.route('/api/generate-quiz', methods=['POST'])
def generate_quiz():
    """Generate quiz questions for a file"""
    data = request.get_json()
    file_id = data.get('file_id')
    
    if not file_id:
        return jsonify({'error': 'Missing file_id'}), 400
    
    # Get file content from database
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT extracted_text FROM files WHERE id = %s", (file_id,))
            result = cursor.fetchone()
            
            if not result:
                return jsonify({'error': 'File not found'}), 404
            
            text = result[0]
            questions = generate_quiz_questions(text)
            
            if not questions:
                return jsonify({'error': 'Could not generate quiz questions'}), 500
            
            # Save questions to database
            for question in questions:
                cursor.execute("""
                    INSERT INTO quiz_questions (file_id, question, options, correct_answer, explanation)
                    VALUES (%s, %s, %s, %s, %s)
                """, (file_id, question['question'], json.dumps(question['options']), 
                      question['correct_answer'], question.get('explanation', '')))
            
            connection.commit()
            
            return jsonify({
                'success': True,
                'questions': questions
            })
    except Exception as e:
        print(f"Quiz generation error: {e}")
        return jsonify({'error': 'Quiz generation failed'}), 500
    finally:
        connection.close()

@app.route('/api/files')
def get_files():
    """Get list of uploaded files"""
    connection = get_db_connection()
    if not connection:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id, original_filename, upload_date, summary
                FROM files ORDER BY upload_date DESC
            """)
            files = cursor.fetchall()
            
            file_list = []
            for file in files:
                file_list.append({
                    'id': file[0],
                    'filename': file[1],
                    'upload_date': file[2].strftime('%Y-%m-%d %H:%M'),
                    'summary': file[3][:200] + '...' if len(file[3]) > 200 else file[3]
                })
            
            return jsonify({'files': file_list})
    except Exception as e:
        print(f"Error fetching files: {e}")
        return jsonify({'error': 'Failed to fetch files'}), 500
    finally:
        connection.close()

if __name__ == '__main__':
    # Initialize database
    init_database()
    
    # Run the app
    app.run(debug=True, host='0.0.0.0', port=5000)