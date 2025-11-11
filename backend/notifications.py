"""
Centralized notification system for compliance checker.
Handles routing notifications to different platforms based on configuration.
"""

import os
from typing import List, Dict, Any
from email_notifications import send_email_notification
from slack_notifications import send_slack_notification
from google_sheets_integration import update_google_sheet

def send_notifications(results: Dict[str, Any], filename: str) -> None:
    """
    Send notifications based on analysis results.

    Args:
        results: Analysis results from document processing
        filename: Name of the analyzed file
    """
    if not results.get('is_contract', True):
        return  # Don't send notifications for non-contract documents

    # Check for high-risk issues or missing clauses
    high_risks = [risk for risk in results.get('risks', []) if risk.get('severity') == 'High']
    missing_clauses = results.get('missing_clauses', [])

    if not high_risks and not missing_clauses:
        return  # No critical issues to notify about

    # Prepare notification data
    notification_data = {
        'filename': filename,
        'high_risks': high_risks,
        'missing_clauses': missing_clauses,
        'total_risks': len(results.get('risks', [])),
        'total_missing': len(missing_clauses)
    }

    # Send notifications to configured platforms
    try:
        # Email notification
        if os.getenv('ENABLE_EMAIL_NOTIFICATIONS', 'true').lower() == 'true':
            send_email_notification(notification_data)
    except Exception as e:
        print(f"Email notification failed: {e}")

    try:
        # Slack notification
        if os.getenv('ENABLE_SLACK_NOTIFICATIONS', 'false').lower() == 'true':
            send_slack_notification(notification_data)
    except Exception as e:
        print(f"Slack notification failed: {e}")

    try:
        # Google Sheets update
        if os.getenv('ENABLE_GOOGLE_SHEETS', 'false').lower() == 'true':
            update_google_sheet(notification_data)
    except Exception as e:
        print(f"Google Sheets update failed: {e}")

def get_notification_summary(results: Dict[str, Any]) -> str:
    """
    Generate a summary of issues for notifications.

    Args:
        results: Analysis results

    Returns:
        Formatted summary string
    """
    high_risks = [risk for risk in results.get('risks', []) if risk.get('severity') == 'High']
    missing_clauses = results.get('missing_clauses', [])

    summary_parts = []

    if high_risks:
        summary_parts.append(f"High-risk issues: {len(high_risks)}")
        for risk in high_risks[:3]:  # Limit to top 3
            summary_parts.append(f"- {risk['risk']}")

    if missing_clauses:
        summary_parts.append(f"Missing clauses: {len(missing_clauses)}")
        for clause in missing_clauses[:3]:  # Limit to top 3
            summary_parts.append(f"- {clause['clause']}")

    return "\n".join(summary_parts)
