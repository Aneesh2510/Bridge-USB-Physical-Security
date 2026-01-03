import smtplib
import random
import string
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from src.utils.config import Config
from src.utils.logger import logger

class OTPManager:
    @staticmethod
    def generate_otp(length=6):
        return ''.join(random.choices(string.digits, k=length))

    @staticmethod
    def send_otp(recipient_email, otp):
        sender_email = Config.load_config().get("smtp_email")
        sender_password = Config.load_config().get("smtp_password")

        if not sender_email or not sender_password or "your_email" in sender_email:
            logger.warning("SMTP not configured. OTP will be logged to console.")
            print(f"DEBUG OTP for {recipient_email}: {otp}")
            return True # Simulate success for testing

        try:
            msg = MIMEMultipart()
            msg['From'] = sender_email
            msg['To'] = recipient_email
            msg['Subject'] = "Bridge Security - Admin Access OTP"

            body = f"""
            <h3>Bridge Security Login Verification</h3>
            <p>Your One-Time Password (OTP) is:</p>
            <h2 style="color: #E53935;">{otp}</h2>
            <p>This code expires in 5 minutes.</p>
            """
            msg.attach(MIMEText(body, 'html'))

            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, recipient_email, msg.as_string())
            server.quit()
            
            logger.info(f"OTP sent successfully to {recipient_email}")
            return True
        except Exception as e:
            logger.error(f"Failed to send OTP: {e}")
            return False
