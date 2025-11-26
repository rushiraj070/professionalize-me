#!/bin/bash

echo "========================================"
echo "Gen-Z Email Translator Setup (Mac/Linux)"
echo "========================================"
echo ""

echo "Creating virtual environment..."
python3 -m venv venv

echo ""
echo "Activating virtual environment..."
source venv/bin/activate

echo ""
echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "========================================"
echo "Setup complete!"
echo "========================================"
echo ""
echo "To start the application:"
echo "  1. Run: source venv/bin/activate"
echo "  2. Run: python app.py"
echo "  3. Open: http://localhost:8000"
echo ""
echo "Don't forget to add your Gemini API key in settings!"
echo "Get your key at: https://makersuite.google.com/app/apikey"
echo ""
