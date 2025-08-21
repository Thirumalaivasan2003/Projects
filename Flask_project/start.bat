@echo off
echo Starting Flask Travel Checklist Application...
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Virtual environment not found. Running setup...
    python setup.py
    if errorlevel 1 (
        echo Setup failed. Please check the error messages above.
        pause
        exit /b 1
    )
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate

REM Check if .env file exists
if not exist ".env" (
    echo .env file not found. Creating from template...
    copy env.example .env
    echo.
    echo Please edit .env file with your configuration before running the application.
    echo.
    pause
    exit /b 1
)

REM Run the application
echo Starting Flask application...
python run.py

pause
