import asyncio
import time
from telebot import asyncio_helper
from telebot.async_telebot import AsyncTeleBot
from src.config import TG_BOT_TOKEN, TG_ADMIN_ID, PROXY_URL, PROXY_FILE_URL, SOCKS_PROXY

if PROXY_URL: asyncio_helper.API_URL = PROXY_URL
if PROXY_FILE_URL: asyncio_helper.FILE_URL = PROXY_FILE_URL
if SOCKS_PROXY: asyncio_helper.proxy = SOCKS_PROXY

bot = AsyncTeleBot(TG_BOT_TOKEN, parse_mode='HTML')

def is_admin(message) -> bool:
    return message.chat.id == TG_ADMIN_ID

async def send_photo(photo: bytes, caption: str = ''):
    await bot.send_photo(TG_ADMIN_ID, photo=photo, caption=caption)

async def poll_commands(get_screenshot):
    offset = 0
    last_update_id = 0
    while True:
        try:
            updates = await bot.get_updates(offset=offset, timeout=20, allowed_updates=['message'])
            for update in updates:
                offset = update.update_id + 1
                if update.update_id <= last_update_id:
                    continue
                last_update_id = update.update_id

                message = update.message
                if not message or message.chat.id != TG_ADMIN_ID or (time.time() - message.date > 30):
                    continue

                if message.text == '/status':
                    await notify_admin('<b>TELEMAX online!</b>')
                elif message.text == '/screen':
                    image = await get_screenshot()
                    if image:
                        await send_photo(image, caption='Current browser screen')
                    else:
                        await notify_admin('Browser page is not ready yet.')
        except Exception as e:
            print(f'[ERROR] {e}')
            await asyncio.sleep(5)

async def notify_admin(text: str):
    await bot.send_message(TG_ADMIN_ID, text)