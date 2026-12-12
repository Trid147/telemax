import os
import sys
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
SESSION_DIR = BASE_DIR / 'max_session'

TG_BOT_TOKEN = os.getenv('TG_BOT_TOKEN', '').strip()
TG_ADMIN_ID_RAW = os.getenv('TG_ADMIN_ID', '').strip()
HEADLESS = os.getenv('HEADLESS', 'true').lower() == 'true'
PROXY_URL = os.getenv('TELEGRAM_PROXY_URL', '')
PROXY_FILE_URL = os.getenv('TELEGRAM_PROXY_FILE_URL', '')

if not TG_BOT_TOKEN or not TG_ADMIN_ID_RAW.isdigit():
    print('[ERROR] no bot token or admin id written.')
    sys.exit(1)

TG_ADMIN_ID = int(TG_ADMIN_ID_RAW)