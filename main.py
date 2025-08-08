import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

if len(sys.argv) < 2:
    print("Usage: uv run main.py <prompt>")
    sys.exit(1)

prompt = sys.argv[1]

api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

messages = [
    types.Content(role="user", parts=[types.Part(text=prompt)])
]

res = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages)

print(f"{res.text}")

if "--verbose" in sys.argv:
    print(f"User prompt: {prompt}")
    print(f"Prompt tokens: {res.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {res.usage_metadata.candidates_token_count}")
