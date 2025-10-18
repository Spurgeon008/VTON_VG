"""Quick test to see what generate_videos actually returns"""
import os
from dotenv import load_dotenv
from google import genai
import base64

# Load environment
load_dotenv()

# Initialize client
client = genai.Client(api_key=os.environ.get('GOOGLE_API_KEY'))

# Create a tiny test image (1x1 pixel PNG)
test_image_data = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==')

print("Testing generate_videos API...")

try:
    # Try different approaches to see what works
    from google.genai.types import Image
    
    # Create Image object
    image_input = Image(
        image_bytes=test_image_data,
        mime_type='image/png'
    )
    
    print(f"Image object created: {type(image_input)}")
    
    # Call API
    response = client.models.generate_videos(
        model="veo-3.1-generate-preview", 
        prompt="A simple test video",
        image=image_input
    )
    
    print(f"Response type: {type(response)}")
    print(f"Response: {response}")
    print(f"Response attributes: {dir(response)}")
    
    if hasattr(response, 'name'):
        print(f"Response name: {response.name}")
    
    if hasattr(response, 'done'):
        print(f"Response done: {response.done}")
        
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()