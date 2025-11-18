@echo off
echo Setting up CSV Data Processing Tool...
echo.

REM Create output directory if it doesn't exist
if not exist "output" mkdir output

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not added to PATH.
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo Python found. Setting up virtual environment...

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment.
        pause
        exit /b 1
    )
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install requirements
echo Installing required packages...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install required packages.
    pause
    exit /b 1
)

echo.
echo Setup complete! Running data processing...
echo.

REM Run the main program
python main.py
if errorlevel 1 (
    echo ERROR: Failed to run main.py
    pause
    exit /b 1
)

echo.
echo Data processing completed successfully!
echo Check the 'output' folder for processed files.
echo.
pause