#!/usr/bin/env python3
"""
Gmail Setup Script for AyuRelief Contact Form
This script helps you set up Gmail App Password for email functionality.
"""

import os
import sys

def main():
    print("🔧 Gmail Setup for AyuRelief Contact Form")
    print("=" * 50)
    print()
    
    print("📧 Your Gmail: abhinavm7666@gmail.com")
    print()
    
    print("📋 STEP-BY-STEP INSTRUCTIONS:")
    print()
    
    print("1️⃣ Enable 2-Step Verification:")
    print("   • Go to: https://myaccount.google.com/security")
    print("   • Click '2-Step Verification'")
    print("   • Follow the setup if not already enabled")
    print()
    
    print("2️⃣ Generate App Password:")
    print("   • In Security settings, click 'App passwords'")
    print("   • You may need to sign in again")
    print("   • Select 'Mail' from the dropdown")
    print("   • Click 'Generate'")
    print("   • Copy the 16-character password (like: abcd efgh ijkl mnop)")
    print()
    
    print("3️⃣ Enter your App Password below:")
    print("   • Paste the 16-character password")
    print("   • Spaces are okay, they'll be removed automatically")
    print()
    
    # Get app password from user
    while True:
        app_password = input("Enter your Gmail App Password: ").strip()
        
        if not app_password:
            print("❌ Please enter a password")
            continue
            
        if app_password.lower() in ['quit', 'exit', 'cancel']:
            print("Setup cancelled.")
            return
            
        # Remove spaces and validate length
        clean_password = app_password.replace(' ', '')
        
        if len(clean_password) != 16:
            print(f"❌ App password should be 16 characters. You entered {len(clean_password)} characters.")
            print("   Make sure you copied the complete password.")
            continue
            
        # Update .env file
        try:
            env_path = '.env'
            
            # Read current .env content
            if os.path.exists(env_path):
                with open(env_path, 'r') as f:
                    content = f.read()
            else:
                content = ""
            
            # Replace the password line
            lines = content.split('\n')
            updated = False
            
            for i, line in enumerate(lines):
                if line.startswith('EMAIL_HOST_PASSWORD='):
                    lines[i] = f'EMAIL_HOST_PASSWORD={clean_password}'
                    updated = True
                    break
            
            if not updated:
                lines.append(f'EMAIL_HOST_PASSWORD={clean_password}')
            
            # Write back to .env
            with open(env_path, 'w') as f:
                f.write('\n'.join(lines))
            
            print("✅ App password saved to .env file!")
            print()
            
            # Test the email configuration
            print("🧪 Testing email configuration...")
            
            # Import Django and test
            os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ayurvedic.settings')
            import django
            django.setup()
            
            from django.core.mail import send_mail
            from django.conf import settings
            
            try:
                send_mail(
                    subject='AyuRelief Email Test - Setup Complete!',
                    message='''
Congratulations! Your Gmail App Password is working correctly.

Your AyuRelief contact form is now configured to send emails directly to your Gmail inbox.

When users submit the contact form, you'll receive their messages at: abhinavm7666@gmail.com

Setup completed successfully! 🎉
                    ''',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.CONTACT_EMAIL],
                    fail_silently=False,
                )
                
                print("✅ SUCCESS! Test email sent to abhinavm7666@gmail.com")
                print("📧 Check your Gmail inbox for the test email")
                print()
                print("🎉 Gmail setup complete! Your contact form will now send emails.")
                
            except Exception as e:
                print(f"❌ Email test failed: {e}")
                print("Please check your app password and try again.")
                
            break
            
        except Exception as e:
            print(f"❌ Error updating .env file: {e}")
            break

if __name__ == "__main__":
    main()
