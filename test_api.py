from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('GOOGLE_API_KEY')
client = genai.Client(api_key=api_key)

print("Available methods in client:")
print([m for m in dir(client) if not m.startswith('_')])

print("\nAvailable methods in client.models:")
print([m for m in dir(client.models) if not m.startswith('_')])

print("\nTrying to find video generation methods...")
for attr in dir(client):
    if 'video' in attr.lower():
        print(f"  - client.{attr}")

for attr in dir(client.models):
    if 'video' in attr.lower() or 'generate' in attr.lower():
        print(f"  - client.models.{attr}")
