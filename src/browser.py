import asyncio
from playwright.async_api import async_playwright
from src.config import SESSION_DIR, HEADLESS
from src.telegram import notify_admin

async def run_setup():
    '''opens visible browser for log into MAX'''
    print('=== SESSION SETTING MODE ===')
    print('1. Log into MAX account in the open window.')
    print('2. Wait for full loading of chats.')
    print('3. Just close the browser windows - session will be saved in the "max_session" folder.')

    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(user_data_dir=str(SESSION_DIR), headless=False, viewport={'width': 1280, 'height': 800})
        page = context.pages[0] if context.pages else await context.new_page()
        await page.goto('https://web.max.ru')

        await page.wait_for_event('close', timeout=0)
        await context.close()
        print('[SUCCESS] Session saved!')

async def start_watcher():
    '''background monitoring of web max'''
    if not SESSION_DIR.exists():
        print('[ERROR] max_session folder not found. You should firstly run: python main.py --setup')
        return

    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(user_data_dir=str(SESSION_DIR), headless=HEADLESS, viewport={'width': 1280, 'height': 800})
        page = context.pages[0] if context.pages else await context.new_page()

        def on_websocket(ws):
            print(f'[WS] Socket connected: {ws.url}')

            def on_frame_received(payload):
                if not isinstance(payload, str) or len(payload) < 15:
                    return

                print(f'[WS] {payload[:300]}')

                low = payload.lower()
                if any(word in low for word in ('код', 'verification', 'потвержд', 'пароль')):
                    message = f'<b>A packet with a code was caught: </b>\n<code>{payload[:3500]}</code>'
                    asyncio.create_task(notify_admin(message))

            ws.on('framereceived', on_frame_received)

        page.on('websocket', on_websocket)

        print('[STABLE] Open web.max.ru in the background...')
        await page.goto('https://web.max.ru', wait_until='domcontentloaded')

        await asyncio.Event().wait() 