import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

# Gmail Settings
SENDER_EMAIL = os.getenv("SENDER_EMAIL", "your-email@gmail.com")
APP_PASSWORD = os.getenv("APP_PASSWORD", "your-app-password")
# Hỗ trợ danh sách email cách nhau bởi dấu phẩy
RECIPIENT_EMAIL_RAW = os.getenv("RECIPIENT_EMAIL", "Tminhtam555@gmail.com")
RECIPIENT_EMAILS = [e.strip() for e in RECIPIENT_EMAIL_RAW.split(",") if e.strip()]

# AI Settings
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "your-gemini-api-key")

# Scraper Settings
CAFEF_LIMIT = 10
GLOBAL_NEWS_LIMIT = 5
