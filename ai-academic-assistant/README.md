# AI Academic Assistant

A comprehensive full-stack web application that helps university students process, understand, and interact with their academic materials using AI technology.

## 🚀 Features

### Core Functionality
- **PDF Upload & Processing**: Upload lecture materials, research papers, or textbooks
- **AI-Powered Summaries**: Get instant, structured summaries of uploaded content
- **Interactive Chat**: Ask questions about your materials and get detailed AI responses
- **Quiz Generation**: Generate multiple-choice questions to test your understanding
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices

### Technical Features
- **Modern UI**: Built with Bootstrap 5 for a clean, professional interface
- **RESTful API**: Well-structured backend with proper error handling
- **Database Integration**: MySQL database for persistent data storage
- **File Management**: Secure file upload and storage system
- **Real-time Feedback**: Progress indicators and user notifications

## 🛠️ Tech Stack

### Frontend
- **HTML5**: Semantic markup structure
- **CSS3**: Custom styling with animations and responsive design
- **Bootstrap 5**: UI framework for responsive components
- **JavaScript (jQuery)**: Interactive functionality and API communication
- **Font Awesome**: Icons and visual elements

### Backend
- **Python 3.8+**: Core programming language
- **Flask**: Lightweight web framework
- **PyPDF2**: PDF text extraction
- **OpenAI API**: AI-powered content processing
- **PyMySQL**: MySQL database connectivity

### Database
- **MySQL**: Relational database for data persistence
- **XAMPP**: Local development environment (optional)

## 📋 Prerequisites

Before setting up the application, ensure you have:

1. **Python 3.8 or higher**
2. **MySQL Server** (or XAMPP for local development)
3. **OpenAI API Key** (get one from [OpenAI](https://platform.openai.com/))
4. **Git** (for cloning the repository)

## 🔧 Installation & Setup

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd ai-academic-assistant
```

### Step 2: Install Python Dependencies
```bash
# Install required packages
pip install -r requirements/requirements.txt

# Or use the installation script
chmod +x requirements/install_requirements.sh
./requirements/install_requirements.sh
```

### Step 3: Database Setup

#### Option A: Using XAMPP (Recommended for beginners)
1. Download and install [XAMPP](https://www.apachefriends.org/)
2. Start Apache and MySQL services
3. Open phpMyAdmin (http://localhost/phpmyadmin)
4. Create a new database named `ai_academic_assistant`
5. Import the database schema:
```bash
mysql -u root -p ai_academic_assistant < requirements/database_setup.sql
```

#### Option B: Using MySQL directly
1. Install MySQL server
2. Create database:
```sql
CREATE DATABASE ai_academic_assistant;
```
3. Import schema:
```bash
mysql -u root -p ai_academic_assistant < requirements/database_setup.sql
```

### Step 4: Environment Configuration
1. Copy the environment template:
```bash
cp .env.example .env
```

2. Edit `.env` file with your configuration:
```env
# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Database Configuration
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=ai_academic_assistant

# Flask Configuration
SECRET_KEY=your_secret_key_here
```

### Step 5: Run the Application
```bash
python backend/app.py
```

The application will be available at: `http://localhost:5000`

## 📁 Project Structure

```
ai-academic-assistant/
├── frontend/                 # Frontend code
│   ├── templates/           # HTML templates
│   │   ├── base.html       # Base template
│   │   ├── index.html      # Home page
│   │   ├── upload.html     # File upload page
│   │   ├── chat.html       # AI chat interface
│   │   └── quiz.html       # Quiz generation page
│   └── static/             # Static files
│       ├── css/
│       │   └── style.css   # Custom styles
│       ├── js/
│       │   └── main.js     # JavaScript functionality
│       └── uploads/        # Uploaded PDF files
├── backend/
│   └── app.py              # Flask application
├── requirements/
│   ├── requirements.txt    # Python dependencies
│   ├── database_setup.sql  # Database schema
│   └── install_requirements.sh # Installation script
├── .env                    # Environment variables
├── .env.example           # Environment template
└── README.md              # This file
```

## 🚀 Usage Guide

### 1. Upload a PDF
1. Navigate to the Upload page
2. Click "Choose File" and select a PDF document
3. Click "Upload and Process"
4. Wait for AI processing to complete
5. View the generated summary

### 2. Chat with AI
1. Go to the Chat page
2. Select an uploaded file from the dropdown
3. Type your question about the material
4. Get instant AI responses

### 3. Generate Quiz
1. Visit the Quiz page
2. Select a file to generate questions from
3. Click "Generate Quiz"
4. Answer the multiple-choice questions
5. View detailed results with explanations

## 🔌 API Endpoints

### File Management
- `POST /api/upload` - Upload and process PDF files
- `GET /api/files` - Get list of uploaded files

### AI Features
- `POST /api/chat` - Chat with AI about uploaded content
- `POST /api/generate-quiz` - Generate quiz questions

### Example API Usage
```javascript
// Upload a file
const formData = new FormData();
formData.append('file', fileInput.files[0]);

fetch('/api/upload', {
    method: 'POST',
    body: formData
})
.then(response => response.json())
.then(data => console.log(data));

// Chat with AI
fetch('/api/chat', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json'
    },
    body: JSON.stringify({
        file_id: 1,
        message: 'What are the main concepts?'
    })
})
.then(response => response.json())
.then(data => console.log(data.response));
```

## 🗄️ Database Schema

### Tables
- **files**: Stores uploaded PDF information and extracted text
- **chat_messages**: Records AI chat conversations
- **quiz_questions**: Stores generated quiz questions
- **quiz_results**: Tracks quiz completion and scores

### Key Fields
```sql
files:
- id (Primary Key)
- filename, original_filename
- file_path, extracted_text, summary
- upload_date, user_id

chat_messages:
- id (Primary Key)
- file_id (Foreign Key)
- message, response, timestamp

quiz_questions:
- id (Primary Key)
- file_id (Foreign Key)
- question, options (JSON), correct_answer
- explanation, created_date

quiz_results:
- id (Primary Key)
- file_id (Foreign Key)
- user_answers (JSON), score, total_questions
- completed_date
```

## 🔧 Configuration Options

### Environment Variables
- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `DB_HOST`: Database host (default: localhost)
- `DB_USER`: Database username (default: root)
- `DB_PASSWORD`: Database password
- `DB_NAME`: Database name (default: ai_academic_assistant)
- `SECRET_KEY`: Flask secret key for sessions

### File Upload Settings
- Maximum file size: 16MB
- Allowed formats: PDF only
- Storage location: `frontend/static/uploads/`

## 🐛 Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Verify MySQL is running
   - Check database credentials in `.env`
   - Ensure database exists

2. **OpenAI API Error**
   - Verify API key is correct
   - Check API key has sufficient credits
   - Ensure internet connection

3. **File Upload Issues**
   - Check file size (max 16MB)
   - Verify file is PDF format
   - Ensure uploads directory exists and is writable

4. **Port Already in Use**
   - Change port in `app.py`: `app.run(port=5001)`
   - Kill existing process: `lsof -ti:5000 | xargs kill`

### Debug Mode
Enable debug mode for development:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

## 🔒 Security Considerations

- Store API keys in environment variables
- Validate file uploads (type and size)
- Sanitize user inputs
- Use HTTPS in production
- Implement proper error handling
- Regular security updates

## 🚀 Deployment

### Production Setup
1. Use a production WSGI server (Gunicorn)
2. Set up reverse proxy (Nginx)
3. Use production database
4. Configure SSL certificates
5. Set up monitoring and logging

### Docker Deployment (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements/requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "backend/app.py"]
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- OpenAI for providing the AI capabilities
- Bootstrap team for the UI framework
- Flask community for the web framework
- All contributors and testers

## 📞 Support

For support and questions:
- Create an issue in the repository
- Check the troubleshooting section
- Review the documentation

---

**Happy Learning with AI Academic Assistant! 🎓✨**