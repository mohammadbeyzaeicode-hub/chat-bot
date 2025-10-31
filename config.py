from dotenv import load_dotenv
import os


load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = os.getenv("BASE_URL")
model=os.getenv("model")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
PRODUCTS_FILE = os.getenv("PRODUCTS_FILE", "data/products.csv")

if not API_KEY or not TELEGRAM_BOT_TOKEN:
    raise ValueError("❌ لطفاً API_KEY و TELEGRAM_BOT_TOKEN را در فایل .env تنظیم کنید.")
