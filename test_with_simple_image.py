"""
Test with a simple generated image to avoid safety filters
"""
import os
import time
from google import genai
from google.genai import types
from dotenv import load_dotenv
from PIL import Image as PILImage
import io

load_dotenv()

def test_with_simple_image():
    """Test image-to-video with a simple, safe image"""
    print("="*60)
    print("Testing Image-to-Video with Simple Image")
    print("="*60)
    
    api_key = os.getenv('GOOGLE_API_KEY')
    client = genai.Client(api_key=api_key)
    
    # Create a simple landscape image (blue sky, green ground)
    print("\n1. Creating a simple test image...")
    img = PILImage.new('RGB', (720, 480))
    pixels = img.load()
    
    # Blue sky on top half
    for y in range(240):
        for x in range(720):
            pixels[x, y] = (135, 206, 235)  # Sky blue
    
    # Green ground on bottom half
    for y in range(240, 480):
        for x in range(720):
            pixels[x, y] = (34, 139, 34)  # Forest green
    
    # Convert to bytes
    img_bytes_io = io.BytesIO()
    img.save(img_bytes_io, format='JPEG')
    img_bytes = img_bytes_io.getvalue()
    
    print(f"   Image created: 720x480, {len(img_bytes)} bytes")
    
    # Create Image object
    image_input = types.Image(
        image_bytes=img_bytes,
        mime_type='image/jpeg'
    )
    
    # Simple, safe prompt
    prompt = "A peaceful landscape with gentle clouds moving across the sky"
    
    print(f"\n2. Submitting image-to-video request...")
    print(f"   Prompt: {prompt}")
    
    try:
        operation = client.models.generate_videos(
            model="veo-3.1-generate-preview",
            prompt=prompt,
            image=image_input,
        )
        
        print(f"\n3. Request submitted, polling for completion...")
        poll_count = 0
        
        while operation.done != True and poll_count < 60:
            print(f"   Poll {poll_count + 1}: done={operation.done}")
            time.sleep(10)
            operation = client.operations.get(operation)
            poll_count += 1
        
        if operation.done == True:
            print(f"\n4. ✅ Operation complete!")
            
            # Check response
            print(f"\n5. Checking response...")
            print(f"   Response type: {type(operation.response)}")
            
            # Check for filtering
            if hasattr(operation.response, 'rai_media_filtered_count'):
                filtered = operation.response.rai_media_filtered_count
                print(f"   Filtered count: {filtered}")
                if filtered and filtered > 0:
                    reasons = getattr(operation.response, 'rai_media_filtered_reasons', 'Unknown')
                    print(f"   ❌ Content was filtered! Reasons: {reasons}")
                    return False
            
            # Check for videos
            if hasattr(operation.response, 'generated_videos'):
                videos = operation.response.generated_videos
                print(f"   Generated videos: {len(videos)}")
                
                if videos and len(videos) > 0:
                    print(f"\n6. ✅ Video generated successfully!")
                    
                    # Save it
                    video = videos[0]
                    output_path = "test_simple_image_output.mp4"
                    
                    client.files.download(file=video.video)
                    video.video.save(output_path)
                    
                    print(f"   ✅ Video saved to: {output_path}")
                    return True
                else:
                    print(f"   ❌ No videos in response")
                    return False
            else:
                print(f"   ❌ No generated_videos attribute")
                return False
        else:
            print(f"\n❌ Timeout after {poll_count} polls")
            return False
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    result = test_with_simple_image()
    print("\n" + "="*60)
    if result:
        print("✅ TEST PASSED - Image-to-video works!")
    else:
        print("❌ TEST FAILED - Check error messages above")
    print("="*60)
