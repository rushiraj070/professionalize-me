# Professionalize.me - Gen-Z Email Translator 🚀

A beautiful, single-purpose web application that translates between Gen-Z casual language and professional business communication using Google's Gemini AI. Features a modern, React-inspired interface built with vanilla JavaScript.

## ✨ Features

- **🔄 Bidirectional Translation**: Seamlessly convert Gen-Z ↔ Professional
- **🎨 6 Tone Options**: 3 tones per direction for perfect style matching
  - Gen-Z → Professional: Chill, Slightly Formal, Corporate Jargon
  - Professional → Gen-Z: Casual, Very Chill, Meme-Speak
- **↔️ Swap Functionality**: Instantly reverse translation direction with existing text
- **📋 Copy to Clipboard**: One-click copying with visual feedback
- **💾 Persistent Settings**: API key saved in localStorage
- **📊 Character Counter**: Real-time tracking (5000 char limit)
- **🎯 Modern UI**: React-inspired interface with smooth animations
- **📱 Fully Responsive**: Works beautifully on desktop, tablet, and mobile
- **🔒 Privacy First**: Your API key stays in your browser, no server storage

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)

**Windows:**
```bash
setup.bat
run.bat
```

**Mac/Linux:**
```bash
chmod +x setup.sh run.sh
./setup.sh
./run.sh
```

### Option 2: Manual Setup

#### 1. Create Virtual Environment

```bash
# Windows
py -m venv venv

# Mac/Linux
python3 -m venv venv
```

#### 2. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

#### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

#### 4. Get Gemini API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the key (you'll enter it in the app settings)

#### 5. Run the Application

```bash
# Windows
py app.py

# Mac/Linux
python app.py
```

The application will start on **http://localhost:8000** 🎉

## 📖 Usage Guide

### First Time Setup
1. **Open** http://localhost:8000 in your browser
2. **Click** the settings icon (⚙️) in the top-right header
3. **Paste** your Gemini API key
4. **Click** "Save API Key" (stored in browser localStorage)

### Translating Text
1. **Select Direction**: Choose Gen-Z → Professional or Professional → Gen-Z
2. **Pick Tone**: Select from the dropdown (6 options total)
3. **Type Text**: Enter your message in the input panel (max 5000 chars)
4. **Translate**: Click "Translate Email" button
5. **Copy**: Click "Copy Result" to copy to clipboard
6. **Swap** (Optional): Click the swap button to reverse and translate back!

### Keyboard Shortcuts
- **Ctrl + Enter**: Translate (when input has text)

## 🎭 Translation Modes & Tones

### Gen-Z → Professional
Transform casual speak into business-ready communication:
- **Chill**: Relaxed but appropriate professional tone
- **Slightly Formal**: Standard business language (default)
- **Corporate Jargon**: Highly formal C-suite executive style

**Example:**
- Input: "yo need that report asap, my bad for the delay lol"
- Output: "I apologize for the delay. I will prioritize completing the report immediately."

### Professional → Gen-Z
Make formal emails relatable and casual:
- **Casual**: Friendly Gen-Z language
- **Very Chill**: Very casual, like texting a friend
- **Meme-Speak**: Internet slang and meme references

**Example:**
- Input: "Please submit the quarterly report by end of business day."
- Output: "yo can u send the quarterly report by eod? thx"

## 🛠️ Tech Stack

- **Frontend**: Vanilla JavaScript (ES6+), Tailwind CSS 3.0
- **Backend**: Flask 3.0 (Python 3.8+)
- **AI Model**: Google Gemini API (gemini-2.0-flash-exp)
- **Architecture**: Single-page application (SPA) with inline JS/CSS
- **Storage**: Browser localStorage for API key persistence
- **Fonts**: Google Fonts (Inter)

## 📁 Project Structure

```
professionalize-me/
├── index.html              # Main SPA (HTML + CSS + JavaScript)
├── app.py                  # Flask development server
├── requirements.txt        # Python dependencies
├── README.md              # Documentation
├── .gitignore             # Git ignore rules
├── setup.bat / setup.sh   # Automated setup scripts
├── run.bat / run.sh       # Quick run scripts
└── .kiro/
    └── specs/
        └── genz-email-translator/
            ├── requirements.md    # Feature requirements
            ├── design.md         # Technical design
            └── tasks.md          # Implementation tasks
```

## 🎨 Interface Highlights

### Modern Design Elements
- **Sticky Header**: Always-visible branding with settings access
- **Two-Panel Layout**: Side-by-side input/output on desktop
- **Direction Badges**: Visual indicators (Gen-Z in lime, Professional in indigo)
- **Loading States**: Animated spinner with "Analyzing and Translating..." message
- **Error Handling**: Non-intrusive red banner with clear error messages
- **Smooth Animations**: Transitions, hover effects, and button feedback
- **Character Counters**: Real-time tracking for both input and output

### Color Palette
- **Primary**: Indigo (#4338ca) - Professional, trustworthy
- **Secondary**: Lime (#a3e635) - Energetic, Gen-Z vibes
- **Accent**: Yellow (#facc15) - Bright, attention-grabbing
- **Background**: Light gray (#f9fafb) - Clean, modern

## 🔒 Security & Privacy

- ✅ API key stored in browser localStorage only
- ✅ No server-side storage of API keys or user data
- ✅ All API calls go directly from browser to Google's servers
- ✅ No tracking or analytics
- ⚠️ Use HTTPS in production deployment

## 🌐 Browser Compatibility

| Browser | Minimum Version | Status |
|---------|----------------|--------|
| Chrome  | 90+            | ✅ Fully Supported |
| Firefox | 88+            | ✅ Fully Supported |
| Safari  | 14+            | ✅ Fully Supported |
| Edge    | 90+            | ✅ Fully Supported |

## 🐛 Troubleshooting

### API Key Issues
- **Error**: "Please provide your Gemini API key"
  - **Solution**: Click settings icon (⚙️) and enter your API key
- **Error**: "Invalid API key"
  - **Solution**: Verify your key at [Google AI Studio](https://makersuite.google.com/app/apikey)

### Translation Errors
- **Error**: "Unable to connect"
  - **Solution**: Check your internet connection
- **Error**: "API rate limit reached"
  - **Solution**: Wait 30 seconds and try again

### Installation Issues
- **Python not found**
  - **Windows**: Use `py` instead of `python`
  - **Mac/Linux**: Use `python3` instead of `python`

## 📝 Development Notes

This project follows a **spec-driven development** approach:
- 📋 **Requirements**: `.kiro/specs/genz-email-translator/requirements.md`
- 🎨 **Design**: `.kiro/specs/genz-email-translator/design.md`
- ✅ **Tasks**: `.kiro/specs/genz-email-translator/tasks.md`

## 📄 License

MIT License - Feel free to use, modify, and distribute!

## 🤝 Contributing

Contributions are welcome! Please follow the spec-driven approach:
1. Review existing specs in `.kiro/specs/`
2. Create feature requirements
3. Design the solution
4. Implement with tests
5. Submit a pull request

## 🙏 Acknowledgments

- Built with [Tailwind CSS](https://tailwindcss.com/)
- Powered by [Google Gemini AI](https://ai.google.dev/)
- Inspired by modern React design patterns
- Developed using [Kiro IDE](https://kiro.ai/)

---

**Made with ❤️ for bridging the Gen-Z and professional communication gap**
