# notifier/emailer.py

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))

def send_email(new_tenders_df, recipient_emails):
    if new_tenders_df.empty:
        print("✅ No new tenders found — email not sent.")
        return

    subject = f"{len(new_tenders_df)} New BHEL Tender(s) Found"
    body = "The following new tenders have been scraped:\n\n"

    for _, row in new_tenders_df.iterrows():
        body += f"- {row['title']} ({row['tender_no']})\n  Link: {row['link']}\n\n"

    msg = MIMEMultipart()
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = ", ".join(recipient_emails)
    msg['Subject'] = subject

    msg.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)
            print(f"📧 Email sent to {', '.join(recipient_emails)}")
    except Exception as e:
        print(f"❌ Failed to send email: {e}")
