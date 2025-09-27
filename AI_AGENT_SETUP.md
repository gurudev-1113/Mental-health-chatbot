# AI Agent Setup Guide

## Overview
Your mental health chatbot now includes a powerful AI agent that provides intelligent, personalized responses using advanced language models.

## Features
- **🤖 AI-Powered Responses**: Uses OpenAI GPT models for intelligent conversations
- **🧠 Personalized Insights**: AI analyzes conversation patterns and provides insights
- **📊 Emotion Analysis**: AI understands and responds to emotional context
- **💡 Smart Recommendations**: AI provides personalized mental health recommendations
- **🔄 Learning**: AI learns from conversations to provide better responses over time

## AI Agent Capabilities

### 1. Intelligent Response Generation
- **Context-Aware**: Remembers conversation history
- **Emotion-Sensitive**: Responds appropriately to user's emotional state
- **Personalized**: Adapts responses based on user patterns
- **Safe**: Maintains appropriate boundaries for mental health support

### 2. AI Insights Dashboard
- **Emotion Trends**: Track emotional patterns over time
- **Interaction Analysis**: Understand conversation patterns
- **Personalized Recommendations**: AI-generated suggestions
- **Progress Tracking**: Monitor mental health journey

### 3. Fallback System
- **Always Available**: Works even without AI service
- **Smart Responses**: Context-aware fallback responses
- **Seamless Experience**: Users don't notice the difference

## Setup Instructions

### Option 1: OpenAI Integration (Recommended)

#### 1. Get OpenAI API Key
1. Visit https://platform.openai.com
2. Create an account or sign in
3. Go to API Keys section
4. Create a new API key
5. Copy the key (starts with `sk-`)

#### 2. Configure Environment
```bash
export OPENAI_API_KEY="your_openai_api_key_here"
```

#### 3. Install Dependencies
```bash
pip install openai
```

#### 4. Setup in Application
```python
# The AI agent will automatically detect the API key
# Or you can set it programmatically:
ai_agent.setup_ai_services(openai_key="your_key_here")
```

### Option 2: Hugging Face Integration (Alternative)

#### 1. Setup Hugging Face
```python
ai_agent.setup_ai_services(use_huggingface=True)
```

#### 2. Configure Models
```python
# Add your preferred models
# The system will use local or cloud models
```

### Option 3: Fallback Mode (No Setup Required)
- Works out of the box
- Uses intelligent rule-based responses
- No external API required
- Still provides personalized insights

## API Endpoints

### Get AI Status
```
GET /ai_status
```
Returns current AI configuration and status.

### Get AI Insights
```
GET /ai_insights/USER_ID
```
Returns personalized AI insights for a user.

### Setup AI Services
```
POST /setup_ai
{
  "openai_key": "your_api_key",
  "use_huggingface": false
}
```

## AI Response Examples

### Traditional Response
```
User: "I'm feeling really sad today"
Bot: "I can hear that you're going through a difficult time. It's okay to feel this way. 💙"
```

### AI-Powered Response
```
User: "I'm feeling really sad today"
AI Bot: "I can sense the heaviness you're carrying today, and I want you to know that your feelings are completely valid. It takes courage to acknowledge when we're struggling, and you're doing that right now. 

Sometimes sadness can feel overwhelming, but it's also a signal that something important needs attention. Would you like to talk about what might be contributing to these feelings? Sometimes sharing what's on our hearts can help lighten the load, even just a little bit.

Remember, you don't have to face this alone. 💙"
```

## AI Insights Dashboard

### What You'll See:
1. **AI Analysis**: Personalized insights about emotional patterns
2. **Statistics**: Total interactions, dominant emotions, trends
3. **Recommendations**: AI-generated suggestions for well-being
4. **Emotion Distribution**: Visual breakdown of emotional states

### Example Insights:
- "Based on our conversations, I've noticed you tend to feel sad most often. This suggests you might be going through a challenging time."
- "Your recent trend shows improvement - you've been feeling happier in our last few conversations!"
- "Consider speaking with a mental health professional for ongoing support."

## Safety Features

### AI Safety Guidelines:
1. **No Medical Advice**: AI doesn't provide diagnoses or medical advice
2. **Professional Boundaries**: Maintains appropriate therapeutic boundaries
3. **Emergency Detection**: Still triggers emergency protocols when needed
4. **Privacy Protection**: Conversations are processed securely
5. **Fallback Safety**: Always has safe fallback responses

### Emergency Integration:
- AI responses don't interfere with emergency detection
- Suicide-related messages still trigger emergency protocols
- AI maintains safety-first approach

## Cost Considerations

### OpenAI Pricing (Approximate):
- **GPT-3.5-turbo**: ~$0.002 per 1K tokens
- **GPT-4**: ~$0.03 per 1K tokens
- **Typical conversation**: $0.01-0.05 per session

### Cost Optimization:
- Uses efficient token limits
- Implements conversation memory limits
- Falls back to traditional responses when needed

## Testing the AI Agent

### 1. Basic Test
1. Start the application
2. Send a message: "I'm feeling anxious about work"
3. Look for "🤖 AI Powered" indicator
4. Check if response feels more natural and personalized

### 2. AI Insights Test
1. Have several conversations
2. Click the brain icon (🧠) in chat header
3. View AI-generated insights and recommendations

### 3. Emergency Test
1. Send: "I want to commit suicide"
2. Verify emergency protocols still work
3. AI should not interfere with safety systems

## Troubleshooting

### Common Issues:

#### 1. "AI not responding"
- Check OpenAI API key
- Verify internet connection
- Check API credits/billing

#### 2. "Fallback responses only"
- AI service may be down
- Check API key validity
- Verify environment variables

#### 3. "Slow responses"
- Normal for AI processing
- Consider using GPT-3.5-turbo for faster responses
- Check network connection

## Advanced Configuration

### Customize AI Personality:
```python
# Modify system prompt in ai_agent.py
self.system_prompt = """Your custom AI personality here..."""
```

### Adjust Response Length:
```python
# In _generate_openai_response method
max_tokens=300,  # Adjust as needed
```

### Add Custom Models:
```python
# Add support for other AI services
# Modify _generate_ai_response method
```

## Support

For AI agent issues:
1. Check API key and billing
2. Verify environment setup
3. Test with simple messages first
4. Check application logs for errors
5. Ensure fallback mode works

The AI agent enhances your mental health chatbot with intelligent, personalized responses while maintaining all safety features! 🤖💙
