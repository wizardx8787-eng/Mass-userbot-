from pyrogram import Client
from config import API_ID, API_HASH, BOT_TOKEN, STRING_SESSION
from database import db
from plugins.welcome import register_welcome_handler
from plugins.login_handler import register_login_handlers
from plugins.media_saver import register_media_handlers
from plugins.spam_tools import register_spam_handlers

# Initialize bot
app = Client(
    "userbot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN if BOT_TOKEN else None,
    session_string=STRING_SESSION if STRING_SESSION else None
)

# Register all handlers
register_welcome_handler(app)
register_login_handlers(app)
register_media_handlers(app)
register_spam_handlers(app)

if __name__ == "__main__":
    print("🚀 Starting Telegram Userbot...")
    print("📱 API ID:", API_ID)
    print("🔑 API Hash:", API_HASH[:10] + "...")
    
    # Start the bot
    app.run()
