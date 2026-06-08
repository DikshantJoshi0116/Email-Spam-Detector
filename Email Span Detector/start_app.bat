@echo off
echo ============================================================
echo Gmail Spam Detector AI - Starting Application
echo ============================================================
echo.
echo Checking setup...
python check_setup.py
echo.
echo ============================================================
echo Starting web server...
echo ============================================================
echo.
echo The application will open at: http://127.0.0.1:5000
echo.
echo Press Ctrl+C to stop the server
echo ============================================================
echo.
python app_enhanced.py
pause
