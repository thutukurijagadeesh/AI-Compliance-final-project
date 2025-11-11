"""
Google Sheets integration for storing compliance data.
"""

import os
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
from typing import Dict, Any

def get_google_sheets_client():
    """
    Initialize and return Google Sheets client.

    Returns:
        gspread client instance
    """
    scope = [
        'https://spreadsheets.google.com/feeds',
        'https://www.googleapis.com/auth/drive'
    ]

    # Path to service account credentials
    creds_path = os.getenv('GOOGLE_SHEETS_CREDENTIALS_PATH', 'credentials.json')

    if not os.path.exists(creds_path):
        print(f"Google Sheets credentials not found at {creds_path}. Skipping Google Sheets update.")
        return None

    try:
        creds = ServiceAccountCredentials.from_json_keyfile_name(creds_path, scope)
        client = gspread.authorize(creds)
        return client
    except Exception as e:
        print(f"Failed to initialize Google Sheets client: {e}")
        return None

def update_google_sheet(notification_data: Dict[str, Any]) -> None:
    """
    Update Google Sheet with compliance data.

    Args:
        notification_data: Dictionary containing notification details
    """
    client = get_google_sheets_client()
    if not client:
        return

    spreadsheet_id = os.getenv('GOOGLE_SHEETS_SPREADSHEET_ID', '')
    if not spreadsheet_id:
        print("Google Sheets spreadsheet ID not configured. Skipping update.")
        return

    try:
        # Open the spreadsheet
        sheet = client.open_by_key(spreadsheet_id).sheet1

        # Prepare row data
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        filename = notification_data['filename']
        total_risks = notification_data['total_risks']
        total_missing = notification_data['total_missing']

        # Get top issues
        high_risks_text = "; ".join([risk['risk'] for risk in notification_data.get('high_risks', [])[:3]])
        missing_clauses_text = "; ".join([clause['clause'] for clause in notification_data.get('missing_clauses', [])[:3]])

        # Create row
        row = [
            timestamp,
            filename,
            total_risks,
            total_missing,
            high_risks_text,
            missing_clauses_text,
            "Pending Review"  # Status column
        ]

        # Append to sheet
        sheet.append_row(row)

        print(f"Google Sheet updated successfully with data for {filename}")

    except Exception as e:
        print(f"Failed to update Google Sheet: {e}")
        raise

def get_compliance_summary(sheet_id: str = None) -> Dict[str, Any]:
    """
    Get summary statistics from Google Sheet.

    Args:
        sheet_id: Optional spreadsheet ID override

    Returns:
        Dictionary with summary statistics
    """
    client = get_google_sheets_client()
    if not client:
        return {}

    spreadsheet_id = sheet_id or os.getenv('GOOGLE_SHEETS_SPREADSHEET_ID', '')
    if not spreadsheet_id:
        return {}

    try:
        sheet = client.open_by_key(spreadsheet_id).sheet1
        records = sheet.get_all_records()

        total_contracts = len(records)
        total_high_risks = sum(1 for record in records if record.get('High-Risk Issues'))
        total_missing_clauses = sum(1 for record in records if record.get('Missing Clauses'))

        return {
            'total_contracts': total_contracts,
            'total_high_risks': total_high_risks,
            'total_missing_clauses': total_missing_clauses,
            'records': records[-10:]  # Last 10 records
        }

    except Exception as e:
        print(f"Failed to get compliance summary: {e}")
        return {}
