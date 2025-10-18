# Quick Start Guide

## 5-Minute Setup

### Step 1: Get Your API Key
1. Go to [Google AI Studio](https://aistudio.google.com/apikey)
2. Click "Create API key"
3. Copy the key

### Step 2: Set Up Environment
1. Open PowerShell in the project directory
2. Create `.env` file:
   ```powershell
   copy .env.example .env
   ```
3. Edit `.env` and paste your API key:
   ```
   GOOGLE_API_KEY=your_key_here
   ```

### Step 3: Install Dependencies
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Step 4: Run the App
```powershell
python app.py
```

### Step 5: Open Browser
Go to `http://localhost:5000`

---

## Using the App

1. **Upload Image**: Click or drag an image (PNG, JPG, GIF, WebP)
2. **Write Prompt**: Describe what the video should show
3. **Generate**: Click "Generate Video"
4. **Download**: Once ready, download your video

---

## Example Workflow

**Prompt**: "A beautiful sunset over the ocean, waves gently rolling in, warm golden orange and pink colors, cinematic, 24fps"

Expected result: An 8-second video of a sunset with ocean waves

---

## API Key Tips

- Keep your API key private
- Never commit `.env` to git
- Each video generation has a cost (check pricing)
- Free tier has rate limits

---

## Common Issues

| Issue | Solution |
|-------|----------|
| `GOOGLE_API_KEY not set` | Create `.env` file with your key |
| `Module not found` | Run `pip install -r requirements.txt` |
| `Port 5000 already in use` | Change port in `app.py` or kill existing process |
| `Video generation fails` | Check if API key is valid and has credits |

---

For full documentation, see `README.md`
