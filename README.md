# Mental Health Support Chatbot 💙

A real-time mental health support chatbot built with Python Flask and Socket.IO that provides emotional support, sentiment analysis, and personalized responses based on user emotions.

## Features 🌟

### Core Functionality
- **Real-time Chat**: Instant messaging using WebSocket technology
- **Emotion Detection**: Advanced sentiment analysis using NLTK and VADER
- **Intelligent Responses**: Context-aware responses based on detected emotions
- **Modern UI**: Beautiful, responsive design with smooth animations

### Emotion-Based Support
- **Happy Users**: Celebrates with encouraging messages and positive reinforcement
- **Sad Users**: Provides jokes, memes, and uplifting content to help improve mood
- **Neutral Users**: Engages with thoughtful questions and supportive dialogue

### Additional Features
- **Sentiment Summary**: Track emotional journey over time with visual charts
- **Emergency Resources**: Quick access to mental health crisis resources
- **Privacy-Focused**: No data storage, conversations are not saved
- **Mobile Responsive**: Works seamlessly on all devices

## Technology Stack 🛠️

### Backend
- **Python 3.8+**
- **Flask**: Web framework
- **Flask-SocketIO**: Real-time communication
- **NLTK**: Natural language processing
- **VADER Sentiment**: Sentiment analysis
- **Eventlet**: Async support

### Frontend
- **HTML5/CSS3**: Modern, responsive design
- **JavaScript**: Client-side functionality
- **Socket.IO Client**: Real-time communication
- **Font Awesome**: Icons and visual elements

## Installation & Setup 🚀

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone the Repository
```bash
git clone <your-repository-url>
cd mental-health-chatbot
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
python app.py
```

### Step 4: Access the Chatbot
Open your web browser and navigate to:
```
http://localhost:5000
```

## Project Structure 📁

```
mental-health-chatbot/
├── app.py                 # Main Flask application
├── sentiment_analyzer.py  # Emotion detection logic
├── response_generator.py  # Response generation system
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── templates/
│   └── index.html        # Main HTML template
└── static/
    ├── style.css         # CSS styles
    └── script.js         # JavaScript functionality
```

## How It Works 🔧

### 1. Emotion Detection
The chatbot uses VADER sentiment analysis combined with keyword matching to detect three emotional states:
- **Happy**: Positive emotions and uplifting language
- **Sad**: Negative emotions and distress indicators
- **Neutral**: Balanced or mixed emotional states

### 2. Response Generation
Based on the detected emotion and confidence level:
- **High Sadness**: Provides jokes, memes, and uplifting messages
- **High Happiness**: Celebrates and encourages continued positivity
- **Neutral/Low Confidence**: Asks engaging questions to understand better

### 3. Real-time Communication
- WebSocket connection maintains persistent communication
- Instant message delivery and response
- Connection status monitoring
- Automatic reconnection handling

## Usage Examples 💬

### Happy User Interaction
```
User: "I just got promoted at work! I'm so excited!"
Bot: "🎉 That's fantastic! Your happiness is contagious! 🌟
     I'm so happy to hear you're feeling great! ✨
     What's making you feel so happy today?"
```

### Sad User Interaction
```
User: "I'm feeling really down today, nothing seems to go right"
Bot: "I can hear that you're going through a tough time. It's okay to feel this way. 💙
     Here's a little something to make you smile: 
     Why don't scientists trust atoms? Because they make up everything! 😄"
```

### Neutral User Interaction
```
User: "I'm okay, just having a regular day"
Bot: "I'm here to listen, whatever you're feeling. Sometimes neutral is just fine. 😊
     What's been on your mind lately?"
```

## Configuration ⚙️

### Customizing Responses
Edit `response_generator.py` to modify:
- Joke and meme collections
- Celebration messages
- Supportive responses
- Follow-up questions

### Adjusting Sentiment Analysis
Modify `sentiment_analyzer.py` to:
- Add new emotion keywords
- Adjust confidence thresholds
- Customize emotion detection logic

## Safety & Privacy 🔒

### Privacy Protection
- No conversation data is stored
- No user information is saved
- All interactions are temporary and session-based

### Mental Health Resources
The chatbot includes emergency resources for users in crisis:
- National Suicide Prevention Lifeline: 988
- Crisis Text Line: Text HOME to 741741
- Emergency Services: 911

## Contributing 🤝

We welcome contributions! Please feel free to:
- Add new jokes and memes
- Improve sentiment analysis accuracy
- Enhance the user interface
- Add new features for mental health support

## License 📄

This project is open source and available under the MIT License.

## Support 💙

If you're experiencing mental health challenges:
- Reach out to mental health professionals
- Use the emergency resources provided in the chatbot
- Remember that you're not alone and help is available

---

**Disclaimer**: This chatbot is designed for emotional support and entertainment. It is not a replacement for professional mental health care. If you're experiencing a mental health crisis, please contact emergency services or a mental health professional immediately.
