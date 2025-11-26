"""
Professionalize.me - Gen-Z Email Translator
Flask development server for serving the single-page application

This is a simple Flask server that serves the index.html file.
All application logic runs in the browser (client-side).

Author: Kiro AI
Version: 2.0.0
License: MIT
"""
from flask import Flask, send_file, jsonify
import os

app = Flask(__name__)

# Disable Flask's default logging for cleaner output
import logging
log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

@app.route('/')
def index():
    """
    Serve the main single-page application
    
    Returns:
        HTML file containing the entire application
    """
    return send_file('index.html')

@app.route('/health')
def health():
    """
    Health check endpoint for monitoring
    
    Returns:
        JSON response with application status
    """
    return jsonify({
        'status': 'healthy',
        'app': 'Professionalize.me - Gen-Z Email Translator',
        'version': '2.0.0'
    }), 200

@app.route('/api/info')
def info():
    """
    Application information endpoint
    
    Returns:
        JSON response with app metadata
    """
    return jsonify({
        'name': 'Professionalize.me',
        'description': 'Bidirectional Gen-Z ↔ Professional email translator',
        'version': '2.0.0',
        'features': [
            'Bidirectional translation',
            '6 tone options',
            'Swap functionality',
            'Copy to clipboard',
            'Character counter',
            'Responsive design'
        ],
        'tech_stack': {
            'frontend': 'Vanilla JavaScript + Tailwind CSS',
            'backend': 'Flask (Python)',
            'ai': 'Google Gemini API'
        }
    }), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8000))
    
    # Startup banner
    print("=" * 60)
    print("🚀 Professionalize.me - Gen-Z Email Translator v2.0.0")
    print("=" * 60)
    print(f"📍 Local:   http://localhost:{port}")
    print(f"📍 Network: http://127.0.0.1:{port}")
    print("-" * 60)
    print("📝 First time? Get your Gemini API key:")
    print("   👉 https://makersuite.google.com/app/apikey")
    print("-" * 60)
    print("⚙️  Settings: Click the gear icon (⚙️) in the app")
    print("🔄 Swap: Use the swap button to reverse translations")
    print("📋 Copy: Click 'Copy Result' to copy to clipboard")
    print("-" * 60)
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    print()
    
    app.run(host='0.0.0.0', port=port, debug=True)
