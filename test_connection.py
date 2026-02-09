import os
from openai import OpenAI
from dotenv import load_dotenv
import sys

# Force utf-8 encoding for stdout just in case
sys.stdout.reconfigure(encoding='utf-8')

# Load environment variables
load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

if not API_KEY:
    print("ERROR: API Key not found in .env variable OPENROUTER_API_KEY")
    exit(1)

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key=API_KEY,
)

try:
    print("Sending test request to OpenRouter...")
    response = client.chat.completions.create(
        model="google/gemini-2.0-flash-001",
        messages=[
            {"role": "user", "content": "Say 'Connection Successful' if you can hear me."}
        ],
    )
    print(f"SUCCESS! Response: {response.choices[0].message.content}")
except Exception as e:
    print(f"ERROR: {e}")
