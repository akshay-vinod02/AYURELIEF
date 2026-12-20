# Email Setup Guide for AyuRelief Contact Form

## Overview
Your AyuRelief website is now configured to send contact form messages directly to your Gmail account (abhinavm7666@gmail.com). When users submit the contact form, you'll receive an email with their message.

## Gmail App Password Setup

To enable email sending, you need to create a Gmail App Password:

### Step 1: Enable 2-Step Verification
1. Go to your Google Account: https://myaccount.google.com/
2. Click on "Security" in the left sidebar
3. Under "Signing in to Google", click "2-Step Verification"
4. Follow the prompts to enable 2-Step Verification if not already enabled

### Step 2: Generate App Password
1. Still in Security settings, click "App passwords"
2. You might need to sign in again
3. Select "Mail" from the dropdown
4. Click "Generate"
5. Copy the 16-character password (it will look like: abcd efgh ijkl mnop)

### Step 3: Update .env File
1. Open the `.env` file in your project root
2. Replace `your_gmail_app_password_here` with your actual app password
3. Example: `EMAIL_HOST_PASSWORD=abcd efgh ijkl mnop`
4. Save the file

## Testing Email Configuration

Run this command to test if email is working:

```bash
python manage.py test_email
```

If successful, you should see:
- ✅ Test email sent successfully!
- You'll receive a test email in your Gmail inbox

If it fails:
- ❌ Check your app password in the .env file
- Make sure 2-Step Verification is enabled
- Verify the app password is correct (no spaces)

## How It Works

1. **User submits contact form** → Form data is captured
2. **Django processes the form** → Email is composed with user's message
3. **Email is sent via Gmail SMTP** → Using your app password
4. **You receive the email** → In your abhinavm7666@gmail.com inbox

## Email Content Format

When someone contacts you, you'll receive an email like this:

```
Subject: New Contact Form Message from [User Name]

New message received from AyuRelief contact form:

Name: John Doe
Email: john@example.com
Message:
Hello, I have a question about Ayurvedic remedies for headaches...

---
This message was sent from the AyuRelief website contact form.
```

## Security Notes

- The .env file contains sensitive information (app password)
- Never commit the .env file to version control
- The .env file is already in .gitignore
- App passwords are safer than using your main Gmail password

## Troubleshooting

**"Authentication failed" error:**
- Double-check your app password in .env file
- Make sure 2-Step Verification is enabled
- Try generating a new app password

**"Connection refused" error:**
- Check your internet connection
- Gmail SMTP might be temporarily unavailable

**No email received:**
- Check your spam/junk folder
- Verify the recipient email in settings.py
- Run the test_email command to debug

## Production Considerations

For production deployment:
- Use environment variables on your hosting platform
- Consider using a dedicated email service (SendGrid, Mailgun)
- Set up proper logging for email failures
- Add rate limiting to prevent spam

## Support

If you need help with email setup, check:
1. Gmail App Password documentation
2. Django email documentation
3. Run the test_email command for diagnostics
