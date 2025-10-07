#!/usr/bin/env python3
"""
Test script to verify email configuration
"""

import os
from dotenv import load_dotenv
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Load environment variables
load_dotenv()

def test_email_configuration():
    """Test the email configuration by sending a test email"""
    
    # Get email configuration from environment variables
    smtp_server = os.environ.get('SMTP_SERVER', 'smtp.gmail.com')
    smtp_port = int(os.environ.get('SMTP_PORT', 587))
    sender_email = os.environ.get('SENDER_EMAIL')
    sender_password = os.environ.get('SENDER_PASSWORD')
    use_tls = os.environ.get('EMAIL_USE_TLS', 'True').lower() == 'true'
    
    # Check if required variables are set
    if not sender_email or not sender_password:
        print("ERROR: SENDER_EMAIL and SENDER_PASSWORD must be set in environment variables")
        return False
    
    print(f"Testing email configuration:")
    print(f"SMTP Server: {smtp_server}")
    print(f"SMTP Port: {smtp_port}")
    print(f"Sender Email: {sender_email}")
    print(f"Use TLS: {use_tls}")
    print("-" * 50)
    
    try:
        # Create a test message
        message = MIMEMultipart("alternative")
        message["Subject"] = "SecurePass Email Configuration Test"
        message["From"] = sender_email
        message["To"] = sender_email  # Send to self for testing
        
        # Create the plain-text version
        text = """\
        This is a test email from SecurePass Password Manager.
        
        If you received this email, your email configuration is working correctly!
        
        Best regards,
        SecurePass Team"""
        
        # Create HTML version
        html = """\
        <!DOCTYPE html>
        <html>
        <head>
            <title>SecurePass Email Configuration Test</title>
        </head>
        <body>
            <div style="max-width: 600px; margin: 0 auto; font-family: Arial, sans-serif;">
                <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 20px; text-align: center;">
                    <h1 style="color: white; margin: 0;">SecurePass</h1>
                </div>
                <div style="padding: 30px; background: #f9f9f9;">
                    <h2>Email Configuration Test</h2>
                    <p>This is a test email from SecurePass Password Manager.</p>
                    <p><strong>If you received this email, your email configuration is working correctly!</strong></p>
                    <div style="background: #e8f4fd; padding: 15px; border-radius: 5px; margin: 20px 0;">
                        <p><strong>Configuration Details:</strong></p>
                        <ul>
                            <li>SMTP Server: {smtp_server}</li>
                            <li>SMTP Port: {smtp_port}</li>
                            <li>Use TLS: {use_tls}</li>
                        </ul>
                    </div>
                </div>
                <div style="padding: 20px; text-align: center; background: #f1f1f1; font-size: 12px;">
                    <p>© 2023 SecurePass Password Manager. All rights reserved.</p>
                </div>
            </div>
        </body>
        </html>
        """.format(smtp_server=smtp_server, smtp_port=smtp_port, use_tls=use_tls)
        
        # Turn these into plain/html MIMEText objects
        part1 = MIMEText(text, "plain")
        part2 = MIMEText(html, "html")
        
        # Add HTML/plain-text parts to MIMEMultipart message
        message.attach(part1)
        message.attach(part2)
        
        # Create secure connection and send email
        print("Connecting to SMTP server...")
        server = smtplib.SMTP(smtp_server, smtp_port)
        
        if use_tls:
            print("Starting TLS encryption...")
            server.starttls()
        
        print("Logging in...")
        server.login(sender_email, sender_password)
        
        print("Sending test email...")
        server.sendmail(sender_email, sender_email, message.as_string())
        server.quit()
        
        print("SUCCESS: Test email sent successfully!")
        print("Check your inbox for the test email.")
        return True
        
    except Exception as e:
        print(f"ERROR: Failed to send test email: {e}")
        return False

if __name__ == "__main__":
    test_email_configuration()