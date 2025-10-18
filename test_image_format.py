"""Test to find the correct image format for Veo API"""
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import inspect

# Load environment
load_dotenv()

# Initialize client
client = genai.Client(api_key=os.environ.get('GOOGLE_API_KEY'))

# Check what parameters generate_videos accepts
print("Inspecting generate_videos signature:")
sig = inspect.signature(client.models.generate_videos)
print(f"Parameters: {sig}")
print()

# Check if there's a types module with image types
print("Checking types module for image-related classes:")
for attr_name in dir(types):
    if 'image' in attr_name.lower() or 'video' in attr_name.lower():
        print(f"  - {attr_name}")
        attr = getattr(types, attr_name)
        if inspect.isclass(attr):
            try:
                print(f"    Signature: {inspect.signature(attr)}")
            except:
                pass

# Try to see what the actual type expects
print("\nChecking generate_videos docstring:")
print(client.models.generate_videos.__doc__)
