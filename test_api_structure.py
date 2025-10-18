"""
Test script to understand the Veo API response structure
"""
import os
import time
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

def inspect_object(obj, name="object", depth=0):
    """Recursively inspect an object's structure"""
    indent = "  " * depth
    print(f"{indent}{name}:")
    print(f"{indent}  Type: {type(obj)}")
    print(f"{indent}  Repr: {repr(obj)[:100]}")
    
    # Get non-private attributes
    attrs = [attr for attr in dir(obj) if not attr.startswith('_')]
    if attrs:
        print(f"{indent}  Attributes: {attrs[:10]}")  # Show first 10
    
    # Try to access common attributes
    for attr in ['done', 'name', 'response', 'video', 'generated_videos', 'video_bytes']:
        if hasattr(obj, attr):
            val = getattr(obj, attr)
            print(f"{indent}  .{attr} = {type(val).__name__}: {repr(val)[:50]}")

def test_text_to_video_structure():
    """Test and inspect the API response structure"""
    print("="*60)
    print("Testing Veo 3.1 API Response Structure")
    print("="*60)
    
    api_key = os.getenv('GOOGLE_API_KEY')
    client = genai.Client(api_key=api_key)
    
    prompt = "A close up of a calico kitten sleeping peacefully"
    
    print(f"\n1. Submitting request...")
    operation = client.models.generate_videos(
        model="veo-3.1-generate-preview",
        prompt=prompt,
    )
    
    print(f"\n2. Initial operation:")
    inspect_object(operation, "operation", 0)
    
    print(f"\n3. Polling for completion...")
    poll_count = 0
    while operation.done != True and poll_count < 60:
        print(f"   Poll {poll_count + 1}: done={operation.done}")
        time.sleep(10)
        operation = client.operations.get(operation)
        poll_count += 1
    
    if operation.done == True:
        print(f"\n4. Operation complete!")
        inspect_object(operation, "completed_operation", 0)
        
        print(f"\n5. Inspecting response:")
        if hasattr(operation, 'response'):
            inspect_object(operation.response, "operation.response", 1)
            
            print(f"\n6. Inspecting generated_videos:")
            if hasattr(operation.response, 'generated_videos'):
                videos = operation.response.generated_videos
                print(f"   Number of videos: {len(videos)}")
                
                if videos:
                    print(f"\n7. Inspecting first video:")
                    inspect_object(videos[0], "generated_videos[0]", 2)
                    
                    print(f"\n8. Inspecting video object:")
                    if hasattr(videos[0], 'video'):
                        inspect_object(videos[0].video, "generated_videos[0].video", 3)
                        
                        print(f"\n9. Attempting to download...")
                        try:
                            video_obj = videos[0].video
                            client.files.download(file=video_obj)
                            print(f"   ✅ Download successful!")
                            
                            print(f"\n10. Attempting to save...")
                            video_obj.save("test_structure_output.mp4")
                            print(f"   ✅ Save successful!")
                            
                        except Exception as e:
                            print(f"   ❌ Error: {e}")
                            import traceback
                            traceback.print_exc()
    else:
        print(f"\n❌ Timeout after {poll_count} polls")

if __name__ == "__main__":
    test_text_to_video_structure()
