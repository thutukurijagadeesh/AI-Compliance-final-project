"""
Slack notification system for compliance alerts.
"""

import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from typing import Dict, Any

def send_slack_notification(notification_data: Dict[str, Any]) -> None:
    """
    Send Slack notification about compliance issues.

    Args:
        notification_data: Dictionary containing notification details
    """
    slack_token = os.getenv('SLACK_BOT_TOKEN', '')
    channel = os.getenv('SLACK_CHANNEL', '#compliance-alerts')

    if not slack_token:
        print("Slack token not configured. Skipping Slack notification.")
        return

    client = WebClient(token=slack_token)

    try:
        # Create message blocks
        blocks = [
            {
                "type": "header",
                "text": {
                    "type": "plain_text",
                    "text": f"🚨 Compliance Alert: {notification_data['filename']}"
                }
            },
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"*Contract:* {notification_data['filename']}\n*Total Risks:* {notification_data['total_risks']}\n*Missing Clauses:* {notification_data['total_missing']}"
                }
            }
        ]

        # Add high-risk issues
        if notification_data.get('high_risks'):
            risk_text = "*High-Risk Issues:*\n"
            for risk in notification_data['high_risks'][:3]:  # Limit to top 3
                risk_text += f"• {risk['risk']}\n"
            blocks.append({
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": risk_text
                }
            })

        # Add missing clauses
        if notification_data.get('missing_clauses'):
            clause_text = "*Missing Clauses:*\n"
            for clause in notification_data['missing_clauses'][:3]:  # Limit to top 3
                clause_text += f"• {clause['clause']}\n"
            blocks.append({
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": clause_text
                }
            })

        # Add action button
        blocks.append({
            "type": "actions",
            "elements": [
                {
                    "type": "button",
                    "text": {
                        "type": "plain_text",
                        "text": "View Full Report"
                    },
                    "url": os.getenv('COMPLIANCE_DASHBOARD_URL', 'http://localhost:3000'),
                    "style": "primary"
                }
            ]
        })

        # Send message
        response = client.chat_postMessage(
            channel=channel,
            blocks=blocks,
            text=f"Compliance alert for {notification_data['filename']}"  # Fallback text
        )

        print(f"Slack notification sent successfully to {channel}")

    except SlackApiError as e:
        print(f"Failed to send Slack notification: {e.response['error']}")
        raise
    except Exception as e:
        print(f"Unexpected error sending Slack notification: {e}")
        raise
