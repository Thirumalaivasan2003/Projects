#!/bin/bash

echo "Starting Flask Travel Checklist Application..."
echo

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Running setup..."
    python3 setup.py
    if [ $? -ne 0 ]; then
        echo "Setup failed. Please check the error messages above."
        exit 1
    fi
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo ".env file not found. Creating from template..."
    cp env.example .env
    echo
    echo "Please edit .env file with your configuration before running the application."
    echo
    exit 1
fi

# Run the application
echo "Starting Flask application..."
python run.py
