#!/bin/bash

# AI Academic Assistant - Installation Script
echo "Installing AI Academic Assistant..."

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "pip3 is not installed. Please install pip3 first."
    exit 1
fi

# Install Python requirements
echo "Installing Python dependencies..."
pip3 install -r requirements/requirements.txt

# Check if MySQL is installed
if ! command -v mysql &> /dev/null; then
    echo "MySQL is not installed. Please install MySQL or XAMPP first."
    echo "For Ubuntu/Debian: sudo apt-get install mysql-server"
    echo "For Windows/Mac: Install XAMPP from https://www.apachefriends.org/"
    exit 1
fi

echo "Installation completed!"
echo ""
echo "Next steps:"
echo "1. Set up your OpenAI API key in the .env file"
echo "2. Configure your MySQL database settings in the .env file"
echo "3. Run the database setup script: mysql -u root -p < requirements/database_setup.sql"
echo "4. Start the Flask application: python3 backend/app.py"