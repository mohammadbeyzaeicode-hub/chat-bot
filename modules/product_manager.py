from utils.logger import logger
import pandas as pd

class ProductManager:
    def __init__(self, csv_path):
        try:
            self.products_df = pd.read_csv(csv_path)
            logger.info(f"Products loaded from {csv_path}")
        except Exception as e:
            logger.error(f"Error loading products: {e}", exc_info=True)
            self.products_df = pd.DataFrame()  #  Prevent from crash

    def search(self, query):
        try:
            query_lower = query.lower()
            matched = self.products_df[
                self.products_df['name'].str.lower().str.contains(query_lower) |
                self.products_df['description'].str.lower().str.contains(query_lower)
            ]
            if matched.empty:
                return None
            response = "🔍 محصولات پیشنهادی:\n"
            for _, row in matched.iterrows():
                response += f"🛍 {row['name']} - {row['description']} - 💰 {row['price']} تومان\n"
            logger.info(f"Search for '{query}' returned {len(matched)} results")
            return response
        except Exception as e:
            logger.error(f"Error in search: {e}", exc_info=True)
            return "⚠️ خطایی در جستجو رخ داد."
