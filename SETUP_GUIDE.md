# Veo 3.1 Image-to-Video Generator - Setup Guide

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up API Key

1. Get your Google Gemini API key from: https://aistudio.google.com/apikey
2. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```
3. Edit `.env` and add your API key:
   ```
   GOOGLE_API_KEY=your_actual_api_key_here
   ```

### 3. Run the Application

**Windows:**
```bash
python app.py
```

**Or use the batch file:**
```bash
run.bat
```

**Linux/Mac:**
```bash
python3 app.py
```

### 4. Open in Browser

Navigate to: http://localhost:5000

---

## How to Use

1. **Upload an Image**
   - Click the upload area or drag & drop
   - Supported formats: PNG, JPG, JPEG, GIF, WebP
   - Max size: 20MB
   - Recommended: 720p or higher resolution

2. **Write a Prompt**
   - Describe what should happen in the video
   - Be specific about:
     - Subject and action
     - Camera movement
     - Style and mood
     - Lighting and ambiance
   
   **Example prompts:**
   - "A woman walks confidently through a sunny garden, wearing a flowing red dress. The camera slowly zooms out to reveal the entire garden landscape. Cinematic, golden hour lighting, soft focus."
   - "The scene comes to life with gentle movement. Soft wind rustles through the trees. Natural lighting, peaceful atmosphere."

3. **Generate Video**
   - Click "Generate Video"
   - Wait for processing (typically 2-5 minutes)
   - Video will appear when ready

4. **Download**
   - Click the download button to save your video

---

## Testing the API

Run the test script to verify your setup:

```bash
python test_veo_simple.py
```

This will:
- Test text-to-video generation
- Test image-to-video generation (if test image exists)
- Save test videos to the project directory

---

## Troubleshooting

### "GOOGLE_API_KEY environment variable not set"
- Make sure you created the `.env` file
- Verify your API key is correctly pasted
- Restart the application after adding the key

### "Invalid API key"
- Check that your API key is active at https://aistudio.google.com/apikey
- Make sure there are no extra spaces in the `.env` file

### Video generation fails
- Check your internet connection
- Verify your API key has access to Veo 3.1
- Check the console/logs for specific error messages

### Port 5000 already in use
Edit `app.py` and change the port:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change to 5001 or any available port
```

---

## API Features Supported

✅ **Text-to-Video**: Generate videos from text prompts
✅ **Image-to-Video**: Animate images with AI
✅ **Custom Prompts**: Full control over video generation
✅ **Audio Generation**: Native audio with video
✅ **720p & 1080p**: High-quality output
✅ **Multiple Aspect Ratios**: 16:9 and 9:16

🚧 **Coming Soon:**
- Video extension (extend existing videos)
- Reference images (use multiple images as style guides)
- Video interpolation (first + last frame)
- Negative prompts
- Custom duration (4s, 6s, 8s)

---

## Configuration

Edit `config.py` to customize:

- **Model**: Switch between `veo-3.1-generate-preview` and `veo-3.1-fast-generate-preview`
- **Resolution**: Choose 720p or 1080p
- **Aspect Ratio**: 16:9 (landscape) or 9:16 (portrait)
- **Duration**: 4, 6, or 8 seconds
- **Timeouts**: Adjust polling intervals

---

## Project Structure

```
image-to-video-app/
├── app.py                 # Main Flask application
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── .env                   # API key (create this)
├── .env.example          # Example environment file
├── templates/
│   └── index.html        # Web interface
├── static/
│   ├── uploads/          # Uploaded images
│   └── videos/           # Generated videos
└── test_veo_simple.py    # API test script
```

---

## API Documentation

Full Veo 3.1 documentation:
https://ai.google.dev/gemini-api/docs/video

---

## Support

If you encounter issues:
1. Check the console output for error messages
2. Review `app_debug.log` for detailed logs
3. Verify your API key and internet connection
4. Make sure you're using Python 3.8+

---

## License

This project is for educational and development purposes.
