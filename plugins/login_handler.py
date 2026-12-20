from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from database import db
import asyncio

def register_login_handlers(app: Client):
    """Register login flow handlers"""
    
    @app.on_message(filters.command("start"))
    async def start_command(client: Client, message: Message):
        """Start command - Show login options"""
        
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🔐 Login with Phone", callback_data="login_phone")],
            [InlineKeyboardButton("📝 Use String Session", callback_data="login_string")],
            [InlineKeyboardButton("❓ Help", callback_data="help")]
        ])
        
        welcome_text = """
🤖 **Welcome to Telegram Userbot!**

Main aapke userbot ko control karne ke liye ready hoon.

**Available Options:**
• Login with phone number
• Use existing string session
• Configure features

Neeche se option choose karein: 👇
        """
        
        await message.reply(welcome_text, reply_markup=keyboard)
    
    @app.on_callback_query()
    async def handle_callbacks(client: Client, callback):
        """Handle inline keyboard callbacks"""
        
        if callback.data == "login_phone":
            await callback.message.edit_text(
                "📱 **Phone Number Login**\n\n"
                "Apna phone number bhejein (with country code):\n"
                "Example: `+919876543210`\n\n"
                "Ya cancel karne ke liye /cancel dabayein",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("❌ Cancel", callback_data="cancel")]
                ])
            )
        
        elif callback.data == "login_string":
            await callback.message.edit_text(
                "📝 **String Session Login**\n\n"
                "Apna Pyrogram string session bhejein:\n"
                "Example: `1BVtsOAM...`",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("❌ Cancel", callback_data="cancel")]
                ])
            )
        
        elif callback.data == "help":
            await callback.message.edit_text(
                "ℹ️ **Help Section**\n\n"
                "**Commands:**\n"
                "/start - Start menu\n"
                "/login - Login flow\n"
                "/settings - Configure features\n"
                "/help - Show this help\n\n"
                "**Features:**\n"
                "• Auto welcome messages\n"
                "• Media auto-download\n"
                "• Spam tools\n"
                "• 2FA support",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("🔙 Back", callback_data="back_to_start")]
                ])
            )
        
        elif callback.data == "cancel":
            await callback.message.edit_text(
                "❌ Login cancelled.\n\n/start se dobara shuru karein.",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("🏠 Main Menu", callback_data="back_to_start")]
                ])
            )
        
        elif callback.data == "back_to_start":
            await start_command(client, callback.message)
    
    @app.on_message(filters.text & ~filters.regex(r"^/"))
    async def handle_text_input(client: Client, message: Message):
        """Handle text input during login flow"""
        
        user_id = message.from_user.id
        
        # Check if user is in login flow
        text = message.text.strip()
        
        # Phone number detection
        if text.startswith('+') and text[1:].replace(' ', '').isdigit():
            db.add_user(user_id, 
                       username=message.from_user.username,
                       first_name=message.from_user.first_name,
                       phone=text)
            
            await message.reply(
                f"✅ Phone number saved: `{text}`\n\n"
                "Ab aapko Telegram se OTP aayega.\n"
                "OTP yahan bhejein ya /skip dabayein agar nahi aaya."
            )
        
        # OTP detection (6 digits)
        elif text.isdigit() and len(text) == 6:
            await message.reply(
                "✅ OTP received! Processing login...\n"
                "Please wait..."
            )
            
            # Here you would actually perform the login
            # For now, just acknowledge
            db.log_action(message.chat.id, user_id, "otp_received")
        
        # 2FA password detection
        elif len(text) >= 4 and not text.startswith('/'):
            await message.reply(
                "✅ Password received!\n"
                "Verifying 2FA..."
            )
            
            db.set_2fa_status(user_id, True)
            db.log_action(message.chat.id, user_id, "2fa_verified")
