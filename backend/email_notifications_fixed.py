"""
Email notification system for compliance alerts.
"""

import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Dict, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def send_email_notification(notification_data: Dict[str, Any]) -> None:
    """
    Send email notification about compliance issues.

    Args:
        notification_data: Dictionary containing notification details
    """
    # Email configuration
    smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
    smtp_port = int(os.getenv('SMTP_PORT', '587'))
    sender_email = os.getenv('SENDER_EMAIL', 'your-email@gmail.com')
    sender_password = os.getenv('SENDER_PASSWORD', '')
    recipient_emails = os.getenv('RECIPIENT_EMAILS', 'youtubprojuliet143@gmail.com').split(',')

    if not sender_password:
        print("Email credentials not configured. Skipping email notification.")
        return

    # Create message
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = ', '.join(recipient_emails)
    msg['Subject'] = f"Compliance Alert: Issues Found in Contract {notification_data['filename']}"

    # Email body
    body = f"""
Hello team,

This is to inform regarding a real-time update in the contract '{notification_data['filename']}':

{fmt_notification_details(notification_data)}

Regards,
Finance team (Masthan)
Compliance Checker System
"""

    msg.attach(MIMEText(body, 'plain'))

    try:
        # Create SMTP session
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, sender_password)

        # Send email
        text = msg.as_string()
        server.sendmail(sender_email, recipient_emails, text)
        server.quit()

        print(f"Email notification sent successfully to {len(recipient_emails)} recipient(s)")

    except Exception as e:
        print(f"Failed to send email notification: {e}")
        raise

def fmt_notification_details(notification_data: Dict[str, Any]) -> str:
    """
    Format notification details for email body.

    Args:
        notification_data: Notification data dictionary

    Returns:
        Formatted string
    """
    lines = []

    if notification_data.get('high_risks'):
        lines.append(f"High-risk compliance issues identified: {len(notification_data['high_risks'])}")
        for risk in notification_data['high_risks'][:5]:  # Limit to top 5
            lines.append(f"- {risk['risk']}: {risk['description']}")

    if notification_data.get('missing_clauses'):
        lines.append(f"Missing clauses: {len(notification_data['missing_clauses'])}")
        for clause in notification_data['missing_clauses'][:5]:  # Limit to top 5
            lines.append(f"- {clause['clause']}: {clause['description']}")

    if not lines:
        lines.append("No critical compliance issues found.")

    return "\n".join(lines)
