from utils.logger import logger

from openai import OpenAI
from config import API_KEY, BASE_URL,model
import pandas as pd

class GPTHandler:
    def __init__(self, products_df):
        self.client = OpenAI(base_url=BASE_URL, api_key=API_KEY)
        self.products_df = products_df

    async def generate_response(self, user_message, previous_msg=""):
       # مدیریت پیام قبلی: فقط اگر متن معنی‌دار باشد ارسال می‌کنیم
        previous_msg_to_send = previous_msg if previous_msg and len(previous_msg.strip()) > 3 else ""

        # create prompt
        prompt = f"""
        شما یک دستیار فروشگاه هستید که به مشتریان کمک می‌کنید تا محصول مناسب پیدا کنند.

        پیام فعلی مشتری: "{user_message}"
        """

        if previous_msg_to_send:
            prompt += f"پیام قبلی مشتری (برای درک زمینه گفتگو، نیازی به پاسخ مستقیم نیست): \"{previous_msg_to_send}\"\n"

        prompt += f"""
        محصولات موجود (فقط نام، دسته‌بندی و قیمت): {self.products_df[['name','description','price']].to_dict(orient='records')}

        دستورالعمل‌ها:
        1. اگر مشتری درباره محصول سوال کرد، مناسب‌ترین محصول را پیشنهاد دهید.
        2. اگر مشتری سوال رایج پرسید، پاسخ کوتاه و مفید بدهید.
        3. پاسخ کوتاه، واضح، دوستانه و قابل فهم باشد.
        4. از تکرار پیام قبلی یا سلام‌های غیرضروری خودداری کنید.
        5. اگر مناسب باشد، می‌توانید لینک محصول یا اطلاعات کلیدی آن را اضافه کنید.
        """
        try:
            completion = self.client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=300
            )
            logger.info(f"GPT response generated successfully for user message: {user_message}")
            return completion.choices[0].message.content
        except Exception as e:
            logger.error(f"Error in GPT response: {e}", exc_info=True)
            return "❌ متاسفم، مشکلی در پاسخ‌دهی پیش آمده است."
