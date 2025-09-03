# 📧 Basic Email Agent

A simple Python-based email agent that helps you **create and send basic emails** with a user-friendly interface. It collects email details, generates a simple email template, and sends it via Gmail's SMTP service.

---

## 🚀 Features

- 📝 **Simple Email Creation** - Generate basic email templates based on your inputs
- 🔐 **Secure Authentication** - Uses Gmail App Passwords for secure SMTP access
- ⚙️ **Environment-Based Configuration** - Secure credential management with `.env` files
- 🎯 **Basic Customization** - Set recipient, subject, goal, and tone preferences
- 📧 **SMTP Integration** - Direct email sending via Gmail's secure SMTP servers
- 💬 **Interactive CLI** - User-friendly command-line interface with email preview
- ✅ **Safety Features** - Email preview before sending with confirmation prompts

---

## 🛠️ Prerequisites

- Python 3.7+
- Gmail account with App Password enabled
- Internet connection for email sending

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/basic_email_agent.git
cd basic_email_agent
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirement.txt
```

### 4. Environment Configuration
Create a `.env` file in the project root with your credentials:

```env
# Gmail Configuration
SENDER_EMAIL=your_email@gmail.com
SENDER_APP_PASSWORD=your_gmail_app_password
SENDER_NAME=Your Name (optional)
```

> **⚠️ Important**: Never commit your `.env` file to version control!

---

## 🔑 Gmail App Password Setup

1. Enable 2-Factor Authentication on your Gmail account
2. Go to [Google Account Settings](https://myaccount.google.com/apppasswords)
3. Generate an App Password for "Mail"
4. Use this 16-character password in your `.env` file

---

## 🚀 Usage

### Basic Usage
```bash
python main.py
```

The application will guide you through an interactive process:

1. **Recipient Email** - Enter the target email address
2. **Subject** - Provide the email subject line
3. **Recipient Name** - Optional: Add personalization
4. **Tone** - Choose: professional, friendly, or urgent (currently not implemented in template)
5. **Goal** - Describe what the email should achieve
6. **Preview** - Review the generated email
7. **Confirm** - Send or cancel the email


---

## 🏗️ Project Structure

```
basic_email_agent/
├── main.py              # Main application file
├── requirement.txt      # Python dependencies
├── .env                 # Environment variables (create this)
├── README.md           # This file
└── venv/               # Virtual environment
```

---

## 🔧 How It Works

### Email Generation
The current implementation creates a simple email template:
- **Greeting**: Personalized if recipient name is provided, otherwise generic
- **Content**: Uses the goal/purpose you specify
- **Signature**: Basic "Best regards" with your name

### SMTP Settings
- **Host**: `smtp.gmail.com` (default)
- **Port**: `465` (SSL)
- **Security**: SSL/TLS encryption

---

## 🚨 Troubleshooting

### Common Issues

**"Missing SENDER_EMAIL or SENDER_APP_PASSWORD"**
- Ensure your `.env` file is properly configured
- Verify Gmail App Password is correct

**"Authentication failed"**
- Check if 2FA is enabled on Gmail
- Verify App Password is current and valid

**"SSL connection error"**
- Ensure port 465 is not blocked by firewall
- Try using port 587 with STARTTLS if needed

---

## 🔒 Security Features

- Environment variable-based credential management
- Gmail App Password authentication (more secure than regular passwords)
- SSL/TLS encryption for all email communications
- No hardcoded credentials in source code

---

## 🚧 Current Limitations

- **Basic Template**: Currently generates simple email templates
- **Limited AI**: No advanced AI-powered content generation
- **Fixed Format**: Email structure is predefined
- **Tone Selection**: Tone preference is collected but not yet implemented in template generation

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---



**Happy emailing! 📧✨**
