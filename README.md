# AI Voice Bot - Personal Assistant

A modern web application featuring an AI voice bot that can respond to personal questions about itself. Built with Flask, OpenAI API, and a beautiful responsive UI.

## Features

- 🤖 **AI-Powered Responses**: Uses ChatGPT API for intelligent conversations
- 🎤 **Voice Input**: Record and send voice messages (demo mode)
- 💬 **Text Chat**: Type messages and get instant responses
- 📱 **Responsive Design**: Works perfectly on desktop and mobile devices
- 🎨 **Modern UI**: Beautiful gradient design with smooth animations
- 💡 **Quick Suggestions**: Pre-built question chips for easy testing

## Personal Questions Answered

The bot is specifically designed to answer these types of questions about itself:

1. **Life Story**: "What should we know about your life story in a few sentences?"
2. **Superpower**: "What's your #1 superpower?"
3. **Growth Areas**: "What are the top 3 areas you'd like to grow in?"
4. **Misconceptions**: "What misconception do your coworkers have about you?"
5. **Boundaries**: "How do you push your boundaries and limits?"

## Quick Start

### Prerequisites

- Python 3.7 or higher
- OpenAI API key

### Installation

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key**:
   - Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
   - Set it as an environment variable:
     ```bash
     # Windows
     set OPENAI_API_KEY=your_api_key_here
     
     # macOS/Linux
     export OPENAI_API_KEY=your_api_key_here
     ```

4. **Run the application**:
   ```bash
   python main.py
   ```

5. **Open your browser** and go to:
   ```
   http://localhost:5000
   ```

## Usage

### Text Chat
- Type your message in the input field
- Press Enter or click the "Send" button
- Get instant AI responses

### Voice Input (Demo Mode)
- Click the microphone button 🎤
- Allow microphone access when prompted
- Speak your question
- Click the stop button ⏹️ to end recording
- The bot will process your voice input

### Quick Questions
- Use the suggestion chips at the bottom to quickly test specific questions
- Click any chip to automatically send that question

## Project Structure

```
questions/
├── main.py              # Flask application with API endpoints
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── templates/
    └── index.html      # Frontend HTML with CSS and JavaScript
```

## API Endpoints

- `GET /` - Main web interface
- `POST /api/chat` - Handle text chat messages
- `POST /api/voice` - Handle voice input (demo mode)

## Customization

### Personal Responses
Edit the `PERSONAL_RESPONSES` dictionary in `main.py` to customize the bot's answers to personal questions.

### Styling
Modify the CSS in `templates/index.html` to change the appearance.

### Voice Integration
To add real speech-to-text functionality, integrate with services like:
- Google Speech-to-Text API
- Azure Speech Services
- Amazon Transcribe

## Deployment

### Local Development
```bash
python main.py
```

### Production Deployment
For production deployment, consider:
- Using a WSGI server like Gunicorn
- Setting up environment variables properly
- Adding HTTPS
- Using a reverse proxy like Nginx

## Technical Details

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **AI**: OpenAI GPT-3.5-turbo
- **Voice**: Web Audio API (demo mode)
- **Styling**: Custom CSS with gradients and animations

## Browser Compatibility

- Chrome 60+
- Firefox 55+
- Safari 12+
- Edge 79+

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:
1. Check the browser console for errors
2. Verify your OpenAI API key is set correctly
3. Ensure all dependencies are installed
4. Check that the Flask server is running on port 5000

---

**Note**: This is a demo application. For production use, consider adding proper error handling, rate limiting, and security measures. 