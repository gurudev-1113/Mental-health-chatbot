import random
import json
from datetime import datetime

class ResponseGenerator:
    def __init__(self):
        self.jokes = [
            "Why don't scientists trust atoms? Because they make up everything! 😄",
            "I told my wife she was drawing her eyebrows too high. She looked surprised! 😂",
            "Why don't eggs tell jokes? They'd crack each other up! 🥚",
            "What do you call a fake noodle? An impasta! 🍝",
            "Why did the scarecrow win an award? He was outstanding in his field! 🌾",
            "What do you call a bear with no teeth? A gummy bear! 🐻",
            "Why don't skeletons fight each other? They don't have the guts! 💀",
            "What do you call a fish wearing a bowtie? So-fish-ticated! 🐠",
            "Why did the math book look so sad? Because it had too many problems! 📚",
            "What do you call a dinosaur that crashes his car? Tyrannosaurus Wrecks! 🦕",
            "Why don't oysters donate to charity? Because they are shellfish! 🦪",
            "What do you call a can opener that doesn't work? A can't opener! 🥫",
            "Why did the coffee file a police report? It got mugged! ☕",
            "What do you call a belt made of watches? A waist of time! ⏰",
            "Why don't scientists trust stairs? Because they're always up to something! 🪜",
            "What do you call a sleeping bull? A bulldozer! 🐂",
            "Why did the bicycle fall over? Because it was two-tired! 🚲",
            "What do you call a bear with no teeth? A gummy bear! 🐻",
            "Why don't eggs tell jokes? They'd crack each other up! 🥚",
            "What do you call a fake noodle? An impasta! 🍝",
            "Why did the scarecrow win an award? He was outstanding in his field! 🌾",
            "What do you call a fish wearing a bowtie? So-fish-ticated! 🐠",
            "Why did the math book look so sad? Because it had too many problems! 📚",
            "What do you call a dinosaur that crashes his car? Tyrannosaurus Wrecks! 🦕",
            "Why don't oysters donate to charity? Because they are shellfish! 🦪",
            "What do you call a can opener that doesn't work? A can't opener! 🥫",
            "Why did the coffee file a police report? It got mugged! ☕",
            "What do you call a belt made of watches? A waist of time! ⏰",
            "Why don't scientists trust stairs? Because they're always up to something! 🪜",
            "What do you call a sleeping bull? A bulldozer! 🐂",
            "Why did the bicycle fall over? Because it was two-tired! 🚲",
            "What do you call a bear with no teeth? A gummy bear! 🐻",
            "Why don't eggs tell jokes? They'd crack each other up! 🥚",
            "What do you call a fake noodle? An impasta! 🍝",
            "Why did the scarecrow win an award? He was outstanding in his field! 🌾",
            "What do you call a fish wearing a bowtie? So-fish-ticated! 🐠",
            "Why did the math book look so sad? Because it had too many problems! 📚",
            "What do you call a dinosaur that crashes his car? Tyrannosaurus Wrecks! 🦕",
            "Why don't oysters donate to charity? Because they are shellfish! 🦪",
            "What do you call a can opener that doesn't work? A can't opener! 🥫",
            "Why did the coffee file a police report? It got mugged! ☕",
            "What do you call a belt made of watches? A waist of time! ⏰",
            "Why don't scientists trust stairs? Because they're always up to something! 🪜",
            "What do you call a sleeping bull? A bulldozer! 🐂",
            "Why did the bicycle fall over? Because it was two-tired! 🚲"
        ]
        
        self.memes = [
            "🎭 Here's a virtual hug! *hugs* You're stronger than you think!",
            "🐱 Imagine a cat trying to fit in a box that's too small... that's life sometimes! 😸",
            "🌱 Remember: even the tallest trees started as tiny seeds! You're growing!",
            "☀️ The sun doesn't stop shining just because it's cloudy. You're still amazing!",
            "🎈 Like a balloon, you might feel deflated now, but you can always be filled with joy again!",
            "🦋 You're like a caterpillar - going through a tough time, but you'll emerge as something beautiful!",
            "🌈 After every storm comes a rainbow. Your rainbow is coming!",
            "💪 You're not alone in this journey. I'm here cheering for you!",
            "🎪 Life is like a circus - sometimes you're the clown, sometimes you're the star!",
            "🍕 Even pizza has its ups and downs (crust), but it's still delicious! You're still awesome!"
        ]
        
        self.celebrations = [
            "🎉 That's fantastic! Your happiness is contagious! 🌟",
            "🎊 Wonderful! I'm so happy to hear you're feeling great! ✨",
            "🎈 Amazing! Your positive energy is lighting up the chat! 💫",
            "🎁 That's wonderful news! Keep spreading that joy! 🌈",
            "🎪 Fantastic! You're absolutely shining today! ☀️",
            "🎭 Excellent! Your happiness makes my day brighter too! 🌻",
            "🎨 Beautiful! You're painting the world with your joy! 🖌️",
            "🎵 Wonderful! You're like music to my ears! 🎶",
            "🎯 Perfect! You're hitting all the right notes today! 🎼",
            "🎲 Lucky you! Your positive vibes are rolling in! 🍀"
        ]
        
        self.party_songs = [
            "🎵 Party Song Suggestion: 'Happy' by Pharrell Williams - Perfect for your mood! 🎶",
            "🎵 Party Song Suggestion: 'Uptown Funk' by Bruno Mars - Get that groove going! 🎶",
            "🎵 Party Song Suggestion: 'Can't Stop the Feeling' by Justin Timberlake - Dance it out! 🎶",
            "🎵 Party Song Suggestion: 'Good as Hell' by Lizzo - You're feeling amazing! 🎶",
            "🎵 Party Song Suggestion: 'Shake It Off' by Taylor Swift - Keep that positive energy! 🎶",
            "🎵 Party Song Suggestion: 'I Gotta Feeling' by Black Eyed Peas - Tonight's gonna be a good night! 🎶",
            "🎵 Party Song Suggestion: 'Don't Stop Me Now' by Queen - You're unstoppable! 🎶",
            "🎵 Party Song Suggestion: 'Walking on Sunshine' by Katrina and the Waves - You're glowing! 🎶",
            "🎵 Party Song Suggestion: 'Celebration' by Kool & the Gang - Time to celebrate! 🎶",
            "🎵 Party Song Suggestion: 'Happy Together' by The Turtles - Spread that joy! 🎶"
        ]
        
        self.party_vibes = [
            "🎉 PARTY VIBE: Turn up the music and dance like nobody's watching! 💃🕺",
            "🎉 PARTY VIBE: Blast your favorite playlist and sing at the top of your lungs! 🎤🎵",
            "🎉 PARTY VIBE: Call your friends and plan a spontaneous celebration! 📞🎊",
            "🎉 PARTY VIBE: Put on your dancing shoes and let loose! 👟💃",
            "🎉 PARTY VIBE: Create a mini dance party in your room! 🏠🎶",
            "🎉 PARTY VIBE: Share your happiness with the world - it's contagious! 🌍✨",
            "🎉 PARTY VIBE: Take a victory lap around your space! 🏃‍♂️🏆",
            "🎉 PARTY VIBE: Do a happy dance - you deserve it! 🕺💫",
            "🎉 PARTY VIBE: Celebrate with your favorite treat or drink! 🍰🥤",
            "🎉 PARTY VIBE: Spread positive vibes everywhere you go! 🌈💖"
        ]
        
        self.supportive_responses = {
            'sad': [
                "I can hear that you're going through a tough time. It's okay to feel this way. 💙",
                "Your feelings are valid, and I'm here to listen. You're not alone in this. 🤗",
                "It takes courage to share your feelings. Thank you for trusting me with them. 💜",
                "I understand this is difficult for you. Remember, this feeling won't last forever. 🌅",
                "You're being so brave by talking about this. That's a big step forward. 🌟"
            ],
            'neutral': [
                "I'm here to listen, whatever you're feeling. Sometimes neutral is just fine. 😊",
                "It's okay to feel neutral sometimes. Life has its ups and downs. 🌊",
                "I'm glad you're sharing with me. How can I help you feel better? 💭",
                "Sometimes we just need someone to talk to. I'm here for you. 🤝",
                "Thank you for being honest about how you're feeling. That's important. 💙"
            ],
            'happy': [
                "I'm so glad to hear you're feeling happy! That's wonderful! 😊",
                "Your happiness is beautiful to see! Keep that positive energy flowing! ✨",
                "It's amazing to hear you're doing well! You deserve all the happiness! 🌟",
                "Your joy is infectious! Thank you for sharing your positive vibes! 🎉",
                "I love hearing about your happiness! You're absolutely glowing! ☀️"
            ]
        }
        
        self.follow_up_questions = {
            'sad': [
                "Would you like to talk about what's making you feel this way?",
                "Is there something specific that's been bothering you lately?",
                "Would you like to hear a joke to help lift your spirits?",
                "What usually helps you feel better when you're down?",
                "Would you like to share what's on your mind?"
            ],
            'neutral': [
                "What's been on your mind lately?",
                "How has your day been so far?",
                "Is there anything you'd like to talk about?",
                "What's something that made you smile recently?",
                "How are you feeling about things in general?"
            ],
            'happy': [
                "What's making you feel so happy today?",
                "I'd love to hear more about what's going well!",
                "What's the best part of your day so far?",
                "Is there something exciting happening in your life?",
                "What's bringing you all this joy?"
            ]
        }

    def generate_response(self, user_message, emotion, confidence, username):
        """Generate appropriate response based on user's emotion"""
        response_type = "supportive"
        base_response = random.choice(self.supportive_responses[emotion])
        
        # Add emotion-specific elements
        if emotion == 'sad':
            if confidence > 0.1:  # Lower threshold for sadness - always try to help
                # Always give jokes for sad users (80% chance) or memes (20% chance)
                if random.random() < 0.8:  # 80% chance for jokes
                    joke = random.choice(self.jokes)
                    base_response += f"\n\nHere's a funny joke to cheer you up: {joke}"
                    response_type = "joke"
                else:  # 20% chance for memes
                    meme = random.choice(self.memes)
                    base_response += f"\n\n{meme}"
                    response_type = "meme"
            else:
                # Add follow-up question
                question = random.choice(self.follow_up_questions['sad'])
                base_response += f"\n\n{question}"
                response_type = "question"
        
        elif emotion == 'happy':
            if confidence > 0.3:  # Lower threshold for happiness celebrations
                celebration = random.choice(self.celebrations)
                base_response = f"{celebration}\n\n{base_response}"
                
                # Add party song suggestion (70% chance)
                if random.random() < 0.7:
                    party_song = random.choice(self.party_songs)
                    base_response += f"\n\n{party_song}"
                
                # Add party vibe (60% chance)
                if random.random() < 0.6:
                    party_vibe = random.choice(self.party_vibes)
                    base_response += f"\n\n{party_vibe}"
                
                response_type = "celebration"
            else:
                question = random.choice(self.follow_up_questions['happy'])
                base_response += f"\n\n{question}"
                response_type = "question"
        
        else:  # neutral
            question = random.choice(self.follow_up_questions['neutral'])
            base_response += f"\n\n{question}"
            response_type = "question"
        
        # Add personalized touch
        if username and username != 'Anonymous':
            base_response = f"Hi {username}! {base_response}"
        
        return {
            'message': base_response,
            'response_type': response_type,
            'emotion_detected': emotion,
            'confidence': confidence
        }
    
    def get_emergency_resources(self):
        """Provide emergency mental health resources"""
        return {
            'message': """If you're having thoughts of self-harm or suicide, please reach out for help immediately:

🚨 Emergency Resources:
• National Suicide Prevention Lifeline: 988 (US)
• Crisis Text Line: Text HOME to 741741
• Emergency Services: 911

💙 You matter, and help is available. You're not alone in this.""",
            'response_type': 'emergency',
            'resources': [
                'National Suicide Prevention Lifeline: 988',
                'Crisis Text Line: Text HOME to 741741',
                'Emergency Services: 911'
            ]
        }
