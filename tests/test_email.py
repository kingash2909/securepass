#!/usr/bin/env python3
"""
Test script to demonstrate email functionality for password reset.
This is for demonstration purposes only.
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
# Remove dotenv import since it's not installed
# import os
# from dotenv import load_dotenv

# Load environment variables (in production)
# load_dotenv()

def send_test_email():
    """
    Send a test email for password reset.
    Note: This is a demonstration. In production, you would use actual credentials.
    """
    
    # Email configuration (demo values)
    smtp_server = "smtp.gmail.com"
    smtp_port = 587
    sender_email = "noreply@securepass.com"
    # In production, use: sender_password = os.getenv('EMAIL_PASSWORD')
    sender_password = "your-app-password"  # Placeholder - never hardcode in production!
    
    # Recipient (in production, get from user database)
    recipient_email = "user@example.com"
    username = "testuser"
    
    # Reset link (in production, generate actual token)
    reset_link = "https://securepass.example.com/reset/abc123xyz"
    
    # Create message
    message = MIMEMultipart("alternative")
    message["Subject"] = "SecurePass Password Reset"
    message["From"] = sender_email
    message["To"] = recipient_email
    
    # Create the plain-text version
    text = f"""\
    Hi {username},
    
    You have requested to reset your password for your SecurePass account.
    
    Please click the link below to reset your password:
    {reset_link}
    
    This link will expire in 1 hour.
    
    If you did not request this password reset, please ignore this email 
    and consider enabling two-factor authentication for additional security.
    
    Best regards,
    SecurePass Security Team"""
    
    # Create HTML version
    html = f"""\
    <!DOCTYPE html>
    <html>
    <head>
        <title>SecurePass Password Reset</title>
    </head>
    <body>
        <div style="max-width: 600px; margin: 0 auto; font-family: Arial, sans-serif;">
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 20px; text-align: center;">
                <h1 style="color: white; margin: 0;">SecurePass</h1>
            </div>
            <div style="padding: 30px; background: #f9f9f9;">
                <h2>Hello {username},</h2>
                <p>You have requested to reset your password for your SecurePass account.</p>
                <p style="text-align: center; margin: 30px 0;">
                    <a href="{reset_link}" 
                       style="background: #667eea; color: white; padding: 12px 24px; 
                              text-decoration: none; border-radius: 5px; display: inline-block;">
                        Reset Password
                    </a>
                </p>
                <p><small>This link will expire in 1 hour.</small></p>
                <p>If you did not request this password reset, please ignore this email.</p>
            </div>
            <div style="padding: 20px; text-align: center; background: #f1f1f1; font-size: 12px;">
                <p>© 2023 SecurePass Password Manager. All rights reserved.</p>
            </div>
        </div>
    </body>
    </html>
    """
    
    # Turn these into plain/html MIMEText objects
    part1 = MIMEText(text, "plain")
    part2 = MIMEText(html, "html")
    
    # Add HTML/plain-text parts to MIMEMultipart message
    message.attach(part1)
    message.attach(part2)
    
    # Print what would be sent (for demonstration)
    print("=== EMAIL CONTENT ===")
    print(f"To: {recipient_email}")
    print(f"From: {sender_email}")
    print(f"Subject: {message['Subject']}")
    print("\nPlain text version:")
    print(text)
    print("\nHTML version:")
    print(html)
    print("=====================")
    
    # In production, you would uncomment the following:
    """
    # Create secure connection and send email
    try:
        context = ssl.create_default_context()
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls(context=context)
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, recipient_email, message.as_string())
        print("Email sent successfully!")
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False
    """
    
    print("\nNote: Email sending is disabled in this demo.")
    print("In production, the email would be sent to the user's registered email address.")
    return True

if __name__ == "__main__":
    print("SecurePass Email Test Script")
    print("=" * 30)
    send_test_email()