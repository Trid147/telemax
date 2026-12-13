#!/usr/bin/env python3
import asyncio
from telebot.asyncio_helper import ApiTelegramException
from src.telegram import poll_commands, notify_admin
from src.browser import start_watcher, get_screenshot

async def main():
    print('[STABLE] Starting TELEMAX...')
    try:
        await notify_admin('<b>TELEMAX started!</b>\nListening to incomming messages...')
    except ApiTelegramException as e:
        print(f'[ERROR] Telegram api error: {e}')

    await asyncio.gather(start_watcher(), poll_commands(get_screenshot))

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('\n[STABLE] Bot stopped.')