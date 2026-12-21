"""For another AI API that uses the OpenAI chat format. Settings come from .env."""
import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()
url = os.getenv("AI_API_URL")
key = os.getenv("AI_API_KEY")
model = os.getenv("AI_MODEL")
if not (url and key and model):
    sys.exit("Add AI_API_URL, AI_API_KEY and AI_MODEL to the .env file.")

question = "Explain what an API is to a college student in two sentences."
reply = requests.post(
    url,
    headers={"Authorization": f"Bearer {key}"},
    json={"model": model, "messages": [{"role": "user", "content": question}]},
    timeout=30,
)
print("Status:", reply.status_code)
if reply.status_code != 200:
    sys.exit(reply.text)
print(reply.json()["choices"][0]["message"]["content"])
