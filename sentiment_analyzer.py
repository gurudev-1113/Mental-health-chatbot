import nltk
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import re
from datetime import datetime

class SentimentAnalyzer:
    def __init__(self):
        # Download required NLTK data
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            try:
                nltk.download('punkt', quiet=True)
            except Exception as e:
                print(f"Warning: Could not download punkt tokenizer: {e}")
        
        try:
            nltk.data.find('corpora/stopwords')
        except LookupError:
            try:
                nltk.download('stopwords', quiet=True)
            except Exception as e:
                print(f"Warning: Could not download stopwords: {e}")
        
        self.analyzer = SentimentIntensityAnalyzer()
        
        # Emotion keywords
        self.happy_keywords = [
            'happy', 'joy', 'excited', 'great', 'wonderful', 'amazing', 'fantastic',
            'love', 'loved', 'awesome', 'brilliant', 'excellent', 'perfect',
            'celebrate', 'celebration', 'party', 'fun', 'laugh', 'smile', 'smiling',
            'good', 'better', 'best', 'improved', 'progress', 'success', 'achievement',
            'thrilled', 'ecstatic', 'delighted', 'cheerful', 'glad', 'pleased',
            'overjoyed', 'blissful', 'elated', 'jubilant', 'euphoric', 'radiant',
            'vibrant', 'energetic', 'upbeat', 'positive', 'optimistic', 'confident'
        ]
        
        self.sad_keywords = [
            'sad', 'depressed', 'down', 'upset', 'crying', 'tears', 'hurt',
            'pain', 'painful', 'awful', 'terrible', 'horrible', 'bad', 'worse',
            'worst', 'struggle', 'struggling', 'difficult', 'hard', 'tough',
            'lonely', 'alone', 'isolated', 'hopeless', 'helpless', 'lost',
            'anxiety', 'anxious', 'worried', 'stress', 'stressed', 'overwhelmed',
            'feeling', 'really', 'today', 'tonight', 'morning', 'evening',
            'blue', 'low', 'miserable', 'unhappy', 'disappointed', 'frustrated',
            'angry', 'mad', 'annoyed', 'bothered', 'troubled', 'concerned'
        ]
        
        # Emergency keywords that require immediate intervention
        self.emergency_keywords = [
            'suicide', 'kill myself', 'end my life', 'not worth living',
            'want to die', 'better off dead', 'self harm', 'cut myself',
            'hurt myself', 'harm myself', 'suicidal', 'ending it all',
            'give up', 'no point', 'worthless', 'burden', 'everyone hates me',
            'no one cares', 'better without me', 'final goodbye', 'last message',
            'goodbye forever', 'never see me again', 'final act', 'last resort',
            'commit suicide', 'take my life', 'end everything', 'final solution',
            'die', 'death', 'dead', 'killing', 'kill', 'harm', 'hurt'
        ]
        
        self.neutral_keywords = [
            'okay', 'fine', 'normal', 'regular', 'average', 'mediocre',
            'neutral', 'indifferent', 'meh', 'whatever', 'so-so'
        ]

    def analyze(self, text):
        """Analyze sentiment of the given text"""
        # Clean text
        cleaned_text = self._clean_text(text)
        
        # Check for emergency keywords first
        is_emergency = self._check_emergency_keywords(cleaned_text)
        
        # Get VADER sentiment scores
        scores = self.analyzer.polarity_scores(cleaned_text)
        
        # Determine emotion based on compound score and keywords
        emotion = self._determine_emotion(cleaned_text, scores)
        
        # Calculate confidence
        confidence = abs(scores['compound'])
        
        return {
            'emotion': emotion,
            'confidence': confidence,
            'scores': scores,
            'text': cleaned_text,
            'is_emergency': is_emergency
        }
    
    def _clean_text(self, text):
        """Clean and preprocess text"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but keep basic punctuation
        text = re.sub(r'[^\w\s\.\!\?\,]', '', text)
        
        return text.strip()
    
    def _check_emergency_keywords(self, text):
        """Check if text contains emergency keywords"""
        text_lower = text.lower()
        
        # Check for exact matches and partial matches
        for keyword in self.emergency_keywords:
            if keyword in text_lower:
                return True
        
        # Check for variations and misspellings
        emergency_patterns = [
            r'\b(suicide|suicidal)\b',
            r'\b(kill|killing)\s+(myself|me)\b',
            r'\b(end|ending)\s+(my\s+)?life\b',
            r'\b(self\s+harm|selfharm)\b',
            r'\b(cut|cutting)\s+(myself|me)\b',
            r'\b(hurt|hurting)\s+(myself|me)\b',
            r'\b(want|wanting)\s+to\s+die\b',
            r'\b(better\s+off\s+dead)\b',
            r'\b(not\s+worth\s+living)\b',
            r'\b(die|death|dead)\b',
            r'\b(kill|killing)\b',
            r'\b(harm|hurting)\b',
            r'\b(i\s+die|i\s+want\s+to\s+die)\b',
            r'\b(end\s+it\s+all)\b',
            r'\b(give\s+up)\b'
        ]
        
        for pattern in emergency_patterns:
            if re.search(pattern, text_lower):
                return True
        
        return False
    
    def _determine_emotion(self, text, scores):
        """Determine emotion based on scores and keywords"""
        compound_score = scores['compound']
        
        # Check for emotion keywords
        words = text.split()
        happy_count = sum(1 for word in words if word in self.happy_keywords)
        sad_count = sum(1 for word in words if word in self.sad_keywords)
        neutral_count = sum(1 for word in words if word in self.neutral_keywords)
        
        # Keyword-based emotion detection
        if sad_count > happy_count and sad_count > neutral_count:
            return 'sad'
        elif happy_count > sad_count and happy_count > neutral_count:
            return 'happy'
        elif neutral_count > 0 and abs(compound_score) < 0.1:
            return 'neutral'
        
        # Score-based emotion detection
        if compound_score >= 0.1:
            return 'happy'
        elif compound_score <= -0.1:
            return 'sad'
        else:
            return 'neutral'
    
    def get_sentiment_summary(self, sentiment_history):
        """Get summary of user's sentiment over time"""
        if not sentiment_history:
            return {'message': 'No sentiment data available'}
        
        emotions = [entry['emotion'] for entry in sentiment_history]
        recent_emotions = emotions[-5:] if len(emotions) >= 5 else emotions
        
        # Count emotions
        emotion_counts = {
            'happy': emotions.count('happy'),
            'sad': emotions.count('sad'),
            'neutral': emotions.count('neutral')
        }
        
        # Determine overall mood
        dominant_emotion = max(emotion_counts, key=emotion_counts.get)
        
        # Calculate trend
        trend = 'stable'
        if len(recent_emotions) >= 3:
            recent_trend = recent_emotions[-3:]
            if recent_trend.count('happy') > recent_trend.count('sad'):
                trend = 'improving'
            elif recent_trend.count('sad') > recent_trend.count('happy'):
                trend = 'declining'
        
        return {
            'total_messages': len(emotions),
            'dominant_emotion': dominant_emotion,
            'emotion_counts': emotion_counts,
            'trend': trend,
            'recent_emotions': recent_emotions,
            'message': f"Your overall mood seems {dominant_emotion} with a {trend} trend."
        }
