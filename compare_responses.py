"""
Compare text-to-video vs image-to-video API responses
"""
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

def inspect_response(response_obj, name):
    """Print response structure"""
    print(f"\n{'='*60}")
    print(f"{name}")
    print(f"{'='*60}")
    print(f"Type: {type(response_obj)}")
    
    attrs = [attr for attr in dir(response_obj) if not attr.startswith('_')]
    print(f"Attributes: {attrs}")
    
    # Check for video-related attributes
    for attr in ['generated_videos', 'generatedVideos', 'generated_samples', 'generatedSamples']:
        if hasattr(response_obj, attr):
            val = getattr(response_obj, attr)
            print(f"  ✅ {attr}: {type(val)}, length={len(val) if val else 0}")
            if val:
                print(f"     First item type: {type(val[0])}")
                print(f"     First item attrs: {[a for a in dir(val[0]) if not a.startswith('_')][:10]}")

def main():
    api_key = os.getenv('GOOGLE_API_KEY')
    client = genai.Client(api_key=api_key)
    
    print("This script compares text-to-video vs image-to-video responses")
    print("Note: This will take several minutes as it generates actual videos")
    
    # Test 1: Text-to-video (we know this works)
    print("\n" + "="*60)
    print("TEST 1: Text-to-Video")
    print("="*60)
    
    operation = client.models.generate_videos(
        model="veo-3.1-generate-preview",
        prompt="A calico kitten sleeping in sunlight",
    )
    
    print("Waiting for completion...")
    import time
    while operation.done != True:
        time.sleep(10)
        operation = client.operations.get(operation)
    
    print("\n✅ Text-to-video completed!")
    inspect_response(operation.response, "Text-to-Video Response")
    
    # Test 2: Image-to-video
    print("\n" + "="*60)
    print("TEST 2: Image-to-Video")
    print("="*60)
    
    # Create a simple test image
    from PIL import Image as PILImage
    import io
    
    # Create a simple colored image
    img = PILImage.new('RGB', (512, 512), color='blue')
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='JPEG')
    img_bytes = img_bytes.getvalue()
    
    image_input = types.Image(
        image_bytes=img_bytes,
        mime_type='image/jpeg'
    )
    
    operation2 = client.models.generate_videos(
        model="veo-3.1-generate-preview",
        prompt="The scene comes to life with gentle movement",
        image=image_input,
    )
    
    print("Waiting for completion...")
    while operation2.done != True:
        time.sleep(10)
        operation2 = client.operations.get(operation2)
    
    print("\n✅ Image-to-video completed!")
    inspect_response(operation2.response, "Image-to-Video Response")
    
    # Compare
    print("\n" + "="*60)
    print("COMPARISON")
    print("="*60)
    
    text_attrs = set(dir(operation.response))
    image_attrs = set(dir(operation2.response))
    
    print(f"Common attributes: {text_attrs & image_attrs}")
    print(f"Only in text-to-video: {text_attrs - image_attrs}")
    print(f"Only in image-to-video: {image_attrs - text_attrs}")

if __name__ == "__main__":
    main()
