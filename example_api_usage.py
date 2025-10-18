"""
Example Python Script: Using the Image to Video Generator API
This script demonstrates how to programmatically generate videos using the application
"""

import requests
import time
import json
from pathlib import Path

# Configuration
API_BASE_URL = 'http://localhost:5000'
IMAGE_PATH = 'path/to/your/image.jpg'  # Change this to your image path
PROMPT = """A stunning mountain landscape at sunrise. Golden sunlight breaks through the clouds, 
illuminating the snow-capped peaks. A flock of birds flies across the sky. 
Cinematic, breathtaking, 4K quality."""

# Colors for console output
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    print(f"\n{Colors.HEADER}{Colors.BOLD}{text}{Colors.ENDC}\n")

def print_success(text):
    print(f"{Colors.OKGREEN}✓ {text}{Colors.ENDC}")

def print_info(text):
    print(f"{Colors.OKCYAN}ℹ {text}{Colors.ENDC}")

def print_warning(text):
    print(f"{Colors.WARNING}⚠ {text}{Colors.ENDC}")

def print_error(text):
    print(f"{Colors.FAIL}✗ {text}{Colors.ENDC}")

def check_server():
    """Check if the server is running"""
    try:
        response = requests.get(f'{API_BASE_URL}/health', timeout=5)
        if response.status_code == 200:
            print_success("Server is running")
            return True
    except requests.exceptions.ConnectionError:
        print_error(f"Cannot connect to {API_BASE_URL}")
        print_info("Make sure the Flask app is running: python app.py")
        return False

def upload_and_generate(image_path, prompt):
    """Upload image and generate video"""
    
    # Check if image exists
    if not Path(image_path).exists():
        print_error(f"Image not found: {image_path}")
        return None
    
    print_info(f"Loading image: {image_path}")
    
    # Prepare the request
    with open(image_path, 'rb') as img_file:
        files = {'image': img_file}
        data = {'prompt': prompt}
        
        print_info("Sending request to server...")
        
        try:
            response = requests.post(
                f'{API_BASE_URL}/api/generate',
                files=files,
                data=data,
                timeout=30
            )
        except requests.exceptions.Timeout:
            print_error("Request timed out")
            return None
        except requests.exceptions.RequestException as e:
            print_error(f"Request failed: {str(e)}")
            return None
    
    if response.status_code == 202:
        result = response.json()
        print_success(f"Video generation started!")
        print_info(f"Job ID: {result['job_id']}")
        print_info(f"Message: {result['message']}")
        return result['job_id']
    else:
        error_data = response.json()
        print_error(f"Failed to start generation: {error_data.get('error', 'Unknown error')}")
        return None

def check_status(job_id):
    """Check the status of a generation job"""
    try:
        response = requests.get(f'{API_BASE_URL}/api/status/{job_id}', timeout=10)
        
        if response.status_code == 200:
            return response.json()
        else:
            print_error(f"Status check failed: {response.status_code}")
            return None
    except requests.exceptions.RequestException as e:
        print_error(f"Status request failed: {str(e)}")
        return None

def wait_for_completion(job_id, max_wait_minutes=60, poll_interval=5):
    """Poll until video generation is complete"""
    
    print_header("Polling for Completion")
    start_time = time.time()
    max_wait_seconds = max_wait_minutes * 60
    poll_count = 0
    
    while True:
        status_data = check_status(job_id)
        
        if status_data is None:
            print_warning("Status check returned no data, retrying...")
            time.sleep(poll_interval)
            continue
        
        current_status = status_data['status']
        poll_count = status_data['poll_count']
        
        if current_status == 'processing':
            elapsed = time.time() - start_time
            elapsed_min = int(elapsed // 60)
            print_info(f"Processing... (Poll #{poll_count}, Elapsed: {elapsed_min}m) ", end='', flush=True)
            print()
        
        elif current_status == 'completed':
            print_success("Video generation completed!")
            return status_data
        
        elif current_status == 'failed':
            print_error(f"Video generation failed: {status_data.get('error', 'Unknown error')}")
            return None
        
        elif current_status == 'queued':
            print_info(f"Queued for processing...")
        
        # Check timeout
        if time.time() - start_time > max_wait_seconds:
            print_error(f"Generation timed out after {max_wait_minutes} minutes")
            return None
        
        # Wait before next poll
        time.sleep(poll_interval)

def download_video(job_id, output_path=None):
    """Download the generated video"""
    
    # Get video URL from status
    status_data = check_status(job_id)
    if not status_data or 'video_url' not in status_data:
        print_error("Video URL not found")
        return False
    
    video_url = status_data['video_url']
    filename = video_url.split('/')[-1]
    
    if output_path is None:
        output_path = f"generated_{filename}"
    
    print_info(f"Downloading video: {output_path}")
    
    try:
        response = requests.get(f"{API_BASE_URL}{video_url}", timeout=60, stream=True)
        
        if response.status_code == 200:
            with open(output_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            file_size_mb = Path(output_path).stat().st_size / (1024 * 1024)
            print_success(f"Video downloaded successfully! ({file_size_mb:.2f} MB)")
            print_info(f"Saved to: {Path(output_path).absolute()}")
            return True
        else:
            print_error(f"Download failed: {response.status_code}")
            return False
    
    except requests.exceptions.RequestException as e:
        print_error(f"Download failed: {str(e)}")
        return False

def main():
    """Main function"""
    
    print_header("Image to Video Generator - API Example")
    
    # Check server
    if not check_server():
        return
    
    # Start generation
    job_id = upload_and_generate(IMAGE_PATH, PROMPT)
    if not job_id:
        return
    
    # Wait for completion
    result = wait_for_completion(job_id)
    if not result:
        return
    
    # Download video
    if download_video(job_id, output_path='my_generated_video.mp4'):
        print_header("✨ Done! ✨")
        print_success("Your video has been generated and downloaded!")
    else:
        print_error("Failed to download video")

# Example 2: Batch Processing Multiple Images
def batch_generate(image_prompts_list):
    """
    Generate videos for multiple images
    
    Args:
        image_prompts_list: List of tuples (image_path, prompt)
    
    Example:
        batch_generate([
            ('image1.jpg', 'A cat running'),
            ('image2.jpg', 'A dog swimming'),
        ])
    """
    
    print_header("Batch Video Generation")
    
    jobs = []
    
    # Start all jobs
    for image_path, prompt in image_prompts_list:
        print_info(f"Submitting: {image_path}")
        job_id = upload_and_generate(image_path, prompt)
        if job_id:
            jobs.append({
                'job_id': job_id,
                'image_path': image_path,
                'prompt': prompt
            })
        time.sleep(2)  # Small delay between submissions
    
    print_info(f"Submitted {len(jobs)} jobs, waiting for completion...")
    
    # Wait for all jobs
    completed = []
    for i, job in enumerate(jobs, 1):
        print_info(f"[{i}/{len(jobs)}] Waiting for job {job['job_id']}...")
        result = wait_for_completion(job['job_id'])
        if result:
            job['result'] = result
            download_video(job['job_id'], f"video_{i}.mp4")
            completed.append(job)
    
    print_header("Batch Processing Complete")
    print_success(f"Generated {len(completed)} videos")

if __name__ == '__main__':
    # Run single video generation
    main()
    
    # Uncomment below to run batch processing
    # batch_generate([
    #     ('image1.jpg', 'A beautiful sunset'),
    #     ('image2.jpg', 'A mountain landscape'),
    # ])
