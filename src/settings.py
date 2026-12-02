import os
from pathlib import Path

from dotenv import load_dotenv

VERSION = '26.1202.1516'

BASE_DIR = Path(__file__).resolve().parent.parent

dotenv_path = BASE_DIR / '.env'
if dotenv_path.exists():
    load_dotenv(dotenv_path)

ENVIRONMENTS = ('development', 'testing', 'production')
ENVIRONMENT = os.getenv('ENVIRONMENT')
if ENVIRONMENT not in ENVIRONMENTS:
    raise ValueError(f'Invalid ENVIRONMENT: {ENVIRONMENT}')

# LOG_FILE = BASE_DIR / 'logs/priestess.log'
LOG_DIR = Path(os.getenv('LOG_DIR', default=str(BASE_DIR / 'logs')))

LLM_MODEL = os.environ.get('MODEL', 'deepseek-flash')
LLM_URL = os.environ.get('API_BASE_URL')
LLM_KEY = os.environ.get('API_KEY')
