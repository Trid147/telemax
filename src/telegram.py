from telebot import asyncio_helper
from telebot.async_telebot import AsyncTeleBot
from src.config import TG_BOT_TOKEN, TG_ADMIN_ID, PROXY_URL, PROXY_FILE_URL

if PROXY_URL: asyncio_helper.API_URL = PROXY_URL
if PROXY_FILE_URL: asyncio_helper.FILE_URL = PROXY_FILE_URL

bot = AsyncTeleBot(TG_BOT_TOKEN, parse_mode='HTML')

def is_admin(message) -> bool:
    return message.chat.id == TG_ADMIN_ID

async def send_photo(photo: bytes, caption: str = ''):
    await bot.send_photo(TG_ADMIN_ID, photo=photo, caption=caption)

@bot.message_handler(commands=['start', 'status'])
async def cmd_status(message):
    if not is_admin(message):
        return
    await bot.send_message(TG_ADMIN_ID, 'TELEMAX online!')

async def notify_admin(text: str):
    await bot.send_message(TG_ADMIN_ID, text)