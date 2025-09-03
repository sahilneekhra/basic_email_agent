import requests
import os
from dotenv import load_dotenv

load_dotenv()

# API_URL = "https://api-inference.huggingface.co/models/google/flan-t5-base"
API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
# API_URL = "https://api-inference.huggingface.co/models/tiiuae/falcon-7b-instruct"
# API_URL = "https://api-inference.huggingface.co/models/apple/FastVLM-7B"
# API_URL = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.2"


headers = {"Authorization": f"Bearer {os.getenv('HF_TOKEN')}"}

# payload = {"inputs": "Draft a short email to manager asking for leave tomorrow."}
# payload = {"inputs": "Write a professional email to my manager asking for sick leave tomorrow."}
payload = {"inputs": """Write a short, professional, and polite email to my manager.
    Subject: Sick Leave Request
    Content: I am not feeling well and would like to request a sick leave for tomorrow.
    Output only the email text with a subject line and body."""}

response = requests.post(API_URL, headers=headers, json=payload)

print("Status code:", response.status_code)
print("Raw response:", response.text)  # see what API returned

# # Try to parse JSON only if valid
# try:
#     print("As JSON:", response.json())
# except Exception as e:
#     print("Could not parse JSON:", e)

# print("Response:", response.json()[0]['summary_text'])  # bart-large-cnn
