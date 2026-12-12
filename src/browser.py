import asyncio
import re
from playwright.async_api import async_playwright
from src.config import SESSION_DIR
from src.telegram import notify_admin, send_photo

MAX_URL = 'https://web.max.ru'

DOM_OBSERVER = """
() => {
    let last = "";
    new MutationObserver((mutations) => {
        for (const m of mutations) {
            for (const node of m.addedNodes) {
                if (node.nodeType === 1) {
                    const text = (node.innerText || "").trim();
                    if (text && text.length > 5 && text !== last) {
                        last = text;
                        window.onDomText(text);
                    }
                }
            }
        }
    }).observe(document.body, { childList: true, subtree: true });
}
"""

async def start_watcher():
    '''background monitoring of web max'''
    async with async_playwright() as p:
        # --no-sandbox and --disable-dev-shm-usage flags made for valid container work
        context = await p.chromium.launch_persistent_context(user_data_dir=str(SESSION_DIR), headless=True,
         viewport={'width': 1280, 'height': 800}, args=['--no-sandbox', '--disable-dev-shm-usage'])
        page = context.pages[0] if context.pages else await context.new_page()
        print(f'[STABLE] Opening {MAX_URL} in the background...')
        await page.goto(MAX_URL)

        try:
            await page.wait_for_selector('input, textarea, [contenteditable="true"]', timeout=7500)
            print('[SUCCESS] Session saved!')
        except Exception:
            print('[ERROR] Session not found or expired. Sending QR code...')
            await asyncio.sleep(5)
            screenshot = await page.screenshot()
            await send_photo(screenshot, caption='<b>Scan the QR code to connect the bot:</b>')
            await page.wait_for_selector('input, textarea, [contenteditable="true"]', timeout=120000)
            print('[SUCCESS] Session active!')
            await notify_admin(f'<b>Session activated!</b>')

        async def handle_dom(text: str):
            print(f'[DOM] {repr(text[:200])}')
            low = text.lower()
            if len(low) > 500: return
            formatted = re.sub(r'\b\d{6}\b', r'<code>\g<0></code>', text)
            if ('код' in low and 'никому' in low) or ('code' in low and 'no one' in low):
                print('[SUCCESS] Code detected in DOM! Sending to Telegram...')
                await notify_admin(f'<b>Code from MAX:</b>\n{formatted[:3500]}')
            elif ('новый вход' in low and 'это были не вы' in low) or ('new sign-in' in low and "that wasn't you" in low):
                print('[SUCCESS] Security message detected in DOM! Sending to Telegram...')
                await notify_admin(f'<b>Security message from MAX:</b>\n{formatted[:3500]}')

        await page.expose_function('onDomText', handle_dom)

        await page.evaluate(DOM_OBSERVER)
        print('[STABLE] DOM observer and WS listener active.')

        await asyncio.Event().wait()
