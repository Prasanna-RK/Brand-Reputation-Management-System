@echo off
echo Starting BRAMS - Brand Reputation Management System...
echo.

REM Navigate to the src directory
cd /d "c:\Users\Shankar\Desktop\brams\final2\final\social-media-analyzer\src"

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH.
    echo Please install Python and try again.
    pause
    exit /b 1
)

REM Check if Streamlit is installed
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo Installing Streamlit...
    pip install streamlit
)

REM Start the BRAMS HTML page in default browser
echo Opening BRAMS homepage...
start "" "views\brams1.html"

REM Wait a moment for the browser to load
timeout /t 3 /nobreak >nul

REM Start Streamlit app
echo Starting BRAMS analysis engine...
echo.
echo The BRAMS homepage should open in your browser.
echo Click "Get Started" to access the analysis dashboard.
echo.
echo Press Ctrl+C to stop the application.
echo.

streamlit run app.py --server.port=8501 --server.address=localhost --browser.gatherUsageStats=false

pause
