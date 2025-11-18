#!/bin/bash

echo "Setting up CSV Data Processing Tool..."
echo

# Create output directory if it doesn't exist
mkdir -p output

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH."
    echo "Please install Python 3 first."
    exit 1
fi

echo "Python 3 found. Setting up virtual environment..."

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to create virtual environment."
        exit 1
    fi
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "Installing required packages..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install required packages."
    exit 1
fi

echo
echo "Setup complete! Running data processing..."
echo

# Run the main program
python main.py
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to run main.py"
    exit 1
fi

echo
echo "Data processing completed successfully!"
echo "Check the 'output' folder for processed files."
echo