"""
Test image-to-video generation with Andrew.jpg
This will help us understand if the image is being filtered and why
"""
import os
import time
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

def test_andrew_image():
    """Test with Andrew.jpg specifically"""
    print("="*60)
    print("Testing Image-to-Video with Andrew.jpg")
    print("="*60)
    
    api_key = os.getenv('GOOGLE_API_KEY')
    client = genai.Client(api_key=api_key)
    
    # Check if Andrew.jpg exists
    image_path = "Andrew.jpg"
    if not os.path.exists(image_path):
        print(f"❌ Error: {image_path} not found in current directory")
        print("Please make sure Andrew.jpg is in the project root folder")
        return False
    
    print(f"\n1. Reading image: {image_path}")
    
    # Read the image
    with open(image_path, 'rb') as f:
        image_bytes = f.read()
    
    print(f"   Image size: {len(image_bytes)} bytes")
    
    # Determine MIME type
    image_ext = os.path.splitext(image_path)[1].lower()
    mime_type = 'image/jpeg' if image_ext in ['.jpg', '.jpeg'] else 'image/png'
    
    # Create Image object
    image_input = types.Image(
        image_bytes=image_bytes,
        mime_type=mime_type
    )
    
    print(f"   MIME type: {mime_type}")
    
    # Test with different prompts and configurations
    test_configs = [
        {
            "name": "Test 1: Simple prompt, default settings",
            "prompt": "The scene comes to life with gentle movement and natural lighting",
            "config": None
        },
        {
            "name": "Test 2: With person_generation=allow_adult",
            "prompt": "The person in the image smiles warmly at the camera",
            "config": types.GenerateVideosConfig(
                person_generation="allow_adult"
            )
        },
        {
            "name": "Test 3: Abstract movement, no person mention",
            "prompt": "Soft light moves across the scene with a gentle breeze effect",
            "config": None
        }
    ]
    
    for test in test_configs:
        print(f"\n{'='*60}")
        print(test["name"])
        print(f"{'='*60}")
        print(f"Prompt: {test['prompt']}")
        
        try:
            print("\n2. Submitting request...")
            
            if test["config"]:
                operation = client.models.generate_videos(
                    model="veo-3.1-generate-preview",
                    prompt=test["prompt"],
                    image=image_input,
                    config=test["config"]
                )
            else:
                operation = client.models.generate_videos(
                    model="veo-3.1-generate-preview",
                    prompt=test["prompt"],
                    image=image_input,
                )
            
            print("3. Polling for completion...")
            poll_count = 0
            
            while operation.done != True and poll_count < 60:
                print(f"   Poll {poll_count + 1}: done={operation.done}")
                time.sleep(10)
                operation = client.operations.get(operation)
                poll_count += 1
            
            if operation.done == True:
                print("\n4. ✅ Operation complete!")
                
                # Inspect response
                print("\n5. Inspecting response...")
                response = operation.response
                
                # Check for filtering
                if hasattr(response, 'rai_media_filtered_count'):
                    filtered_count = response.rai_media_filtered_count
                    print(f"   Filtered count: {filtered_count}")
                    
                    if filtered_count and filtered_count > 0:
                        if hasattr(response, 'rai_media_filtered_reasons'):
                            reasons = response.rai_media_filtered_reasons
                            print(f"   ❌ FILTERED! Reasons: {reasons}")
                        else:
                            print(f"   ❌ FILTERED! (No specific reasons provided)")
                        continue  # Try next test
                
                # Check for videos
                if hasattr(response, 'generated_videos'):
                    videos = response.generated_videos
                    print(f"   Generated videos count: {len(videos)}")
                    
                    if videos and len(videos) > 0:
                        print("\n6. ✅ SUCCESS! Video generated!")
                        
                        # Save it
                        video = videos[0]
                        output_path = f"andrew_test_{test_configs.index(test) + 1}.mp4"
                        
                        print(f"   Downloading to: {output_path}")
                        client.files.download(file=video.video)
                        video.video.save(output_path)
                        
                        print(f"   ✅ Video saved successfully!")
                        return True  # Success!
                    else:
                        print("   ❌ No videos in response (empty list)")
                else:
                    print("   ❌ No generated_videos attribute")
            else:
                print(f"\n❌ Timeout after {poll_count} polls")
                
        except Exception as e:
            print(f"\n❌ Error: {e}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "="*60)
    print("All tests completed - none succeeded")
    print("="*60)
    return False

if __name__ == "__main__":
    print("\nThis script will test Andrew.jpg with multiple configurations")
    print("to determine if and why it's being filtered.\n")
    
    result = test_andrew_image()
    
    print("\n" + "="*60)
    print("FINAL RESULT")
    print("="*60)
    
    if result:
        print("✅ SUCCESS - Andrew.jpg works with at least one configuration!")
        print("Check the generated video file(s) in the project directory.")
    else:
        print("❌ FAILED - Andrew.jpg is being filtered in all configurations")
        print("\nPossible reasons:")
        print("1. Image contains a person (requires person_generation settings)")
        print("2. Image quality or content triggers safety filters")
        print("3. Regional restrictions on person generation")
        print("\nRecommendation: Try with a different image (landscape, product, etc.)")
    
    print("="*60)
