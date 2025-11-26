@echo off
echo ========================================
echo Gen-Z Email Translator Setup (Windows)
echo ========================================
echo.

echo Creating virtual environment...
py -m venv venv

echo.
echo Activating virtual environment...
call venv\Scripts\activate

echo.
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo ========================================
echo Setup complete!
echo ========================================
echo.
echo To start the application:
echo   1. Run: venv\Scripts\activate
echo   2. Run: python app.py
echo   3. Open: http://localhost:8000
echo.
echo Don't forget to add your Gemini API key in settings!
echo Get your key at: https://makersuite.google.com/app/apikey
echo.
pause
