# force-vec

A python tool for processing diplacement/velocity CSV data

Features:
- The acceleration is derived from the velocity
  - The 5 and 20 sample moving averages are calculated.
- The start & end of the anlysis window is determined by `do_analysis()`
  - the start is the first index before peak displacement that has velocity > 0
  - the end index is when max displacement is reached
- Free fall is detected as when the 20 sample moving average of accerlation goes below -9.81.


## Prerequisites

Before you can run this project, you'll need to have Python installed on your Windows computer.

1. **Download Python:**
   - Go to [python.org](https://www.python.org/downloads/)
   - Download the latest Python 3.x version for Windows
   - Make sure to download the installer (not the web-based installer)

2. **Install Python:**
   - Run the downloaded installer
   - **IMPORTANT:** Check the box "Add Python to PATH" at the bottom of the installer window
   - Click "Install Now"
   - Wait for installation to complete

3. **Verify Installation:**
   - Press `Windows + R`, type `cmd`, and press Enter to open Command Prompt
   - Type `python --version` and press Enter
   - You should see something like "Python 3.x.x"
   - If you get an error, you may need to restart your computer or reinstall Python with "Add to PATH" checked

## Setup

1. **Download/Extract the Project:**
   - Make sure all project files are in a folder (e.g., `C:\Users\<YourName>\Documents\force-vec`)
   - The folder should contain:
     - `main.py`
     - `qt_plot.py`
     - `requirements.txt`
     - `run.bat`
     - `run.sh`
     - `input/` folder

2. **Prepare Your Data:**
   - **Place your CSV files** in the `input/` folder
   - The `output/` folder will be created automatically when the program runs


## Running

### Windows
1. Navigate to your project folder in File Explorer
2. Double-click on `run.bat`

Alternatively, if you prefer using the command line:
1. Open Command Prompt in your project folder
2. Run: `run.bat`

### macOS
1. Navigate to your project folder in terminal
2. Run `./run.sh`

## Understanding the Output

- **Processed CSV files:** Found in the `output/` folder with `_output.csv` suffix
- **Plots and graphs:** The program will display visualizations of your data
