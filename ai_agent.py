import json
import os
from datetime import datetime
from typing import Dict, List, Optional
import requests

# Try to import OpenAI, but make it optional
try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    print("Warning: OpenAI library not available. AI features will use fallback responses.")

class MentalHealthAIAgent:
    def __init__(self):
        # Initialize OpenAI (you can also use other AI services)
        self.openai_api_key = os.getenv('OPENAI_API_KEY', '')
        self.model = "gpt-3.5-turbo"  # or "gpt-4" for better responses
        
        # Alternative AI services
        self.use_openai = bool(self.openai_api_key) and OPENAI_AVAILABLE
        self.use_huggingface = False  # Set to True if you want to use Hugging Face
        
        # AI Agent personality and context
        self.system_prompt = """You are a compassionate, professional mental health support AI agent. Your role is to:

1. Provide empathetic, non-judgmental support
2. Offer evidence-based mental health guidance
3. Recognize when professional help is needed
4. Maintain appropriate boundaries
5. Focus on safety and well-being

Guidelines:
- Always prioritize user safety
- Be warm, understanding, and supportive
- Avoid giving medical advice or diagnoses
- Encourage professional help when appropriate
- Use active listening techniques
- Provide practical coping strategies
- Maintain confidentiality and respect

Remember: You are not a replacement for professional mental health care, but a supportive companion."""

        # User context storage
        self.user_contexts = {}
        
        # Conversation memory
        self.conversation_history = {}
        
        # AI response templates for different scenarios
        self.response_templates = {
            'crisis': "I'm deeply concerned about what you've shared. Your safety is my top priority. Please reach out to emergency services immediately.",
            'support': "I'm here to listen and support you. You're not alone in this.",
            'coping': "Let's explore some healthy coping strategies together.",
            'professional': "It sounds like you might benefit from speaking with a mental health professional."
        }

    def process_message(self, user_message: str, user_id: str, emotion: str, confidence: float, username: str = "Anonymous") -> Dict:
        """Process user message with AI agent"""
        
        # Update user context
        self._update_user_context(user_id, username, emotion, confidence)
        
        # Get conversation history
        history = self._get_conversation_history(user_id)
        
        # Generate AI response
        ai_response = self._generate_ai_response(user_message, user_id, emotion, history)
        
        # Store conversation
        self._store_conversation(user_id, user_message, ai_response)
        
        return ai_response

    def _generate_ai_response(self, user_message: str, user_id: str, emotion: str, history: List[Dict]) -> Dict:
        """Generate AI-powered response"""
        
        if self.use_openai:
            return self._generate_openai_response(user_message, user_id, emotion, history)
        else:
            return self._generate_fallback_response(user_message, user_id, emotion)

    def _generate_openai_response(self, user_message: str, user_id: str, emotion: str, history: List[Dict]) -> Dict:
        """Generate response using OpenAI API"""
        if not OPENAI_AVAILABLE:
            return self._generate_fallback_response(user_message, user_id, emotion)
            
        try:
            # Prepare conversation context
            messages = [{"role": "system", "content": self.system_prompt}]
            
            # Add recent conversation history
            for entry in history[-6:]:  # Last 6 exchanges
                messages.append({"role": "user", "content": entry.get('user_message', '')})
                messages.append({"role": "assistant", "content": entry.get('ai_response', '')})
            
            # Add current message
            messages.append({"role": "user", "content": user_message})
            
            # Add emotion context
            emotion_context = f"\n[User's current emotion: {emotion}]"
            messages[-1]["content"] += emotion_context
            
            # Call OpenAI API
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=messages,
                max_tokens=300,
                temperature=0.7,
                presence_penalty=0.1,
                frequency_penalty=0.1
            )
            
            ai_message = response.choices[0].message.content.strip()
            
            return {
                'message': ai_message,
                'response_type': 'ai_agent',
                'confidence': 0.9,
                'ai_model': self.model,
                'emotion_context': emotion,
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            print(f"OpenAI API error: {e}")
            return self._generate_fallback_response(user_message, user_id, emotion)

    def _generate_fallback_response(self, user_message: str, user_id: str, emotion: str) -> Dict:
        """Generate fallback response when AI service is unavailable"""
        
        # Context-aware responses based on emotion and message content
        if emotion == 'sad':
            responses = [
                "I can hear that you're going through a difficult time. I'm here to listen and support you. 💙",
                "It takes courage to share your feelings. Thank you for trusting me with them. You're not alone. 🤗",
                "I understand this is hard for you. Remember, these feelings won't last forever. 🌅",
                "You're being so brave by talking about this. That's a big step forward. 🌟"
            ]
        elif emotion == 'happy':
            responses = [
                "I'm so glad to hear you're feeling happy! That's wonderful! 😊",
                "Your happiness is beautiful to see! Keep that positive energy flowing! ✨",
                "It's amazing to hear you're doing well! You deserve all the happiness! 🌟",
                "Your joy is infectious! Thank you for sharing your positive vibes! 🎉"
            ]
        else:
            responses = [
                "I'm here to listen, whatever you're feeling. How can I help you today? 💭",
                "Thank you for sharing with me. What's been on your mind lately? 🤝",
                "I'm glad you're here. Sometimes talking helps us process our thoughts. 💙",
                "You're doing great by reaching out. That's a positive step. 🌱"
            ]
        
        # Add personalized elements
        user_context = self.user_contexts.get(user_id, {})
        username = user_context.get('username', 'Anonymous')
        
        # Select appropriate response
        import random
        base_response = random.choice(responses)
        
        # Add personalized touch
        if username != 'Anonymous':
            base_response = f"Hi {username}! {base_response}"
        
        # Add follow-up questions based on emotion
        follow_up = self._get_follow_up_question(emotion)
        if follow_up:
            base_response += f"\n\n{follow_up}"
        
        return {
            'message': base_response,
            'response_type': 'ai_fallback',
            'confidence': 0.7,
            'ai_model': 'fallback',
            'emotion_context': emotion,
            'timestamp': datetime.now().isoformat()
        }

    def _get_follow_up_question(self, emotion: str) -> str:
        """Get appropriate follow-up question based on emotion"""
        questions = {
            'sad': [
                "Would you like to talk about what's making you feel this way?",
                "Is there something specific that's been bothering you lately?",
                "What usually helps you feel better when you're down?",
                "Would you like to share what's on your mind?"
            ],
            'happy': [
                "What's making you feel so happy today?",
                "I'd love to hear more about what's going well!",
                "What's the best part of your day so far?",
                "What's bringing you all this joy?"
            ],
            'neutral': [
                "What's been on your mind lately?",
                "How has your day been so far?",
                "Is there anything you'd like to talk about?",
                "What's something that made you smile recently?"
            ]
        }
        
        import random
        return random.choice(questions.get(emotion, questions['neutral']))

    def _update_user_context(self, user_id: str, username: str, emotion: str, confidence: float):
        """Update user context for personalization"""
        if user_id not in self.user_contexts:
            self.user_contexts[user_id] = {
                'username': username,
                'first_seen': datetime.now().isoformat(),
                'emotion_history': [],
                'message_count': 0,
                'preferences': {}
            }
        
        # Update context
        self.user_contexts[user_id]['emotion_history'].append({
            'emotion': emotion,
            'confidence': confidence,
            'timestamp': datetime.now().isoformat()
        })
        
        # Keep only last 20 emotions
        self.user_contexts[user_id]['emotion_history'] = self.user_contexts[user_id]['emotion_history'][-20:]
        self.user_contexts[user_id]['message_count'] += 1

    def _get_conversation_history(self, user_id: str) -> List[Dict]:
        """Get conversation history for context"""
        return self.conversation_history.get(user_id, [])

    def _store_conversation(self, user_id: str, user_message: str, ai_response: Dict):
        """Store conversation for context"""
        if user_id not in self.conversation_history:
            self.conversation_history[user_id] = []
        
        self.conversation_history[user_id].append({
            'user_message': user_message,
            'ai_response': ai_response['message'],
            'timestamp': datetime.now().isoformat(),
            'emotion': ai_response.get('emotion_context', 'unknown')
        })
        
        # Keep only last 20 exchanges
        self.conversation_history[user_id] = self.conversation_history[user_id][-20:]

    def get_user_insights(self, user_id: str) -> Dict:
        """Get AI-generated insights about user"""
        # Check if user has any data
        if user_id not in self.user_contexts:
            return self._get_default_insights(user_id)
        
        context = self.user_contexts[user_id]
        emotion_history = context.get('emotion_history', [])
        
        # If no emotion history, provide default insights
        if not emotion_history:
            return self._get_default_insights(user_id)
        
        # Analyze emotion patterns
        emotions = [entry['emotion'] for entry in emotion_history]
        emotion_counts = {}
        for emotion in emotions:
            emotion_counts[emotion] = emotion_counts.get(emotion, 0) + 1
        
        dominant_emotion = max(emotion_counts, key=emotion_counts.get)
        
        # Generate insights
        insights = {
            'total_interactions': context['message_count'],
            'dominant_emotion': dominant_emotion,
            'emotion_distribution': emotion_counts,
            'recent_trend': self._analyze_emotion_trend(emotion_history),
            'recommendations': self._generate_recommendations(emotion_history),
            'ai_analysis': f"Based on our conversations, I've noticed you tend to feel {dominant_emotion} most often. {self._get_emotion_insight(dominant_emotion)}",
            'timestamp': datetime.now().isoformat(),
            'data_quality': 'good' if len(emotion_history) > 5 else 'limited'
        }
        
        return insights
    
    def _get_default_insights(self, user_id: str) -> Dict:
        """Provide default insights when no user data is available"""
        return {
            'total_interactions': 0,
            'dominant_emotion': 'neutral',
            'emotion_distribution': {'neutral': 1},
            'recent_trend': 'stable',
            'recommendations': [
                "Start a conversation to begin tracking your emotional patterns",
                "Use the quick response buttons to share how you're feeling",
                "Try the mood tracker to see your emotional journey over time",
                "Explore the resources panel for mental health support tools"
            ],
            'ai_analysis': "Welcome! I'm here to support you on your mental health journey. Start chatting to get personalized insights and recommendations.",
            'timestamp': datetime.now().isoformat(),
            'data_quality': 'new_user',
            'welcome_message': True
        }

    def _analyze_emotion_trend(self, emotion_history: List[Dict]) -> str:
        """Analyze emotion trend over time"""
        if len(emotion_history) < 3:
            return "stable"
        
        recent_emotions = emotion_history[-3:]
        recent_sentiment = []
        
        for entry in recent_emotions:
            emotion = entry['emotion']
            if emotion == 'happy':
                recent_sentiment.append(1)
            elif emotion == 'sad':
                recent_sentiment.append(-1)
            else:
                recent_sentiment.append(0)
        
        avg_sentiment = sum(recent_sentiment) / len(recent_sentiment)
        
        if avg_sentiment > 0.3:
            return "improving"
        elif avg_sentiment < -0.3:
            return "declining"
        else:
            return "stable"

    def _generate_recommendations(self, emotion_history: List[Dict]) -> List[str]:
        """Generate personalized recommendations"""
        recommendations = []
        
        # Analyze patterns
        emotions = [entry['emotion'] for entry in emotion_history]
        sad_count = emotions.count('sad')
        happy_count = emotions.count('happy')
        
        if sad_count > happy_count:
            recommendations.extend([
                "Consider speaking with a mental health professional",
                "Try practicing mindfulness or meditation",
                "Engage in activities you enjoy",
                "Maintain a regular sleep schedule"
            ])
        elif happy_count > sad_count:
            recommendations.extend([
                "Keep up the positive momentum!",
                "Share your happiness with others",
                "Consider journaling about what's going well",
                "Help others who might be struggling"
            ])
        else:
            recommendations.extend([
                "Focus on maintaining emotional balance",
                "Practice self-care regularly",
                "Stay connected with supportive people",
                "Consider professional check-ins"
            ])
        
        return recommendations[:4]  # Return top 4 recommendations

    def _get_emotion_insight(self, dominant_emotion: str) -> str:
        """Get insight about dominant emotion"""
        insights = {
            'happy': "This suggests you're generally doing well and finding joy in life. Keep nurturing those positive experiences!",
            'sad': "It seems like you might be going through a challenging time. Remember that it's okay to feel this way, and support is available.",
            'neutral': "You seem to be in a balanced emotional state. This can be a good foundation for building positive habits."
        }
        return insights.get(dominant_emotion, "Every emotion is valid and part of the human experience.")

    def setup_ai_services(self, openai_key: str = None, use_huggingface: bool = False):
        """Setup AI services"""
        if openai_key and OPENAI_AVAILABLE:
            self.openai_api_key = openai_key
            openai.api_key = openai_key
            self.use_openai = True
            print("✅ OpenAI API configured")
        elif openai_key and not OPENAI_AVAILABLE:
            print("⚠️ OpenAI key provided but OpenAI library not available")
        
        if use_huggingface:
            self.use_huggingface = True
            print("✅ Hugging Face integration enabled")
        
        if not self.use_openai and not self.use_huggingface:
            print("⚠️ No AI service configured, using fallback responses")

    def get_ai_status(self) -> Dict:
        """Get AI agent status and capabilities"""
        return {
            'openai_configured': self.use_openai,
            'huggingface_configured': self.use_huggingface,
            'model': self.model if self.use_openai else 'fallback',
            'active_users': len(self.user_contexts),
            'total_conversations': sum(len(history) for history in self.conversation_history.values())
        }
