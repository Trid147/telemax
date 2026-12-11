import asyncio
from src.telegram import bot, notify_admin

async def main():
    print('[STABLE] Starting TELEMAX...')
    await notify_admin('TELEMAX started!')
    await bot.infinity_polling()

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('[STABLE] Bot stopped.')