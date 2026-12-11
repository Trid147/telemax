#!/usr/bin/env python3
import asyncio
import sys
from telebot.asyncio_helper import ApiTelegramException
from src.telegram import bot, notify_admin
from src.browser import run_setup, start_watcher

async def main():
    if '--setup' in sys.argv:
        await run_setup()
        return

    print('[STABLE] Starting TELEMAX...')
    try:
        await notify_admin('<b>TELEMAX started!</b>\nListening to incomming messages...')
    except ApiTelegramException as e:
        print(f'[ERROR] Telegram api error: {e}')

    await asyncio.gather(start_watcher(), bot.infinity_polling())

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('[STABLE] Bot stopped.')