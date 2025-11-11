
#!/usr/bin/env python3
"""
Test email notification specifically.
"""

import os
from dotenv import load_dotenv
from email_notifications import send_email_notification

# Load environment variables
load_dotenv()

def test_email():
    """Test email notification with sample data."""

    # Check if email is enabled
    if os.getenv('ENABLE_EMAIL_NOTIFICATIONS', 'false').lower() != 'true':
        print("ERROR: Email notifications not enabled")
        return False

    # Sample notification data matching user requirements
    notification_data = {
        'filename': 'contract_19.pdf',
        'high_risks': [
            {
                'risk': 'Data privacy protection clause is missing.',
                'description': 'GDPR violation - processing personal data without proper safeguards'
            }
        ],
        'missing_clauses': [
            {
                'clause': 'data privacy protection clause',
                'description': 'GDPR requirement for data protection'
            }
        ],
        'total_risks': 1,
        'total_missing': 1
    }

    print("Testing email notification...")
    print(f"Sender: {os.getenv('SENDER_EMAIL', 'NOT SET')}")
    print(f"Recipients: {os.getenv('RECIPIENT_EMAILS', 'NOT SET')}")

    try:
        send_email_notification(notification_data)
        print("SUCCESS: Email notification sent successfully!")
        return True
    except Exception as e:
        print(f"ERROR: Failed to send email notification: {e}")
        return False

if __name__ == "__main__":
    test_email()
