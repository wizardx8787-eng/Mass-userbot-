from pyrogram import Client, filters
from pyrogram.types import Message
import random
from config import WELCOME_MESSAGES, ENABLE_WELCOME

def register_welcome_handler(app: Client):
    """Register welcome message handler"""
    
    @app.on_chat_member_updated(filters.incoming)
    async def on_new_member(client: Client, member):
        """Send welcome message when new member joins"""
        
        if not ENABLE_WELCOME:
            return
        
        # Check if it's a new member (not leaving)
        if member.new_chat_member and not member.old_chat_member:
            user = member.new_chat_member.user
            
            # Generate welcome message
            welcome_text = random.choice(WELCOME_MESSAGES).format(
                user=user.first_name,
                chat=member.chat.title or "this group"
            )
            
            try:
                await client.send_message(
                    member.chat.id,
                    welcome_text,
                    reply_to_message_id=member.id
                )
            except Exception as e:
                print(f"Error sending welcome message: {e}")
