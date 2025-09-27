import json
import os
from datetime import datetime
from twilio.rest import Client
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

# ✅ Load environment variables from .env
load_dotenv()

class EmergencyContactManager:
    def __init__(self):
        self.contacts_file = 'emergency_contacts.json'
        self.load_contacts()

        # ✅ Twilio configuration (from .env)
        self.twilio_account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        self.twilio_auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        self.twilio_phone_number = os.getenv('TWILIO_PHONE_NUMBER')

        # ✅ Email configuration (from .env)
        self.smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
        self.smtp_port = int(os.getenv('SMTP_PORT', '587'))
        self.email_username = os.getenv('EMAIL_USERNAME')
        self.email_password = os.getenv('EMAIL_PASSWORD')

        # ✅ Initialize Twilio client
        try:
            self.twilio_client = Client(self.twilio_account_sid, self.twilio_auth_token)
        except Exception as e:
            print(f"Warning: Twilio not configured: {e}")
            self.twilio_client = None

    def load_contacts(self):
        """Load emergency contacts from file"""
        if os.path.exists(self.contacts_file):
            try:
                with open(self.contacts_file, 'r') as f:
                    self.contacts = json.load(f)
            except Exception as e:
                print(f"Error loading contacts: {e}")
                self.contacts = {}
        else:
            self.contacts = {}

    def save_contacts(self):
        """Save emergency contacts to file"""
        try:
            with open(self.contacts_file, 'w') as f:
                json.dump(self.contacts, f, indent=2)
        except Exception as e:
            print(f"Error saving contacts: {e}")

    def add_emergency_contact(self, user_id, contact_info):
        """Add emergency contact for a user"""
        if user_id not in self.contacts:
            self.contacts[user_id] = {
                'family': [],
                'friends': [],
                'emergency_services': [],
                'last_updated': datetime.now().isoformat()
            }

        contact_type = contact_info.get('type', 'family')
        if contact_type not in self.contacts[user_id]:
            self.contacts[user_id][contact_type] = []

        # ✅ Ensure Indian phone format (+91)
        phone = contact_info.get('phone', '').replace(' ', '').replace('-', '')
        if not phone.startswith('+91'):
            if phone.startswith('0'):
                phone = '+91' + phone[1:]
            elif phone.isdigit():
                phone = '+91' + phone

        contact_data = {
            'name': contact_info.get('name', 'Unknown'),
            'phone': phone,
            'email': contact_info.get('email', ''),
            'relationship': contact_info.get('relationship', 'Family'),
            'priority': contact_info.get('priority', 'high'),
            'added_date': datetime.now().isoformat()
        }
        self.contacts[user_id][contact_type].append(contact_data)
        self.save_contacts()
        return True

    def get_user_contacts(self, user_id):
        """Get all emergency contacts for a user"""
        return self.contacts.get(user_id, {
            'family': [], 'friends': [], 'emergency_services': [], 'last_updated': None
        })

    def trigger_emergency_alerts(self, user_id, username, emergency_message):
        """Trigger emergency alerts (call, SMS, email)"""
        user_contacts = self.get_user_contacts(user_id)
        results = {'calls_made': [], 'sms_sent': [], 'emails_sent': [], 'errors': []}

        all_contacts = []
        for contact_type in ['family', 'friends', 'emergency_services']:
            all_contacts.extend(user_contacts.get(contact_type, []))

        if not all_contacts:
            results['errors'].append('No emergency contacts found for user')
            return results

        all_contacts.sort(key=lambda x: 0 if x.get('priority') == 'high' else 1)

        for contact in all_contacts:
            try:
                if contact.get('phone'):
                    results['calls_made'].append(self.make_emergency_call(contact, username, emergency_message))
                    results['sms_sent'].append(self.send_emergency_sms(contact, username, emergency_message))

                if contact.get('email'):
                    results['emails_sent'].append(self.send_emergency_email(contact, username, emergency_message))

            except Exception as e:
                results['errors'].append(f"Error contacting {contact.get('name', 'Unknown')}: {str(e)}")

        return results

    def make_emergency_call(self, contact, username, emergency_message):
        """Make emergency phone call using Twilio"""
        if not self.twilio_client:
            return {'status': 'failed', 'reason': 'Twilio not configured'}

        try:
            call_message = f"""
            🚨 EMERGENCY ALERT 🚨
            {username} may be in danger. Message: {emergency_message}
            Please check immediately. Call Indian helplines if needed:
            - 112 (All-in-One Emergency)
            - 1091 (Women Helpline)
            - 1800-599-0019 (Suicide Prevention - Vandrevala Foundation)
            """
            call = self.twilio_client.calls.create(
                twiml=f'<Response><Say>{call_message}</Say></Response>',
                to=contact['phone'],
                from_=self.twilio_phone_number
            )
            return {'status': 'success', 'contact_name': contact['name'], 'phone': contact['phone'], 'call_sid': call.sid}
        except Exception as e:
            return {'status': 'failed', 'contact_name': contact['name'], 'phone': contact['phone'], 'error': str(e)}

    def send_emergency_sms(self, contact, username, emergency_message):
        """Send emergency SMS using Twilio"""
        if not self.twilio_client:
            return {'status': 'failed', 'reason': 'Twilio not configured'}

        try:
            sms_body = f"""
            🚨 EMERGENCY ALERT 🚨
            {username} may be in danger.
            Message: "{emergency_message}"

            📞 Indian Emergency Numbers:
            • 112 - All-in-One Emergency
            • 1091 - Women Helpline
            • 1800-599-0019 - Suicide Prevention (Vandrevala Foundation)
            """
            message = self.twilio_client.messages.create(
                body=sms_body,
                from_=self.twilio_phone_number,
                to=contact['phone']
            )
            return {'status': 'success', 'contact_name': contact['name'], 'phone': contact['phone'], 'message_sid': message.sid}
        except Exception as e:
            return {'status': 'failed', 'contact_name': contact['name'], 'phone': contact['phone'], 'error': str(e)}

    def send_emergency_email(self, contact, username, emergency_message):
        """Send emergency email"""
        try:
            msg = MIMEMultipart()
            msg['From'] = self.email_username
            msg['To'] = contact['email']
            msg['Subject'] = f"🚨 EMERGENCY ALERT - {username} needs immediate help"

            email_body = f"""
            🚨 EMERGENCY ALERT 🚨

            {username} may be in danger.
            Message: "{emergency_message}"

            📞 Indian Emergency Helplines:
            • 112 - All-in-One Emergency
            • 1091 - Women Helpline
            • 1800-599-0019 - Suicide Prevention (Vandrevala Foundation)

            This is an automated alert from the Mental Health Support Chatbot.
            Please check on {username} immediately.
            """

            msg.attach(MIMEText(email_body, 'plain'))

            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.email_username, self.email_password)
            server.sendmail(self.email_username, contact['email'], msg.as_string())
            server.quit()

            return {'status': 'success', 'contact_name': contact['name'], 'email': contact['email']}
        except Exception as e:
            return {'status': 'failed', 'contact_name': contact['name'], 'email': contact['email'], 'error': str(e)}

    def add_default_emergency_services(self, user_id):
        """Add default Indian emergency helplines"""
        default_services = [
            {'name': 'All-in-One Emergency Number', 'phone': '+91112', 'email': '', 'relationship': 'Emergency Service', 'priority': 'critical'},
            {'name': 'Women Helpline', 'phone': '+911091', 'email': '', 'relationship': 'Emergency Service', 'priority': 'critical'},
            {'name': 'Suicide Prevention (Vandrevala Foundation)', 'phone': '+9118005990019', 'email': '', 'relationship': 'Emergency Service', 'priority': 'critical'}
        ]
        for service in default_services:
            self.add_emergency_contact(user_id, {'type': 'emergency_services', **service})

    def remove_contact(self, user_id, contact_type, contact_index):
        """Remove a specific contact"""
        if user_id in self.contacts and contact_type in self.contacts[user_id]:
            if 0 <= contact_index < len(self.contacts[user_id][contact_type]):
                removed_contact = self.contacts[user_id][contact_type].pop(contact_index)
                self.save_contacts()
                return removed_contact
        return None
