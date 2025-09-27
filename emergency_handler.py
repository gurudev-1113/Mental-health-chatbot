import requests
import json
from datetime import datetime
import os
from emergency_contacts import EmergencyContactManager

class EmergencyHandler:
    def __init__(self):
        # Initialize emergency contact manager
        self.contact_manager = EmergencyContactManager()
        
        # Emergency contact information
        self.emergency_contacts = {
            'national_suicide_prevention': '988',
            'crisis_text_line': '741741',
            'emergency_services': '911',
            'mental_health_crisis': '988'
        }
        
        # Welfare office contacts (you can customize these based on location)
        self.welfare_offices = {
            'general': {
                'name': 'National Mental Health Crisis Line',
                'phone': '988',
                'website': 'https://suicidepreventionlifeline.org',
                'available': '24/7'
            },
            'text_support': {
                'name': 'Crisis Text Line',
                'phone': 'Text HOME to 741741',
                'website': 'https://www.crisistextline.org',
                'available': '24/7'
            },
            'emergency': {
                'name': 'Emergency Services',
                'phone': '911',
                'website': 'Emergency only',
                'available': '24/7'
            }
        }
        
        # Log file for emergency incidents
        self.log_file = 'emergency_logs.txt'
    
    def handle_emergency(self, user_message, user_id, username='Anonymous'):
        """Handle emergency situations"""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Log the emergency
        self._log_emergency(user_message, user_id, username, timestamp)
        
        # Trigger emergency calls to family and friends
        contact_results = self.contact_manager.trigger_emergency_alerts(user_id, username, user_message)
        
        # Generate emergency response
        emergency_response = self._generate_emergency_response()
        
        # Add contact results to response
        emergency_response['contact_results'] = contact_results
        
        # Log contact results
        self._log_contact_results(user_id, username, contact_results, timestamp)
        
        return emergency_response
    
    def _generate_emergency_response(self):
        """Generate emergency response message"""
        return {
            'message': """🚨 EMERGENCY ALERT - IMMEDIATE HELP AVAILABLE 🚨

I'm deeply concerned about what you've shared. Your life has value and meaning, and there are people who want to help you right now.

🆘 IMMEDIATE ACTION REQUIRED:
• Call 988 (National Suicide Prevention Lifeline) - Available 24/7
• Text HOME to 741741 (Crisis Text Line) - Available 24/7
• Call 911 if you're in immediate danger

💙 YOU ARE NOT ALONE:
• This feeling is temporary, even if it doesn't feel that way
• There are people who care about you and want to help
• Professional help is available and effective
• You don't have to face this alone

🏥 EMERGENCY RESOURCES:
• National Suicide Prevention Lifeline: 988
• Crisis Text Line: Text HOME to 741741
• Emergency Services: 911
• Online Chat: suicidepreventionlifeline.org

Please reach out for help immediately. Your life matters.""",
            'response_type': 'emergency',
            'priority': 'critical',
            'requires_immediate_action': True,
            'contacts_notified': True
        }
    
    def _log_emergency(self, message, user_id, username, timestamp):
        """Log emergency incidents for tracking and follow-up"""
        log_entry = {
            'timestamp': timestamp,
            'user_id': user_id,
            'username': username,
            'message': message,
            'action_taken': 'Emergency response triggered',
            'contacts_notified': True
        }
        
        try:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(json.dumps(log_entry) + '\n')
        except Exception as e:
            print(f"Error logging emergency: {e}")
    
    def _log_contact_results(self, user_id, username, contact_results, timestamp):
        """Log contact results for tracking"""
        log_entry = {
            'timestamp': timestamp,
            'user_id': user_id,
            'username': username,
            'action': 'Emergency contacts notified',
            'calls_made': len(contact_results.get('calls_made', [])),
            'sms_sent': len(contact_results.get('sms_sent', [])),
            'emails_sent': len(contact_results.get('emails_sent', [])),
            'errors': contact_results.get('errors', [])
        }
        
        try:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(json.dumps(log_entry) + '\n')
        except Exception as e:
            print(f"Error logging contact results: {e}")
    
    def get_welfare_office_contacts(self):
        """Get welfare office contact information"""
        return self.welfare_offices
    
    def send_emergency_notification(self, user_info, message):
        """Send emergency notification to administrators (placeholder)"""
        # In a real implementation, this would:
        # 1. Send email/SMS alerts to administrators
        # 2. Create incident tickets
        # 3. Notify emergency services if needed
        # 4. Log to monitoring systems
        
        notification = {
            'timestamp': datetime.now().isoformat(),
            'user_id': user_info.get('user_id'),
            'username': user_info.get('username', 'Anonymous'),
            'message': message,
            'severity': 'CRITICAL',
            'action_required': 'Immediate intervention needed'
        }
        
        print(f"🚨 EMERGENCY NOTIFICATION: {notification}")
        return notification
    
    def analyze_image_for_self_harm(self, image_data):
        """Analyze uploaded image for self-harm indicators (placeholder)"""
        # In a real implementation, this would use:
        # 1. Computer vision APIs (Google Vision, AWS Rekognition)
        # 2. Machine learning models trained on self-harm detection
        # 3. Content moderation services
        
        # For now, we'll implement basic file type checking
        dangerous_file_types = ['.jpg', '.jpeg', '.png', '.gif', '.bmp']
        
        # This is a simplified check - real implementation would analyze image content
        if any(image_data.lower().endswith(ext) for ext in dangerous_file_types):
            return {
                'is_self_harm': True,  # Placeholder - would need actual image analysis
                'confidence': 0.8,
                'action_required': 'Immediate intervention needed',
                'message': 'Image analysis detected potential self-harm content'
            }
        
        return {
            'is_self_harm': False,
            'confidence': 0.0,
            'action_required': 'None',
            'message': 'No self-harm indicators detected'
        }
