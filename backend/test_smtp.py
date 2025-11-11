import os
from dotenv import load_dotenv
load_dotenv()

sender_password = os.getenv('SENDER_PASSWORD', '')
print('Password:', repr(sender_password))

if not sender_password:
    print('Skipping email - no password')
else:
    print('Password exists, testing SMTP...')
    import smtplib
    sender_email = os.getenv('SENDER_EMAIL')
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.quit()
        print('SMTP login successful!')
    except Exception as e:
        print(f'SMTP failed: {e}')
