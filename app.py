import os
import time
import threading
import base64
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
from google import genai
from google.genai import types
import io
from dotenv import load_dotenv
import logging

# Configure logging to file
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app_debug.log'),
        logging.StreamHandler()  # Also log to console
    ]
)

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'static', 'uploads')
VIDEO_FOLDER = os.path.join(os.path.dirname(__file__), 'static', 'videos')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
MAX_FILE_SIZE = 20 * 1024 * 1024  # 20MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Ensure directories exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(VIDEO_FOLDER, exist_ok=True)

# Initialize Google Gemini API client
api_key = os.getenv('GOOGLE_API_KEY')
if not api_key:
    raise ValueError("GOOGLE_API_KEY environment variable not set. Please set it before running the app.")

client = genai.Client(api_key=api_key)

# Store job status
generation_jobs = {}


def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def generate_video_background(image_path, prompt, job_id):
    """
    Generate video in background thread.
    This function runs asynchronously to avoid blocking the main Flask thread.
    """
    log_msg = f"\n{'='*50}\nSTARTING VIDEO GENERATION - JOB {job_id}\n{'='*50}"
    logging.info(log_msg)
    print(log_msg)
    try:
        generation_jobs[job_id]['status'] = 'processing'
        
        log_msg = f"[Job {job_id}] Reading image from: {image_path}"
        logging.info(log_msg)
        print(log_msg)
        
        # Read and encode the image properly
        with open(image_path, 'rb') as f:
            image_bytes = f.read()
        
        # Get MIME type from file extension
        image_ext = os.path.splitext(image_path)[1].lower()
        mime_type = {
            '.jpg': 'image/jpeg',
            '.jpeg': 'image/jpeg',
            '.png': 'image/png',
        }.get(image_ext, 'image/jpeg')
        
        print(f"[Job {job_id}] Image size: {len(image_bytes)} bytes, MIME type: {mime_type}")
        
        # Try creating Image object
        try:
            from google.genai.types import Image
            image_input = Image(
                image_bytes=image_bytes,
                mime_type=mime_type
            )
            print(f"[Job {job_id}] Image object created successfully: {type(image_input)}")
        except Exception as img_err:
            print(f"[Job {job_id}] ERROR creating Image object: {img_err}")
            import traceback
            traceback.print_exc()
            raise img_err
        
        # Generate video using Veo 3.1 with image input
        print(f"[Job {job_id}] Starting video generation with prompt: {prompt}")
        
        # Use the correct API for video generation
        print(f"[Job {job_id}] Calling client.models.generate_videos...")
        response = client.models.generate_videos(
            model="veo-3.1-generate-preview",
            prompt=prompt,
            image=image_input,
        )
        
        print(f"[Job {job_id}] Video generation request submitted.")
        print(f"[Job {job_id}] Response type: {type(response)}")
        print(f"[Job {job_id}] Response repr: {repr(response)}")
        
        # Check if response has name attribute
        if hasattr(response, 'name'):
            print(f"[Job {job_id}] Response name: {response.name}")
            print(f"[Job {job_id}] Response name type: {type(response.name)}")
        else:
            print(f"[Job {job_id}] ERROR: Response has no 'name' attribute!")
            print(f"[Job {job_id}] Available attributes: {[attr for attr in dir(response) if not attr.startswith('_')]}")
            raise Exception(f"Response object {type(response)} has no 'name' attribute")
        
        # The response is a GenerateVideosOperation object
        operation = response
        
        print(f"[Job {job_id}] Operation type: {type(operation)}")
        print(f"[Job {job_id}] Operation done: {operation.done}")
        
        # Poll until video is ready - done will be True when complete
        poll_count = 0
        max_polls = 360  # 60 minutes with 10-second intervals
        
        while operation.done != True and poll_count < max_polls:
            print(f"[Job {job_id}] Waiting for video generation... (poll {poll_count + 1})")
            generation_jobs[job_id]['poll_count'] = poll_count + 1
            time.sleep(10)
            
            # Refresh the operation status - check operation type first
            print(f"[Job {job_id}] Refreshing operation status...")
            print(f"[Job {job_id}] Operation type before refresh: {type(operation)}")
            
            if hasattr(operation, 'name'):
                operation_name = operation.name
                print(f"[Job {job_id}] Using operation name: {operation_name}")
            else:
                print(f"[Job {job_id}] ERROR: Operation has no 'name' attribute!")
                print(f"[Job {job_id}] Operation type: {type(operation)}")
                print(f"[Job {job_id}] Operation repr: {repr(operation)}")
                raise Exception(f"Operation object {type(operation)} has no 'name' attribute")
            
            operation = client.operations.get(operation_name)
            poll_count += 1
        
        if operation.done != True:
            raise TimeoutError("Video generation timed out after 60 minutes")
        
        # Download and save the video
        print(f"[Job {job_id}] Video generation complete!")
        print(f"[Job {job_id}] Operation response: {operation.response}")
        
        # Get the generated video from the response
        if hasattr(operation.response, 'generated_videos') and operation.response.generated_videos:
            generated_video = operation.response.generated_videos[0]
            video_filename = f"video_{job_id}.mp4"
            video_path = os.path.join(VIDEO_FOLDER, video_filename)
            
            print(f"[Job {job_id}] Downloading video to {video_path}...")
            
            # Save the video - the API structure might vary
            if hasattr(generated_video, 'video'):
                generated_video.video.save(video_path)
            elif hasattr(generated_video, 'data'):
                with open(video_path, 'wb') as f:
                    f.write(generated_video.data)
            else:
                # Try to save the generated_video directly if it's bytes
                with open(video_path, 'wb') as f:
                    f.write(generated_video)
            
            generation_jobs[job_id]['status'] = 'completed'
            generation_jobs[job_id]['video_url'] = f'/static/videos/{video_filename}'
            generation_jobs[job_id]['message'] = 'Video generated successfully!'
            print(f"[Job {job_id}] Video saved successfully!")
        else:
            raise Exception("No generated videos found in response")
        
    except Exception as e:
        error_msg = str(e)
        print(f"[Job {job_id}] Error: {error_msg}")
        import traceback
        traceback.print_exc()
        generation_jobs[job_id]['status'] = 'failed'
        generation_jobs[job_id]['error'] = error_msg


@app.route('/')
def index():
    """Serve the main page."""
    return render_template('index.html')


@app.route('/api/generate', methods=['POST'])
def generate_video():
    """
    Handle video generation request.
    Accepts image file and text prompt.
    """
    logging.info("=== Video generation request received ===")
    print("=== Video generation request received ===")
    try:
        # Check if image file is present
        if 'image' not in request.files:
            logging.error("No image file provided")
            print("Error: No image file provided")
            return jsonify({'error': 'No image file provided'}), 400
        
        file = request.files['image']
        if file.filename == '':
            print("Error: No image file selected")
            return jsonify({'error': 'No image file selected'}), 400
        
        if not allowed_file(file.filename):
            print(f"Error: Invalid file type: {file.filename}")
            return jsonify({'error': 'Invalid file type. Allowed: png, jpg, jpeg, gif, webp'}), 400
        
        # Get prompt from form
        prompt = request.form.get('prompt', '')
        if not prompt or len(prompt.strip()) == 0:
            print("Error: Prompt cannot be empty")
            return jsonify({'error': 'Prompt cannot be empty'}), 400
        
        print(f"Received prompt: {prompt}")
        print(f"Received file: {file.filename}")
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        timestamp = int(time.time() * 1000)
        filename = f"{timestamp}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        print(f"File saved to: {filepath}")
        
        # Create job ID
        job_id = f"job_{timestamp}"
        
        # Initialize job status
        generation_jobs[job_id] = {
            'status': 'queued',
            'image': filename,
            'prompt': prompt,
            'poll_count': 0
        }
        
        print(f"Created job: {job_id}")
        
        # Start background thread for video generation
        thread = threading.Thread(
            target=generate_video_background,
            args=(filepath, prompt, job_id),
            daemon=True
        )
        thread.start()
        
        print(f"Started background thread for job: {job_id}")
        
        return jsonify({
            'job_id': job_id,
            'status': 'queued',
            'message': 'Video generation started. This may take a few minutes...'
        }), 202
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500


@app.route('/api/status/<job_id>', methods=['GET'])
def get_status(job_id):
    """Check the status of a video generation job."""
    if job_id not in generation_jobs:
        return jsonify({'error': 'Job not found'}), 404
    
    job = generation_jobs[job_id]
    return jsonify({
        'job_id': job_id,
        'status': job['status'],
        'poll_count': job.get('poll_count', 0),
        'image': job.get('image'),
        'prompt': job.get('prompt'),
        'video_url': job.get('video_url'),
        'message': job.get('message'),
        'error': job.get('error')
    }), 200


@app.route('/api/videos/<path:filename>', methods=['GET'])
def download_video(filename):
    """Download a generated video."""
    try:
        video_path = os.path.join(app.config['VIDEO_FOLDER'], secure_filename(filename))
        if not os.path.exists(video_path):
            return jsonify({'error': 'Video not found'}), 404
        
        return send_file(
            video_path,
            mimetype='video/mp4',
            as_attachment=True,
            download_name=filename
        )
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({'status': 'healthy'}), 200


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
