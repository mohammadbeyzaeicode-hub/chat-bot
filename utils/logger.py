import logging
from datetime import datetime
import os


if not os.path.exists("logs"):
    os.makedirs("logs")

# log path
log_file = f"logs/bot_{datetime.now().strftime('%Y-%m-%d')}.log"

# logger seting
logging.basicConfig(
    level=logging.INFO,  # سطوح: DEBUG, INFO, WARNING, ERROR, CRITICAL
    format="%(asctime)s [%(levelname)s] - %(message)s",
    handlers=[
        logging.FileHandler(log_file, encoding='utf-8'),
        logging.StreamHandler()  #print console
    ]
)

logger = logging.getLogger("shop_bot")
