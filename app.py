from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit, join_room, leave_room
import json
import random
from datetime import datetime
from sentiment_analyzer import SentimentAnalyzer
from response_generator import ResponseGenerator
from emergency_handler import EmergencyHandler
from emergency_contacts import EmergencyContactManager
from ai_agent import MentalHealthAIAgent

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mental_health_chatbot_secret_key'
socketio = SocketIO(app, cors_allowed_origins="*")

# Initialize components
sentiment_analyzer = SentimentAnalyzer()
response_generator = ResponseGenerator()
emergency_handler = EmergencyHandler()
contact_manager = EmergencyContactManager()
ai_agent = MentalHealthAIAgent()

# Store active users
active_users = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload_image', methods=['POST'])
def upload_image():
    """Handle image uploads for self-harm detection"""
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400
        
        image_file = request.files['image']
        if image_file.filename == '':
            return jsonify({'error': 'No image file selected'}), 400
        
        # Get user info
        user_id = request.form.get('user_id', 'unknown')
        username = request.form.get('username', 'Anonymous')
        
        # Analyze image for self-harm content
        image_analysis = emergency_handler.analyze_image_for_self_harm(image_file.filename)
        
        if image_analysis['is_self_harm']:
            print(f"🚨 SELF-HARM IMAGE DETECTED from user {username}")
            
            # Handle emergency situation
            emergency_response = emergency_handler.handle_emergency(
                f"User uploaded potential self-harm image: {image_file.filename}", 
                user_id, 
                username
            )
            
            # Send emergency notification
            emergency_handler.send_emergency_notification({
                'user_id': user_id,
                'username': username,
                'message': f"Uploaded image: {image_file.filename}"
            }, f"Self-harm image detected: {image_file.filename}")
            
            return jsonify({
                'status': 'emergency',
                'message': emergency_response['message'],
                'action_required': 'Immediate intervention needed'
            })
        
        return jsonify({
            'status': 'safe',
            'message': 'Image uploaded successfully',
            'analysis': image_analysis
        })
        
    except Exception as e:
        print(f"Error processing image upload: {e}")
        return jsonify({'error': 'Error processing image'}), 500

@app.route('/emergency_contacts', methods=['GET', 'POST'])
def manage_emergency_contacts():
    """Manage emergency contacts for a user"""
    if request.method == 'GET':
        # Get contacts for a user
        user_id = request.args.get('user_id')
        if not user_id:
            return jsonify({'error': 'User ID required'}), 400
        
        contacts = contact_manager.get_user_contacts(user_id)
        return jsonify({'contacts': contacts})
    
    elif request.method == 'POST':
        # Add new contact
        data = request.get_json()
        user_id = data.get('user_id')
        contact_info = data.get('contact_info')
        
        if not user_id or not contact_info:
            return jsonify({'error': 'User ID and contact info required'}), 400
        
        success = contact_manager.add_emergency_contact(user_id, contact_info)
        if success:
            return jsonify({'status': 'success', 'message': 'Contact added successfully'})
        else:
            return jsonify({'error': 'Failed to add contact'}), 500

@app.route('/emergency_contacts/<user_id>/<contact_type>/<int:contact_index>', methods=['DELETE'])
def remove_emergency_contact(user_id, contact_type, contact_index):
    """Remove an emergency contact"""
    removed_contact = contact_manager.remove_contact(user_id, contact_type, contact_index)
    if removed_contact:
        return jsonify({'status': 'success', 'message': 'Contact removed successfully'})
    else:
        return jsonify({'error': 'Contact not found'}), 404

@app.route('/setup_emergency_contacts', methods=['POST'])
def setup_emergency_contacts():
    """Setup emergency contacts for a new user"""
    data = request.get_json()
    user_id = data.get('user_id')
    username = data.get('username', 'Anonymous')
    
    if not user_id:
        return jsonify({'error': 'User ID required'}), 400
    
    # Add default emergency services
    contact_manager.add_default_emergency_services(user_id)
    
    return jsonify({
        'status': 'success',
        'message': 'Default emergency contacts added',
        'contacts': contact_manager.get_user_contacts(user_id)
    })

@app.route('/ai_status', methods=['GET'])
def get_ai_status():
    """Get AI agent status"""
    return jsonify(ai_agent.get_ai_status())

@app.route('/ai_insights/<user_id>', methods=['GET'])
def get_ai_insights(user_id):
    """Get AI-generated insights for a user"""
    insights = ai_agent.get_user_insights(user_id)
    return jsonify(insights)

@app.route('/setup_ai', methods=['POST'])
def setup_ai():
    """Setup AI services"""
    data = request.get_json()
    openai_key = data.get('openai_key')
    use_huggingface = data.get('use_huggingface', False)
    
    ai_agent.setup_ai_services(openai_key, use_huggingface)
    
    return jsonify({
        'status': 'success',
        'message': 'AI services configured',
        'ai_status': ai_agent.get_ai_status()
    })

@socketio.on('connect')
def handle_connect():
    print(f'User connected: {request.sid}')
    emit('status', {'message': 'Connected to Mental Health Support Chatbot'})

@socketio.on('disconnect')
def handle_disconnect():
    print(f'User disconnected: {request.sid}')
    if request.sid in active_users:
        del active_users[request.sid]

@socketio.on('join')
def handle_join(data):
    username = data.get('username', 'Anonymous')
    user_id = request.sid
    
    active_users[user_id] = {
        'username': username,
        'join_time': datetime.now(),
        'message_count': 0,
        'sentiment_history': []
    }
    
    # Setup emergency contacts for new user
    contact_manager.add_default_emergency_services(user_id)
    
    join_room(user_id)
    emit('status', {'message': f'Welcome {username}! I\'m here to support you. Share your feelings with me.'})

@socketio.on('message')
def handle_message(data):
    user_id = request.sid
    message = data.get('message', '')
    username = active_users.get(user_id, {}).get('username', 'Anonymous')
    
    if not message.strip():
        return
    
    # Update user message count
    if user_id in active_users:
        active_users[user_id]['message_count'] += 1
    
    # Analyze sentiment
    sentiment_result = sentiment_analyzer.analyze(message)
    emotion = sentiment_result['emotion']
    confidence = sentiment_result['confidence']
    is_emergency = sentiment_result.get('is_emergency', False)
    
    # Debug output
    print(f"User: {username}, Message: '{message}', Emotion: {emotion}, Confidence: {confidence}, Emergency: {is_emergency}")
    
    # Handle emergency situations
    if is_emergency:
        print(f"🚨 EMERGENCY DETECTED for user {username}: {message}")
        
        # Generate emergency response
        emergency_response = emergency_handler.handle_emergency(message, user_id, username)
        
        # Send emergency notification to administrators
        emergency_handler.send_emergency_notification({
            'user_id': user_id,
            'username': username,
            'message': message
        }, message)
        
        # Emit emergency response
        emit('bot_response', {
            'message': emergency_response['message'],
            'emotion': 'emergency',
            'confidence': 1.0,
            'response_type': 'emergency',
            'priority': 'critical',
            'timestamp': datetime.now().strftime('%H:%M:%S')
        }, room=user_id)
        
        # Emit user message for display
        emit('user_message', {
            'username': username,
            'message': message,
            'timestamp': datetime.now().strftime('%H:%M:%S')
        }, room=user_id)
        
        return  # Exit early for emergency situations
    
    # Store sentiment history
    if user_id in active_users:
        active_users[user_id]['sentiment_history'].append({
            'emotion': emotion,
            'confidence': confidence,
            'timestamp': datetime.now()
        })
    
    # Generate AI-powered response
    ai_response = ai_agent.process_message(message, user_id, emotion, confidence, username)
    
    # Also generate traditional response for comparison/fallback
    traditional_response = response_generator.generate_response(message, emotion, confidence, username)
    
    # Use AI response if available, otherwise fall back to traditional
    if ai_response.get('response_type') == 'ai_agent':
        response_data = ai_response
        print(f"AI Response Type: {response_data['response_type']}")
    else:
        response_data = traditional_response
        print(f"Traditional Response Type: {response_data['response_type']}")
    
    # Emit response back to user
    emit('bot_response', {
        'message': response_data['message'],
        'emotion': emotion,
        'confidence': confidence,
        'response_type': response_data['response_type'],
        'ai_model': response_data.get('ai_model', 'traditional'),
        'timestamp': datetime.now().strftime('%H:%M:%S')
    }, room=user_id)
    
    # Emit user message for display
    emit('user_message', {
        'username': username,
        'message': message,
        'timestamp': datetime.now().strftime('%H:%M:%S')
    }, room=user_id)

@socketio.on('get_sentiment_summary')
def handle_sentiment_summary():
    user_id = request.sid
    if user_id in active_users and active_users[user_id]['sentiment_history']:
        history = active_users[user_id]['sentiment_history']
        summary = sentiment_analyzer.get_sentiment_summary(history)
        emit('sentiment_summary', summary, room=user_id)

if __name__ == '__main__':
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)
