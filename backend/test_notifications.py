#!/usr/bin/env python3
"""
Test script for notification system.
"""

import os
from notifications import send_notifications
from google_sheets_integration import update_google_sheet, get_google_sheets_client

def load_env_file():
    """Load environment variables from .env file."""
    try:
        from dotenv import load_dotenv
        load_dotenv()
        print("Environment variables loaded from .env file")
    except ImportError:
        # Fallback to manual loading
        env_path = os.path.join(os.path.dirname(__file__), '.env')
        if os.path.exists(env_path):
            with open(env_path, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#'):
                        key, value = line.split('=', 1)
                        os.environ[key.strip()] = value.strip()
            print("Environment variables loaded manually from .env file")

def test_google_sheets():
    """Test Google Sheets integration specifically."""
    print("Testing Google Sheets integration...")

    # Check if Google Sheets is enabled
    if os.getenv('ENABLE_GOOGLE_SHEETS', 'false').lower() != 'true':
        print("ERROR: Google Sheets not enabled in environment variables")
        return False

    # Check credentials file
    creds_path = os.getenv('GOOGLE_SHEETS_CREDENTIALS_PATH', 'credentials.json')
    if not os.path.exists(creds_path):
        print(f"ERROR: Credentials file not found: {creds_path}")
        return False

    # Check spreadsheet ID
    spreadsheet_id = os.getenv('GOOGLE_SHEETS_SPREADSHEET_ID', '')
    if not spreadsheet_id:
        print("ERROR: Spreadsheet ID not configured")
        return False

    # Test client initialization
    try:
        client = get_google_sheets_client()
        if client is None:
            print("ERROR: Failed to initialize Google Sheets client")
            return False
        print("SUCCESS: Google Sheets client initialized successfully")
    except Exception as e:
        print(f"ERROR: Google Sheets client initialization failed: {e}")
        return False

    # Test adding a row
    test_data = {
        'filename': 'test_contract.pdf',
        'total_risks': 2,
        'total_missing': 1,
        'high_risks': [{'risk': 'Test high risk issue'}],
        'missing_clauses': [{'clause': 'test missing clause'}]
    }

    try:
        update_google_sheet(test_data)
        print("SUCCESS: Test row added to Google Sheet successfully")
        return True
    except Exception as e:
        print(f"ERROR: Failed to add test row to Google Sheet: {e}")
        return False

def test_notifications():
    """Test the notification system with sample data."""

    # Load environment variables from .env file
    load_env_file()

    # Sample analysis results with compliance issues
    test_results = {
        'is_contract': True,
        'risks': [
            {
                'risk': 'Data privacy protection clause is missing.',
                'severity': 'High',
                'description': 'GDPR violation - processing personal data without proper safeguards'
            },
            {
                'risk': 'International data transfer',
                'severity': 'Medium',
                'description': 'GDPR risk - data transfers may require adequacy or safeguards'
            }
        ],
        'missing_clauses': [
            {
                'clause': 'data processing agreement',
                'description': 'GDPR requirement - outlines lawful processing of personal data'
            },
            {
                'clause': 'consent clause',
                'description': 'GDPR/HIPAA requirement - explicit consent for data processing/use'
            }
        ]
    }

    print("Testing notification system...")

    # Test Google Sheets first
    gs_success = test_google_sheets()

    # Test full notification system
    try:
        send_notifications(test_results, 'contract_19.pdf')
        print("SUCCESS: Notification system test completed successfully")
        if gs_success:
            print("SUCCESS: Google Sheets integration is working!")
        else:
            print("WARNING: Notification system works but Google Sheets needs configuration")
    except Exception as e:
        print(f"ERROR: Notification test failed: {e}")

if __name__ == "__main__":
    test_notifications()
