#!/usr/bin/env python3
"""
Test Contact Form Email Functionality
This script simulates a contact form submission to test email sending.
"""

import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ayurvedic.settings')
django.setup()

from django.core.mail import send_mail
from django.conf import settings
from app.views import save_contact_message_to_file

def test_contact_form_email():
    """Test the contact form email functionality"""
    print("🧪 Testing Contact Form Email Functionality")
    print("=" * 50)
    
    # Test data
    test_name = "Test User"
    test_email = "testuser@example.com"
    test_message = "This is a test message from the contact form to verify email functionality is working correctly."
    
    print(f"📝 Test Data:")
    print(f"   Name: {test_name}")
    print(f"   Email: {test_email}")
    print(f"   Message: {test_message}")
    print()
    
    # Test 1: Save to file (backup)
    print("📁 Test 1: Saving message to file...")
    try:
        file_saved = save_contact_message_to_file(test_name, test_email, test_message)
        if file_saved:
            print("✅ Message saved to file successfully!")
        else:
            print("❌ Failed to save message to file")
    except Exception as e:
        print(f"❌ Error saving to file: {e}")
    print()
    
    # Test 2: Email configuration check
    print("⚙️ Test 2: Checking email configuration...")
    print(f"   EMAIL_HOST_PASSWORD set: {'Yes' if settings.EMAIL_HOST_PASSWORD else 'No'}")
    print(f"   EMAIL_BACKEND: {settings.EMAIL_BACKEND}")
    print(f"   EMAIL_HOST: {getattr(settings, 'EMAIL_HOST', 'Not set')}")
    print(f"   EMAIL_PORT: {getattr(settings, 'EMAIL_PORT', 'Not set')}")
    print(f"   EMAIL_HOST_USER: {getattr(settings, 'EMAIL_HOST_USER', 'Not set')}")
    print(f"   DEFAULT_FROM_EMAIL: {settings.DEFAULT_FROM_EMAIL}")
    print(f"   CONTACT_EMAIL: {settings.CONTACT_EMAIL}")
    print()
    
    # Test 3: Send email (same as contact form)
    print("📧 Test 3: Sending email (simulating contact form)...")
    try:
        # Check if email is properly configured (same logic as contact view)
        if hasattr(settings, 'EMAIL_HOST_PASSWORD') and settings.EMAIL_HOST_PASSWORD:
            # Prepare email content (same as contact view)
            subject = f'New Contact Form Message from {test_name}'
            email_message = f"""
New message received from AyuRelief contact form:

Name: {test_name}
Email: {test_email}
Message:
{test_message}

---
This message was sent from the AyuRelief website contact form.
            """
            
            print(f"   Subject: {subject}")
            print(f"   From: {settings.DEFAULT_FROM_EMAIL}")
            print(f"   To: {settings.CONTACT_EMAIL}")
            print("   Sending...")
            
            # Send email (same as contact view)
            result = send_mail(
                subject=subject,
                message=email_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CONTACT_EMAIL],
                fail_silently=False,
            )
            
            if result:
                print("✅ Email sent successfully!")
                print("📧 Check your Gmail inbox for the test contact form message")
                print("🎉 Contact form email functionality is working!")
            else:
                print("❌ Email sending returned 0 (failed)")
                
        else:
            print("❌ EMAIL_HOST_PASSWORD not configured")
            
    except Exception as e:
        print(f"❌ Email sending failed: {e}")
        print("   This is the same error that would occur in the contact form")
    
    print()
    print("🔍 Troubleshooting Tips:")
    print("   1. Check your Gmail spam/junk folder")
    print("   2. Verify the app password is correct")
    print("   3. Make sure 2-Step Verification is enabled")
    print("   4. Try generating a new app password if needed")

if __name__ == "__main__":
    test_contact_form_email()
