from pyrogram import Client, filters
from pyrogram.types import Message
import os
from config import SAVE_LOCATION, AUTO_DOWNLOAD_PHOTOS, AUTO_DOWNLOAD_VIDEOS

def register_media_handlers(app: Client):
    """Register media save handlers"""
    
    # Create download directory if not exists
    os.makedirs(SAVE_LOCATION, exist_ok=True)
    
    @app.on_message(filters.photo | filters.video | filters.document)
    async def auto_download_media(client: Client, message: Message):
        """Auto-download photos and videos"""
        
        user_id = message.from_user.id
        
        # Check if it's a photo
        if message.photo and AUTO_DOWNLOAD_PHOTOS:
            try:
                # Download to local storage
                file_path = await message.download(
                    file_name=os.path.join(SAVE_LOCATION, f"photo_{user_id}_{message.id}.jpg")
                )
                
                # Send confirmation
                await message.reply_photo(
                    photo=file_path,
                    caption=f"✅ Photo saved!\n📸 From: {message.from_user.first_name}\n💾 Saved to: `{file_path}`"
                )
            except Exception as e:
                print(f"Error downloading photo: {e}")
        
        # Check if it's a video
        elif message.video and AUTO_DOWNLOAD_VIDEOS:
            try:
                file_path = await message.download(
                    file_name=os.path.join(SAVE_LOCATION, f"video_{user_id}_{message.id}.mp4")
                )
                
                await message.reply_video(
                    video=file_path,
                    caption=f"✅ Video saved!\n🎥 From: {message.from_user.first_name}\n💾 Saved to: `{file_path}`"
                )
            except Exception as e:
                print(f"Error downloading video: {e}")
    
    @app.on_message(filters.command("saveall"))
    async def save_all_media(client: Client, message: Message):
        """Save all recent media from chat"""
        
        status = await message.reply("📥 Scanning for media...")
        
        downloaded = 0
        
        # Iterate through recent messages
        async for msg in client.get_chat_history(message.chat.id, limit=50):
            if msg.photo or msg.video:
                try:
                    ext = 'jpg' if msg.photo else 'mp4'
                    file_path = await msg.download(
                        file_name=os.path.join(
                            SAVE_LOCATION, 
                            f"chat_{message.chat.id}_{msg.id}.{ext}"
                        )
                    )
                    downloaded += 1
                    
                    # Small delay to avoid rate limits
                    import asyncio
                    await asyncio.sleep(0.5)
                    
                except Exception as e:
                    print(f"Error downloading: {e}")
        
        await status.edit(
            f"✅ Download complete!\n"
            f"📊 Total files: {downloaded}\n"
            f"📁 Location: `{SAVE_LOCATION}`"
        )
