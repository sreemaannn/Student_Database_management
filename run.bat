@echo off
echo Starting Student Management System...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH
    echo Please install Python 3.7+ and try again
    pause
    exit /b 1
)

REM Check if MongoDB is running
echo Checking MongoDB connection...
python -c "import pymongo; pymongo.MongoClient('mongodb://localhost:27017/').admin.command('ping')" >nul 2>&1
if errorlevel 1 (
    echo MongoDB is not running or not accessible
    echo Please start MongoDB service and try again
    echo.
    echo To start MongoDB:
    echo 1. Open Command Prompt as Administrator
    echo 2. Run: net start MongoDB
    echo.
    pause
    exit /b 1
)

REM Install dependencies if needed
echo Installing/checking dependencies...
pip install -r requirements.txt >nul 2>&1

REM Run the application
echo Starting application...
python main.py

pause