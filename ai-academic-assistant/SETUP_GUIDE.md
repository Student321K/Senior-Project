# AI Academic Assistant - Detailed Setup Guide

This guide will walk you through setting up the AI Academic Assistant step by step, with explanations for each component.

## 📋 Prerequisites Checklist

Before starting, ensure you have:

- [ ] **Python 3.8+** installed
- [ ] **MySQL** or **XAMPP** installed
- [ ] **OpenAI API Key** (free tier available)
- [ ] **Text Editor** (VS Code recommended)
- [ ] **Terminal/Command Prompt** access

## 🔧 Step-by-Step Installation

### Step 1: Verify Python Installation

Open your terminal and check Python version:
```bash
python3 --version
# Should show Python 3.8 or higher
```

If Python is not installed:
- **Windows**: Download from [python.org](https://python.org)
- **Mac**: Use Homebrew: `brew install python3`
- **Linux**: `sudo apt-get install python3 python3-pip`

### Step 2: Set Up MySQL Database

#### Option A: Using XAMPP (Easiest for beginners)

1. **Download XAMPP**
   - Go to [apachefriends.org](https://www.apachefriends.org/)
   - Download XAMPP for your operating system
   - Install following the installer instructions

2. **Start XAMPP Services**
   - Open XAMPP Control Panel
   - Start **Apache** and **MySQL** services
   - You should see green indicators

3. **Access phpMyAdmin**
   - Open browser and go to `http://localhost/phpmyadmin`
   - Click "New" to create a database
   - Name it `ai_academic_assistant`
   - Click "Create"

#### Option B: Using MySQL Directly

1. **Install MySQL**
   - **Windows**: Download MySQL Installer
   - **Mac**: `brew install mysql`
   - **Linux**: `sudo apt-get install mysql-server`

2. **Start MySQL Service**
   ```bash
   # Windows (as Administrator)
   net start mysql
   
   # Mac/Linux
   sudo systemctl start mysql
   ```

3. **Create Database**
   ```bash
   mysql -u root -p
   # Enter your password when prompted
   CREATE DATABASE ai_academic_assistant;
   EXIT;
   ```

### Step 3: Get OpenAI API Key

1. **Create OpenAI Account**
   - Go to [platform.openai.com](https://platform.openai.com/)
   - Sign up for an account
   - Verify your email

2. **Generate API Key**
   - Go to API Keys section
   - Click "Create new secret key"
   - Copy the key (starts with `sk-`)
   - **Important**: Save this key securely!

3. **Add Credits** (if needed)
   - Go to Billing section
   - Add payment method
   - Start with $5-10 for testing

### Step 4: Download and Setup Project

1. **Navigate to your desired directory**
   ```bash
   cd ~/Desktop  # or wherever you want the project
   ```

2. **The project files are already created in your workspace**
   ```bash
   cd /workspace/ai-academic-assistant
   ```

3. **Install Python Dependencies**
   ```bash
   pip3 install -r requirements/requirements.txt
   ```

   If you get permission errors:
   ```bash
   pip3 install --user -r requirements/requirements.txt
   ```

### Step 5: Configure Environment Variables

1. **Edit the .env file**
   ```bash
   nano .env
   # or use any text editor
   ```

2. **Update the configuration**
   ```env
   # OpenAI API Configuration
   OPENAI_API_KEY=sk-your-actual-api-key-here
   
   # Database Configuration
   DB_HOST=localhost
   DB_USER=root
   DB_PASSWORD=your_mysql_password
   DB_NAME=ai_academic_assistant
   
   # Flask Configuration
   SECRET_KEY=your-secret-key-here-make-it-random
   ```

3. **Generate a secret key** (optional)
   ```python
   import secrets
   print(secrets.token_hex(16))
   ```

### Step 6: Initialize Database

1. **Import the database schema**
   ```bash
   mysql -u root -p ai_academic_assistant < requirements/database_setup.sql
   ```

2. **Verify tables were created**
   ```bash
   mysql -u root -p
   USE ai_academic_assistant;
   SHOW TABLES;
   EXIT;
   ```

   You should see: `files`, `chat_messages`, `quiz_questions`, `quiz_results`

### Step 7: Test the Application

1. **Start the Flask application**
   ```bash
   python3 backend/app.py
   ```

2. **Check for errors**
   - Look for "Database initialized successfully"
   - No error messages about missing modules
   - Server should start on `http://localhost:5000`

3. **Open in browser**
   - Go to `http://localhost:5000`
   - You should see the home page

## 🧪 Testing Each Feature

### Test 1: File Upload
1. Go to Upload page
2. Select a PDF file (any academic PDF)
3. Click "Upload and Process"
4. Wait for processing
5. Verify summary appears

### Test 2: AI Chat
1. Go to Chat page
2. Select the uploaded file
3. Ask: "What are the main topics?"
4. Verify AI responds

### Test 3: Quiz Generation
1. Go to Quiz page
2. Select the uploaded file
3. Click "Generate Quiz"
4. Answer questions
5. Check results

## 🐛 Common Issues and Solutions

### Issue 1: "Module not found" errors
**Solution:**
```bash
pip3 install --upgrade pip
pip3 install -r requirements/requirements.txt
```

### Issue 2: Database connection failed
**Solutions:**
- Check MySQL is running
- Verify credentials in `.env`
- Test connection: `mysql -u root -p`

### Issue 3: OpenAI API errors
**Solutions:**
- Verify API key is correct
- Check account has credits
- Test API key: `curl https://api.openai.com/v1/models`

### Issue 4: Port 5000 already in use
**Solution:**
```bash
# Kill process using port 5000
lsof -ti:5000 | xargs kill

# Or change port in app.py
app.run(port=5001)
```

### Issue 5: File upload fails
**Solutions:**
- Check file size (max 16MB)
- Ensure file is PDF
- Check uploads directory exists

## 🔧 Advanced Configuration

### Custom Port
Edit `backend/app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=8080)
```

### Custom Upload Directory
Edit `backend/app.py`:
```python
UPLOAD_FOLDER = '/path/to/your/uploads'
```

### Database Configuration
For remote database:
```env
DB_HOST=your-database-server.com
DB_USER=your-username
DB_PASSWORD=your-password
DB_NAME=ai_academic_assistant
```

## 📱 Mobile Testing

1. **Find your computer's IP address**
   ```bash
   # Windows
   ipconfig
   
   # Mac/Linux
   ifconfig
   ```

2. **Start Flask on all interfaces**
   ```python
   app.run(debug=True, host='0.0.0.0', port=5000)
   ```

3. **Access from mobile**
   - Connect mobile to same WiFi
   - Go to `http://YOUR_IP:5000`

## 🚀 Production Deployment

### Using Gunicorn
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 backend.app:app
```

### Using Docker
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements/requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "backend/app.py"]
```

## 📊 Monitoring and Logs

### Enable Debug Logging
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### View Application Logs
```bash
tail -f app.log
```

## 🔒 Security Checklist

- [ ] API keys in environment variables
- [ ] Database credentials secured
- [ ] File upload validation enabled
- [ ] Input sanitization implemented
- [ ] HTTPS in production
- [ ] Regular security updates

## 📞 Getting Help

If you encounter issues:

1. **Check the logs** for error messages
2. **Verify all prerequisites** are installed
3. **Test each component** individually
4. **Check the troubleshooting section** in README.md
5. **Create an issue** in the repository

## 🎉 Success!

Once everything is working:

1. **Upload a PDF** and see the summary
2. **Chat with AI** about the content
3. **Generate a quiz** and test your knowledge
4. **Share with friends** and get feedback

**Congratulations! You now have a fully functional AI Academic Assistant! 🎓✨**