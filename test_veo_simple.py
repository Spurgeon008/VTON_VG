"""
Simple test script to verify Veo 3.1 API integration
"""
import os
import time
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_text_to_video():
    """Test basic text-to-video generation"""
    print("Testing Text-to-Video Generation...")
    
    api_key = os.getenv('GOOGLE_API_KEY')
    if not api_key:
        print("ERROR: GOOGLE_API_KEY not found in .env file")
        return False
    
    client = genai.Client(api_key=api_key)
    
    prompt = "A close up of a calico kitten sleeping peacefully in warm sunlight"
    
    print(f"Prompt: {prompt}")
    print("Submitting request to Veo 3.1...")
    
    try:
        operation = client.models.generate_videos(
            model="veo-3.1-generate-preview",
            prompt=prompt,
        )
        
        print(f"Request submitted! Operation done: {operation.done}")
        print("Polling for completion (this may take several minutes)...")
        print("Note: operation.done starts as None, then becomes True when complete")
        
        poll_count = 0
        # Use != True to handle None and False
        while operation.done != True and poll_count < 60:  # Max 10 minutes
            print(f"  Poll {poll_count + 1}: Still processing... (done={operation.done})")
            time.sleep(10)
            operation = client.operations.get(operation)
            poll_count += 1
        
        if operation.done == True:
            print("✅ Video generation completed!")
            
            # Save the video
            generated_video = operation.response.generated_videos[0]
            output_path = "test_output.mp4"
            
            client.files.download(file=generated_video.video)
            generated_video.video.save(output_path)
            
            print(f"✅ Video saved to: {output_path}")
            return True
        else:
            print("❌ Timeout: Video generation took too long")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_image_to_video():
    """Test image-to-video generation"""
    print("\nTesting Image-to-Video Generation...")
    
    # Check if test image exists
    test_image = "static/uploads/test_image.jpg"
    if not os.path.exists(test_image):
        print(f"⚠️  Test image not found at {test_image}")
        print("Please add a test image to test this feature")
        return False
    
    api_key = os.getenv('GOOGLE_API_KEY')
    client = genai.Client(api_key=api_key)
    
    # Read image
    with open(test_image, 'rb') as f:
        image_bytes = f.read()
    
    image_input = types.Image(
        image_bytes=image_bytes,
        mime_type='image/jpeg'
    )
    
    prompt = "The scene comes to life with gentle movement and warm lighting"
    
    print(f"Prompt: {prompt}")
    print("Submitting request to Veo 3.1...")
    
    try:
        operation = client.models.generate_videos(
            model="veo-3.1-generate-preview",
            prompt=prompt,
            image=image_input,
        )
        
        print(f"Request submitted! Operation done: {operation.done}")
        print("Polling for completion (this may take several minutes)...")
        print("Note: operation.done starts as None, then becomes True when complete")
        
        poll_count = 0
        # Use != True to handle None and False
        while operation.done != True and poll_count < 60:
            print(f"  Poll {poll_count + 1}: Still processing... (done={operation.done})")
            time.sleep(10)
            operation = client.operations.get(operation)
            poll_count += 1
        
        if operation.done == True:
            print("✅ Video generation completed!")
            
            # Save the video
            generated_video = operation.response.generated_videos[0]
            output_path = "test_image_to_video.mp4"
            
            client.files.download(file=generated_video.video)
            generated_video.video.save(output_path)
            
            print(f"✅ Video saved to: {output_path}")
            return True
        else:
            print("❌ Timeout: Video generation took too long")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("="*60)
    print("Veo 3.1 API Test Script")
    print("="*60)
    
    # Test text-to-video
    result1 = test_text_to_video()
    
    # Test image-to-video (if test image exists)
    result2 = test_image_to_video()
    
    print("\n" + "="*60)
    print("Test Results:")
    print(f"  Text-to-Video: {'✅ PASSED' if result1 else '❌ FAILED'}")
    print(f"  Image-to-Video: {'✅ PASSED' if result2 else '⚠️  SKIPPED (no test image)'}")
    print("="*60)
