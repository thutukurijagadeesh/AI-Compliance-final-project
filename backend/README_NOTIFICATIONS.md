# Multi-platform Notification System

This document describes the notification system integrated into the AI Compliance Checker for real-time alerts about compliance issues.

## Features

- **Email Notifications**: Send alerts to specified recipients when compliance issues are detected
- **Slack Integration**: Post messages to Slack channels with compliance updates
- **Google Sheets Integration**: Store compliance data and missing clauses in spreadsheets

## Setup Instructions

### 1. Email Notifications

1. **Gmail Setup** (if using Gmail):
   - Enable 2-factor authentication on your Gmail account
   - Generate an App Password: Go to Google Account settings > Security > App passwords
   - Use the App Password as `SENDER_PASSWORD`

2. **Environment Variables**:
   ```bash
   ENABLE_EMAIL_NOTIFICATIONS=true
   SMTP_SERVER=smtp.gmail.com
   SMTP_PORT=587
   SENDER_EMAIL=your-email@gmail.com
   SENDER_PASSWORD=your-app-password
   RECIPIENT_EMAILS=dharanixyz02@gmail.com,another@example.com
   ```

### 2. Slack Integration

1. **Create Slack App**:
   - Go to [Slack API](https://api.slack.com/apps)
   - Create a new app and add bot permissions
   - Required scopes: `chat:write`, `chat:write.public`

2. **Install App to Workspace**:
   - Install the app to your workspace
   - Copy the Bot User OAuth Token

3. **Environment Variables**:
   ```bash
   ENABLE_SLACK_NOTIFICATIONS=true
   SLACK_BOT_TOKEN=xoxb-your-bot-token
   SLACK_CHANNEL=#compliance-alerts
   ```

### 3. Google Sheets Integration

1. **Create Service Account**:
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project or select existing
   - Enable Google Sheets API
   - Create a Service Account and download JSON credentials

2. **Share Spreadsheet**:
   - Create a Google Sheet
   - Share it with the service account email (from credentials JSON)
   - Copy the spreadsheet ID from the URL

3. **Environment Variables**:
   ```bash
   ENABLE_GOOGLE_SHEETS=true
   GOOGLE_SHEETS_CREDENTIALS_PATH=path/to/credentials.json
   GOOGLE_SHEETS_SPREADSHEET_ID=your-spreadsheet-id
   ```

## Notification Triggers

Notifications are automatically sent when:
- High-risk compliance issues are detected (severity: High)
- Missing clauses are identified
- Only for documents classified as contracts

## Email Format

```
Subject: Compliance Alert: Issues Found in Contract [filename]

Hello team,

This is to inform regarding a real-time update in the contract '[filename]':

High-risk compliance issues identified: 1
- Data privacy protection clause is missing.: GDPR violation - processing personal data without proper safeguards

Missing clauses: 2
- data processing agreement: GDPR requirement - outlines lawful processing of personal data
- consent clause: GDPR/HIPAA requirement - explicit consent for data processing/use

Regards,
Finance team (Masthan)
Compliance Checker System
```

## Slack Message Format

Slack messages include:
- Header with contract filename
- Summary statistics (total risks, missing clauses)
- Top 3 high-risk issues
- Top 3 missing clauses
- Action button linking to compliance dashboard

## Google Sheets Format

The spreadsheet includes columns:
- Timestamp
- Filename
- Total Risks
- Total Missing Clauses
- High-Risk Issues (semicolon-separated)
- Missing Clauses (semicolon-separated)
- Status (default: "Pending Review")

## Testing

Run the test script to verify notification setup:

```bash
cd backend
python test_notifications.py
```

## Security Notes

- Store credentials securely (use environment variables, not code)
- Use App Passwords for Gmail instead of main password
- Regularly rotate API tokens and credentials
- Limit service account permissions to specific spreadsheets

## Troubleshooting

- **Email fails**: Check SMTP settings and credentials
- **Slack fails**: Verify bot token and channel permissions
- **Google Sheets fails**: Ensure credentials file exists and spreadsheet is shared with service account
- **No notifications**: Check environment variables and ENABLE_* flags
