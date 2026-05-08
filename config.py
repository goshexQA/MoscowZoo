import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

# PostgreSQL через DBeaver
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:ggoosshheexx123@localhost:5433/postgres")

CONTACT_EMAIL = "opeka@moscowzoo.ru"
CONTACT_PHONE = "+74951234567"