import os, smtplib
from email.mime.text import MIMEText

def send_test_email(to_email: str, message: str, sender: str=None, smtp_host: str=None, smtp_port: int=465, password: str=None):
    sender = sender or os.getenv('SMTP_FROM')
    smtp_host = smtp_host or os.getenv('SMTP_HOST', 'smtp.gmail.com')
    smtp_port = int(os.getenv('SMTP_PORT', smtp_port))
    password = password or os.getenv('SMTP_PASS')

    if not (sender and to_email and password):
        # Fallback: console print so MVP works without SMTP secrets
        print(f"[ALERT TEST] To: {to_email}\n{message}")
        return 'console'

    msg = MIMEText(message, 'html')
    msg['Subject'] = 'Bliss Tide — COT Alert Test'
    msg['From'] = sender
    msg['To'] = to_email

    with smtplib.SMTP_SSL(smtp_host, smtp_port) as server:
        server.login(sender, password)
        server.send_message(msg)
    return 'smtp'
