# Image to Video Generator - MVP

A minimal viable product web application that generates 8-second videos from images using Google's Veo 3.1 model via the Gemini API.

## Features

- 🎬 **Image to Video Generation**: Upload an image and generate a video from it
- 📝 **Text Prompt Control**: Describe what should happen in the video
- ⚡ **Real-time Status Updates**: Track video generation progress
- 💾 **Video Download**: Download generated videos
- 🎨 **Modern UI**: Clean, responsive interface
- 🔄 **Async Processing**: Background video generation doesn't block the interface

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **API**: Google Gemini API (Veo 3.1 Model)
- **Video Storage**: Local filesystem

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Google Gemini API key ([Get it here](https://aistudio.google.com/apikey))

## Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd image-to-video-app
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**:
   
   On Windows (PowerShell):
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
   
   On Windows (Command Prompt):
   ```cmd
   venv\Scripts\activate
   ```
   
   On macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**:
   - Copy `.env.example` to `.env`
   - Open `.env` and replace `your_api_key_here` with your actual Google API key
   
   ```bash
   copy .env.example .env
   ```
   
   Then edit `.env`:
   ```
   GOOGLE_API_KEY=sk-xxxxxxxxxxxxx
   ```

## Configuration

Before running the app, ensure you have:

1. **Google API Key**: 
   - Visit [Google AI Studio](https://aistudio.google.com/apikey)
   - Create a new API key
   - Copy the key to your `.env` file

2. **Required Directories** (auto-created on first run):
   - `static/uploads/` - Stores uploaded images
   - `static/videos/` - Stores generated videos

## Running the Application

1. **Make sure your virtual environment is activated** (if using one)

2. **Load environment variables** (Windows PowerShell):
   ```powershell
   $env:GOOGLE_API_KEY = "your-api-key-here"
   ```

3. **Run the Flask application**:
   ```bash
   python app.py
   ```

4. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

## Usage

1. **Upload an Image**:
   - Click the upload area or drag and drop an image
   - Supported formats: PNG, JPG, GIF, WebP (max 20MB)

2. **Write a Prompt**:
   - Describe what the video should show
   - Include details about: subject, action, style, camera movement, and mood
   - Example: "A woman walks confidently through a sunny garden, wearing a flowing red dress..."

3. **Generate Video**:
   - Click "Generate Video"
   - Status updates show generation progress
   - This typically takes 1-5 minutes

4. **Download Video**:
   - Once generated, the video appears in the preview
   - Click "Download Video" to save it

## Example Prompts

### Example 1: Nature Scene
```
A serene landscape shot of a misty mountain peak at sunrise. 
The camera slowly pulls back to reveal a vast alpine valley below, 
with morning fog rolling through the forests. Cinematic, warm golden lighting, 8K quality.
```

### Example 2: Portrait
```
Medium shot of a person wearing stylish sunglasses and a denim jacket, 
smiling confidently at the camera. They walk forward with a relaxed stride 
through a sun-drenched urban street. Bright, vibrant, summer aesthetic.
```

### Example 3: Product
```
Close-up of a sleek modern smartphone displaying colorful app icons. 
The camera slowly rotates around the device showing its elegant curves and design. 
Studio lighting, professional product photography style.
```

## Project Structure

```
image-to-video-app/
├── app.py                    # Flask backend application
├── requirements.txt          # Python dependencies
├── .env.example             # Environment variables template
├── .env                     # Environment variables (create from .env.example)
├── templates/
│   └── index.html           # Frontend UI
├── static/
│   ├── uploads/             # Uploaded images (auto-created)
│   └── videos/              # Generated videos (auto-created)
└── README.md                # This file
```

## API Endpoints

### POST `/api/generate`
Generate a video from an image and prompt.

**Request**:
```
Content-Type: multipart/form-data
- image: File (required)
- prompt: String (required)
```

**Response**:
```json
{
  "job_id": "job_1696000000000",
  "status": "queued",
  "message": "Video generation started..."
}
```

### GET `/api/status/<job_id>`
Check the status of a video generation job.

**Response**:
```json
{
  "job_id": "job_1696000000000",
  "status": "completed|processing|failed|queued",
  "poll_count": 15,
  "video_url": "/static/videos/video_job_1696000000000.mp4",
  "message": "Video generated successfully!",
  "error": null
}
```

### GET `/api/videos/<filename>`
Download a generated video file.

### GET `/health`
Health check endpoint.

**Response**:
```json
{
  "status": "healthy"
}
```

## Prompt Writing Tips

For best results with Veo 3.1:

1. **Be Descriptive**: Use specific adjectives and details
2. **Specify Action**: Describe what's happening (walking, dancing, etc.)
3. **Set the Style**: Film noir, cinematic, cartoon, watercolor, etc.
4. **Camera Movement**: Use terms like "dolly shot", "pan", "zoom out", "tracking shot"
5. **Lighting & Mood**: Mention "golden hour", "cool blue tones", "moody", etc.
6. **Composition**: Describe shot type: "wide shot", "close-up", "overhead view"
7. **Keep it Under 1024 Characters**: The API has token limits

### Good vs. Poor Prompts

❌ **Poor**: "A dog running"

✅ **Good**: "A fluffy golden retriever running joyfully through a sun-drenched field of wildflowers, the camera tracking alongside at eye level, warm summer afternoon, cinematic depth of field"

## Video Generation Details

- **Duration**: 8 seconds
- **Resolution**: 720p
- **Frame Rate**: 24 fps
- **Format**: MP4 with audio
- **Models Used**:
  - Veo 3.1 Preview for video generation
  - Nano Banana (Gemini 2.5 Flash) for optional image generation
- **Cost**: Check [Google Pricing](https://ai.google.dev/gemini-api/docs/pricing#veo-3.1)

## Limitations

- Maximum 20MB image file size
- Video retention: 2 days (download within this timeframe)
- Generation latency: 11 seconds minimum, up to 6 minutes peak
- Generated videos are watermarked with SynthID
- Up to 3 reference images can be used (current MVP uses 1)

## Troubleshooting

### Issue: "GOOGLE_API_KEY environment variable not set"
**Solution**: Create a `.env` file with your API key or set it as an environment variable before running.

### Issue: "Image file not found after upload"
**Solution**: Ensure the `static/uploads/` directory has write permissions.

### Issue: "Video generation times out"
**Solution**: This is expected for complex prompts. The API can take up to 6 minutes. Check the status periodically.

### Issue: "Safety filter blocked the video"
**Solution**: Modify your prompt to remove potentially unsafe content. Veo has safety filters to prevent harmful content.

### Issue: Module not found errors
**Solution**: Ensure all dependencies are installed:
```bash
pip install -r requirements.txt
```

## Security Notes

- API keys should never be committed to version control
- Use `.env` file and add it to `.gitignore`
- File uploads are validated for type and size
- Uploaded files are stored securely with timestamp prefixes

## Future Enhancements

- [ ] Support for up to 3 reference images
- [ ] Video extension (extend existing videos)
- [ ] First and last frame interpolation
- [ ] Negative prompts support
- [ ] Different aspect ratios (9:16 for mobile)
- [ ] User authentication
- [ ] Video history/gallery
- [ ] Advanced settings (resolution, duration)
- [ ] Batch video generation
- [ ] WebSocket for real-time updates

## References

- [Google Gemini API Documentation](https://ai.google.dev/gemini-api/docs)
- [Veo 3.1 Video Generation Guide](https://ai.google.dev/gemini-api/docs/video)
- [Veo Prompt Guide](https://ai.google.dev/gemini-api/docs/video#veo-prompt-guide)
- [Get Google API Key](https://aistudio.google.com/apikey)

## License

MIT License - Feel free to use this project as a base for your own applications.

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the [Google Gemini API docs](https://ai.google.dev/gemini-api/docs)
3. Ensure your API key is valid and has video generation permissions

---

**Happy Video Generation! 🎬**
