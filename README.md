#
pip install -r requirements.txt




shop_bot/
│
├── main.py
├── config.py
├── modules
│   ├── product_manager.py
│   ├── gpt_handler.py
│   └── telegram_bot.py
├── utils/
│   ├── logger.py
│   └── __init__.py
├── data/
│   └── products.csv
├── tests/
│   ├── test_gpt_handler.py
│   └── test_product_manager.py
├── requirements.txt
├── .env
└── .gitignore
