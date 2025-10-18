"""
Configuration settings for Image to Video Generator
Customize these settings to suit your needs
"""

# Flask Configuration
FLASK_DEBUG = True
FLASK_HOST = '0.0.0.0'
FLASK_PORT = 5000
FLASK_ENV = 'development'

# File Upload Configuration
MAX_CONTENT_LENGTH = 20 * 1024 * 1024  # 20MB max file size
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
UPLOAD_FOLDER = 'static/uploads'
VIDEO_FOLDER = 'static/videos'

# Google Veo API Configuration
VEO_MODEL = 'veo-3.1-generate-preview'  # or 'veo-3.1-fast-generate-preview' for faster generation
RESOLUTION = '720p'  # '720p' or '1080p' (1080p only supports 8s duration)
DURATION_SECONDS = '8'  # '4', '6', or '8'
ASPECT_RATIO = '16:9'  # '16:9' (default) or '9:16' (portrait)

# Generation Configuration
VIDEO_GENERATION_TIMEOUT = 360  # Maximum polling iterations (360 * 10sec = 60 minutes)
POLLING_INTERVAL = 10  # Seconds between status checks (API recommends 10+)
FRONTEND_POLL_INTERVAL = 5  # Seconds between frontend status polls

# Prompt Configuration
MIN_PROMPT_LENGTH = 10  # Minimum characters for prompt
MAX_PROMPT_LENGTH = 1024  # Maximum characters for prompt

# Security
ENABLE_RATE_LIMITING = False  # Set to True for production
RATE_LIMIT_REQUESTS = 100  # Requests per hour
RATE_LIMIT_WINDOW = 3600  # Time window in seconds

# Logging
LOG_LEVEL = 'INFO'  # DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_FILE = 'app.log'
LOG_TO_FILE = False  # Set to True to log to file

# CORS Configuration (if needed for frontend hosting)
CORS_ALLOWED_ORIGINS = ['http://localhost:5000', 'http://localhost:3000']

# Video Cleanup (optional)
CLEANUP_OLD_VIDEOS = False  # Set to True to auto-delete videos after X days
CLEANUP_DAYS = 7  # Delete videos older than 7 days

# Development vs Production
PRODUCTION = False

if PRODUCTION:
    FLASK_DEBUG = False
    LOG_LEVEL = 'WARNING'
    ENABLE_RATE_LIMITING = True
    CLEANUP_OLD_VIDEOS = True
