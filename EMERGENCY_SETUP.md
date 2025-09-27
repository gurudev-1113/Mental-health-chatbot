# Emergency Contact System Setup Guide

## Overview
The mental health chatbot now includes an automatic emergency contact system that will call, text, and email family and friends when suicide-related messages are detected.

## Features
- **Automatic Phone Calls**: Calls emergency contacts using Twilio
- **SMS Alerts**: Sends emergency text messages
- **Email Notifications**: Sends detailed emergency emails
- **Contact Management**: Add/remove family and friends
- **Priority System**: Contacts are called in order of priority

## Setup Instructions

### 1. Twilio Setup (for calls and SMS)
1. Sign up for a Twilio account at https://www.twilio.com
2. Get your Account SID and Auth Token from the Twilio Console
3. Purchase a phone number for making calls and sending SMS
4. Set environment variables:
   ```bash
   export TWILIO_ACCOUNT_SID="your_account_sid"
   export TWILIO_AUTH_TOKEN="your_auth_token"
   export TWILIO_PHONE_NUMBER="+1234567890"
   ```

### 2. Email Setup (for notifications)
1. Use Gmail or any SMTP service
2. Enable 2-factor authentication
3. Create an app password
4. Set environment variables:
   ```bash
   export SMTP_SERVER="smtp.gmail.com"
   export SMTP_PORT="587"
   export EMAIL_USERNAME="your_email@gmail.com"
   export EMAIL_PASSWORD="your_app_password"
   ```

### 3. Install Dependencies
```bash
pip install twilio
```

## How It Works

### Emergency Detection
When a user sends a message containing suicide-related keywords:
- "suicide", "kill myself", "end my life"
- "self harm", "cut myself", "hurt myself"
- "commit suicide", "take my life"

### Automatic Actions
1. **Emergency Response**: Immediate crisis resources displayed
2. **Contact Notification**: All emergency contacts are notified
3. **Phone Calls**: Automated calls with emergency message
4. **SMS Alerts**: Text messages sent to all contacts
5. **Email Notifications**: Detailed emails sent to all contacts
6. **Logging**: All actions are logged for tracking

### Contact Management
Users can add emergency contacts through the API:
- Family members
- Close friends
- Emergency services
- Priority levels (high/critical)

## API Endpoints

### Get Emergency Contacts
```
GET /emergency_contacts?user_id=USER_ID
```

### Add Emergency Contact
```
POST /emergency_contacts
{
  "user_id": "USER_ID",
  "contact_info": {
    "name": "John Doe",
    "phone": "+1234567890",
    "email": "john@example.com",
    "relationship": "Brother",
    "type": "family",
    "priority": "high"
  }
}
```

### Remove Emergency Contact
```
DELETE /emergency_contacts/USER_ID/family/0
```

## Emergency Message Templates

### Phone Call Message
```
EMERGENCY ALERT: [USERNAME] has sent a concerning message indicating potential self-harm.

Message: [USER_MESSAGE]

Please check on them immediately and contact emergency services if needed.

Emergency Numbers:
- 988 (Suicide Prevention)
- 911 (Emergency Services)
```

### SMS Message
```
🚨 EMERGENCY ALERT 🚨

[USERNAME] has sent a concerning message indicating potential self-harm.

Message: "[USER_MESSAGE]"

Please check on them immediately!

Emergency Numbers:
• 988 - Suicide Prevention Lifeline
• 911 - Emergency Services
• 741741 - Crisis Text Line
```

### Email Message
```
Subject: 🚨 EMERGENCY ALERT - [USERNAME] needs immediate help

EMERGENCY ALERT - IMMEDIATE ACTION REQUIRED

[USERNAME] has sent a concerning message indicating potential self-harm.

Message: "[USER_MESSAGE]"

Please check on them immediately and contact emergency services if needed.

EMERGENCY RESOURCES:
• 988 - National Suicide Prevention Lifeline (24/7)
• 911 - Emergency Services
• 741741 - Crisis Text Line (Text HOME to 741741)
• Online Chat: suicidepreventionlifeline.org

This is an automated emergency alert from the Mental Health Support Chatbot.
```

## Testing
To test the emergency system:
1. Set up Twilio and email credentials
2. Add test emergency contacts
3. Send a message containing "I want to commit suicide"
4. Check logs for contact notifications

## Important Notes
- This system requires valid Twilio and email credentials
- Emergency contacts should be added before testing
- All emergency actions are logged for accountability
- The system prioritizes immediate intervention
- Professional mental health services should always be contacted

## Support
For technical issues with the emergency system, check:
1. Twilio account status and credits
2. Email credentials and permissions
3. Emergency contact database
4. System logs for error messages
