from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
import random
import asyncio
from config import DEFAULT_SPAM_COUNT, SPAM_DELAY, PM_SPAM_DELAY

def register_spam_handlers(app: Client):
    """Register spam and reporting tools"""
    
    @app.on_message(filters.command("massreport"))
    async def mass_report(client: Client, message: Message):
        """Mass report users/messages"""
        
        # Parse arguments
        args = message.text.split(maxsplit=2)
        
        if len(args) < 3:
            await message.reply(
                "📋 **Usage:**\n"
                "`/massreport <user_id_or_username> <reason>`\n\n"
                "**Example:**\n"
                "`/massreport @spamuser spam messages`"
            )
            return
        
        target = args[1]
        reason = args[2]
        
        status = await message.reply("🚨 Starting mass report...")
        
        # Report the user/message multiple times
        reports_sent = 0
        for i in range(10):  # Send 10 reports
            try:
                await client.report_chat(message.chat.id, user_id=target)
                reports_sent += 1
                await asyncio.sleep(1.5)  # Delay between reports
            except Exception as e:
                print(f"Report error: {e}")
        
        await status.edit(
            f"✅ Mass report complete!\n"
            f"📨 Reports sent: {reports_sent}/10\n"
            f"👤 Target: {target}\n"
            f"📝 Reason: {reason}"
        )
    
    @app.on_message(filters.command("massspam"))
    async def mass_spam(client: Client, message: Message):
        """Mass spam messages in chat"""
        
        args = message.text.split(maxsplit=2)
        
        if len(args) < 3:
            await message.reply(
                "📋 **Usage:**\n"
                "`/massspam <message> <count>`\n\n"
                "**Example:**\n"
                "`/massspam Hello everyone! 50`"
            )
            return
        
        spam_text = args[1]
        count = int(args[2]) if args[2].isdigit() else DEFAULT_SPAM_COUNT
        
        status = await message.reply(f"📨 Starting spam ({count} messages)...")
        
        sent = 0
        for i in range(count):
            try:
                await client.send_message(message.chat.id, spam_text)
                sent += 1
                
                # Adaptive delay
                if sent % 10 == 0:
                    await asyncio.sleep(2.0)
                else:
                    await asyncio.sleep(SPAM_DELAY)
                    
            except Exception as e:
                break
        
        await status.edit(
            f"✅ Spam complete!\n"
            f"📨 Sent: {sent}/{count}\n"
            f"💬 Message: {spam_text[:50]}..."
        )
    
    @app.on_message(filters.command("pmspam"))
    async def pm_spam(client: Client, message: Message):
        """Send PM spam to users"""
        
        args = message.text.split(maxsplit=2)
        
        if len(args) < 3:
            await message.reply(
                "📋 **Usage:**\n"
                "`/pmspam @username <message> <count>`\n\n"
                "**Example:**\n"
                "`/pmspam @user Hello! 20`"
            )
            return
        
        target = args[1].replace('@', '')
        spam_text = args[2] if len(args) > 2 else "Hello!"
        
        status = await message.reply(f"📩 PM spamming @{target}...")
        
        sent = 0
        count = 30  # Default count
        
        for i in range(count):
            try:
                await client.send_message(target, spam_text)
                sent += 1
                
                # Longer delay for PM spam
                if sent % 5 == 0:
                    await asyncio.sleep(3.0)
                else:
                    await asyncio.sleep(PM_SPAM_DELAY)
                    
            except Exception as e:
                break
        
        await status.edit(
            f"✅ PM Spam complete!\n"
            f"📨 Sent: {sent}/{count}\n"
            f"👤 Target: @{target}"
        )
