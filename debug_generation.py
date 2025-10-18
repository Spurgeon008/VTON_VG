"""Direct test of the video generation function"""
import os
import sys
sys.path.insert(0, '.')

from dotenv import load_dotenv
from google import genai
import base64

# Load environment
load_dotenv()

# Initialize client
client = genai.Client(api_key=os.environ.get('GOOGLE_API_KEY'))

def test_video_generation():
    print("=== TESTING VIDEO GENERATION ===")
    
    # Create a test image (small PNG)
    test_image_data = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==')
    
    try:
        print("Step 1: Creating Image object...")
        from google.genai.types import Image
        image_input = Image(
            image_bytes=test_image_data,
            mime_type='image/png'
        )
        print(f"✓ Image object created: {type(image_input)}")
        
        print("Step 2: Calling generate_videos...")
        response = client.models.generate_videos(
            model="veo-3.1-generate-preview",
            prompt="A simple test video",
            image=image_input
        )
        print(f"✓ Response received: {type(response)}")
        
        print("Step 3: Checking response attributes...")
        print(f"Response: {response}")
        print(f"Type: {type(response)}")
        print(f"Has name attribute: {hasattr(response, 'name')}")
        
        if hasattr(response, 'name'):
            print(f"Response name: {response.name}")
            print(f"Response name type: {type(response.name)}")
        else:
            print("ERROR: Response has no 'name' attribute!")
            print(f"Available attributes: {dir(response)}")
            
        print("Step 4: Testing operation retrieval...")
        if hasattr(response, 'name') and response.name:
            operation = client.operations.get(response.name)
            print(f"✓ Operation retrieved: {type(operation)}")
        else:
            print("ERROR: Cannot retrieve operation - no name!")
            
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_video_generation()