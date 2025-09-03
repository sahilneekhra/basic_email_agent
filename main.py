import os, ssl, sys
from email.message import EmailMessage
import smtplib
from dotenv import load_dotenv
# from openai import OpenAI
import requests

load_dotenv()
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
# API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
API_URL = "https://api-inference.huggingface.co/models/apple/FastVLM-7B"
SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_APP_PASSWORD = os.getenv("SENDER_APP_PASSWORD")

def draft_email(subject: str, goal: str, recipient_name: str = "", tone: str = "professional") -> str:
    """
    Use the model to draft a concise, well-structured email body.
    """
    prompt = f"""
You are an expert email writer. Write a {tone} email.
Constraints:
- Subject: {subject}
- Recipient name (if given): {recipient_name or "N/A"}
- Goal/purpose: {goal}
- Keep it clear, concise, and actionable.
- End with a polite sign-off (no fancy quotes).
Return only the email body (no subject line).
"""
    # prompt = f"""Write a short, professional, and polite email to my manager.
    # Subject: Sick Leave Request
    # Content: I am not feeling well and would like to request a sick leave for tomorrow.
    # Output only the email text with a subject line and body.
    # """
    payload = {"inputs": prompt.strip()}
    headers = {"Authorization": f"Bearer {os.getenv('HF_TOKEN')}"}
    response = requests.post(API_URL, headers=headers, json=payload)

    print("Status code:", response.status_code)
    print("Raw response:", response.text)  # see what API returned
    print("Response:", response.json()[0]['summary_text'])
    return response.json()[0]['summary_text'].strip()

def send_email_smtp(to_email: str, subject: str, body: str,
                    smtp_host: str = "smtp.gmail.com", smtp_port: int = 465):
    """
    Send a plain-text email via SMTP (SSL).
    """
    if not SENDER_EMAIL or not SENDER_APP_PASSWORD:
        raise RuntimeError("Missing SENDER_EMAIL or SENDER_APP_PASSWORD in environment.")

    msg = EmailMessage()
    msg["From"] = SENDER_EMAIL
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.set_content(body)

    ctx = ssl.create_default_context()
    with smtplib.SMTP_SSL(smtp_host, smtp_port, context=ctx) as server:
        server.login(SENDER_EMAIL, SENDER_APP_PASSWORD)
        server.send_message(msg)

def main():
    print("== Email Agent ==")
    to_email = input("Recipient email: ").strip()
    subject = input("Subject: ").strip()
    recipient_name = input("Recipient name (optional): ").strip()
    tone = input("Tone [professional/friendly/urgent] (default professional): ").strip() or "professional"
    goal = input("What should this email achieve? (one line): ").strip()

    print("\nDrafting email...")
    body = draft_email(subject=subject, goal=goal, recipient_name=recipient_name, tone=tone)
    print("\n--- Email Preview (not sent yet) ---")
    print(f"From: {SENDER_EMAIL}\nTo: {to_email}\nSubject: {subject}\n")
    print(body)
    print("------------------------------------")

    confirm = input("Send this email? [y/N]: ").lower().strip()
    if confirm == "y":
        send_email_smtp(to_email, subject, body)
        print("✅ Sent.")
    else:
        print("❎ Cancelled. You can copy the draft above.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nCancelled by user.")
        sys.exit(1)
