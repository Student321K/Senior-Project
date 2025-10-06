#!/usr/bin/env python3
"""
Test script for AI Academic Assistant
This script tests the basic functionality without requiring a database or OpenAI API
"""

import sys
import os
sys.path.append('backend')

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    
    try:
        import flask
        print("✓ Flask imported successfully")
    except ImportError as e:
        print(f"✗ Flask import failed: {e}")
        return False
    
    try:
        import PyPDF2
        print("✓ PyPDF2 imported successfully")
    except ImportError as e:
        print(f"✗ PyPDF2 import failed: {e}")
        return False
    
    try:
        import openai
        print("✓ OpenAI imported successfully")
    except ImportError as e:
        print(f"✗ OpenAI import failed: {e}")
        return False
    
    try:
        import pymysql
        print("✓ PyMySQL imported successfully")
    except ImportError as e:
        print(f"✗ PyMySQL import failed: {e}")
        return False
    
    return True

def test_flask_app():
    """Test if Flask app can be created"""
    print("\nTesting Flask app creation...")
    
    try:
        from backend.app import app
        print("✓ Flask app created successfully")
        
        # Test if app has required routes
        routes = [str(rule) for rule in app.url_map.iter_rules()]
        required_routes = ['/', '/upload', '/chat', '/quiz', '/api/upload', '/api/chat', '/api/generate-quiz', '/api/files']
        
        missing_routes = []
        for route in required_routes:
            if not any(route in r for r in routes):
                missing_routes.append(route)
        
        if missing_routes:
            print(f"✗ Missing routes: {missing_routes}")
            return False
        else:
            print("✓ All required routes found")
            return True
            
    except Exception as e:
        print(f"✗ Flask app creation failed: {e}")
        return False

def test_file_structure():
    """Test if all required files exist"""
    print("\nTesting file structure...")
    
    required_files = [
        'backend/app.py',
        'frontend/templates/base.html',
        'frontend/templates/index.html',
        'frontend/templates/upload.html',
        'frontend/templates/chat.html',
        'frontend/templates/quiz.html',
        'frontend/static/css/style.css',
        'frontend/static/js/main.js',
        'requirements/requirements.txt',
        'requirements/database_setup.sql',
        '.env',
        'README.md'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if missing_files:
        print(f"✗ Missing files: {missing_files}")
        return False
    else:
        print("✓ All required files found")
        return True

def test_pdf_processing():
    """Test PDF processing functionality"""
    print("\nTesting PDF processing...")
    
    try:
        from backend.app import extract_text_from_pdf, allowed_file
        
        # Test file validation
        if allowed_file('test.pdf'):
            print("✓ PDF file validation works")
        else:
            print("✗ PDF file validation failed")
            return False
        
        # Test with a dummy PDF (we'll create a simple one)
        print("✓ PDF processing functions available")
        return True
        
    except Exception as e:
        print(f"✗ PDF processing test failed: {e}")
        return False

def test_ai_functions():
    """Test AI functionality (without API calls)"""
    print("\nTesting AI functions...")
    
    try:
        from backend.app import generate_summary, generate_quiz_questions, chat_with_ai
        
        print("✓ AI functions imported successfully")
        print("  Note: Actual AI functionality requires OpenAI API key")
        return True
        
    except Exception as e:
        print(f"✗ AI functions test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("AI Academic Assistant - Test Suite")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_file_structure,
        test_flask_app,
        test_pdf_processing,
        test_ai_functions
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The application is ready to run.")
        print("\nNext steps:")
        print("1. Set up your OpenAI API key in the .env file")
        print("2. Set up MySQL database and run the schema")
        print("3. Run: python3 backend/app.py")
        print("4. Open http://localhost:5000 in your browser")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())