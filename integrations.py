# integrations.py
import smtplib
from email.message import EmailMessage

# ===== Email Service =====
class EmailService:
    def __init__(self):
        self.sender_email = "rajaharshita1103@gmail.com"  # Replace with your Gmail
        self.app_password = "ukwv hydp ydtx kovd"         # Replace with your App Password

    def send(self, lead):
        try:
            msg = EmailMessage()
            msg.set_content(f"Hello {lead['name']}, thank you for connecting with us!")
            msg['Subject'] = "Thank You for Connecting"
            msg['From'] = self.sender_email
            msg['To'] = lead.get("email")

            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
                server.login(self.sender_email, self.app_password)
                server.send_message(msg)

            print(f"📧 Email sent to {lead.get('email')}")
        except Exception as e:
            print("❌ SMTP Error:", e)