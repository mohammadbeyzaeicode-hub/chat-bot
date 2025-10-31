from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters
from utils.logger import logger
from modules.product_manager import ProductManager
from modules.gpt_handler import GPTHandler
from config import TELEGRAM_BOT_TOKEN, PRODUCTS_FILE

product_manager = ProductManager(PRODUCTS_FILE)
gpt_handler = GPTHandler(product_manager.products_df)
user_previous_messages = {}

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:    
        user_id = update.message.from_user.id
        user_message = update.message.text.strip()
        logger.info(f"Message received from {user_id}: {user_message}")
        
        if not user_message:
            await update.message.reply_text("⚠️ لطفاً یک پیام معتبر وارد کنید.")
            return

        previous_msg = user_previous_messages.get(user_id, "")
        product_response = product_manager.search(user_message)

        if not product_response:
            gpt_response = await gpt_handler.generate_response(user_message, previous_msg)
            await update.message.reply_text(gpt_response)
        else:
            await update.message.reply_text(product_response)

        user_previous_messages[user_id] = user_message
    except Exception as e:
        logger.error(f"Error handling message: {e}", exc_info=True)
        await update.message.reply_text("⚠️ مشکلی در پردازش پیام شما رخ داد.")

def run_bot():
    try:
        app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
        app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
        # print("🤖 Bot is running...")

        logger.info("🤖 Bot is running...")
        app.run_polling()
    except Exception as e:
        logger.critical(f"Fatal error in bot: {e}", exc_info=True)
