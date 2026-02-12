import os
import sys
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("ZAI_API_KEY")
base_url = os.getenv("ZAI_BASE_URL")
model = os.getenv("ZAI_MODEL")

print("Testing Z.ai connection...")
print(f"Base URL: {base_url}")
print(f"Model: {model}")
print(f"API Key (first 5): {api_key[:5]}...")

client = OpenAI(api_key=api_key, base_url=base_url)

try:
    response = client.chat.completions.create(
        model=model, messages=[{"role": "user", "content": "Say hello"}], max_tokens=10
    )
    print("SUCCESS: Connection established.")
    print(f"Response: {response.choices[0].message.content}")
except Exception as e:
    print(f"FAILURE: {type(e).__name__}: {e}")
    sys.exit(1)
