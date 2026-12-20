import os
from dotenv import load_dotenv

load_dotenv()

# Telegram API Credentials (Aap apna use karein)
API_ID = int(os.getenv('API_ID', '0'))
API_HASH = os.getenv('API_HASH', '')

# Bot Configuration
BOT_TOKEN = os.getenv('BOT_TOKEN', '')  # Optional: If using bot for control
STRING_SESSION = os.getenv('STRING_SESSION', '')  # Pre-generated session

# Database
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///userbot.db')

# Welcome Message Settings
WELCOME_MESSAGES = [
    "🎉 Welcome {user} to {chat}! Glad you're here!",
    "✨ Hey {user}, welcome to {chat}! Feel free to introduce yourself.",
    "👋 Hi {user}! Welcome to our community. Enjoy your stay!",
    "🌟 Welcome {user}! Great to have you in {chat}.",
]

# Feature Toggles
ENABLE_WELCOME = True
ENABLE_AUTO_SPAM = True
ENABLE_MEDIA_SAVER = True
ENABLE_2FA_SUPPORT = True

# Spam Settings
DEFAULT_SPAM_COUNT = 50
SPAM_DELAY = 0.3
PM_SPAM_DELAY = 1.0

# Media Settings
AUTO_DOWNLOAD_PHOTOS = True
AUTO_DOWNLOAD_VIDEOS = True
SAVE_LOCATION = './downloads'
