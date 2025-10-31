import pytest
from modules.gpt_handler import GPTHandler
import pandas as pd

class MockClient:
    """GPT Simple Response Simulation"""
    def chat(self):
        return self

    def completions(self):
        return self

    def create(self, **kwargs):
        class Choice:
            def __init__(self):
                self.message = type("msg", (), {"content": "✅ پاسخ آزمایشی GPT"})()
        return type("resp", (), {"choices": [Choice()]})()

@pytest.fixture
def gpt_handler():
    products_df = pd.DataFrame([{"name": "کفش اسپرت", "description": "راحت","price":12000}])
    handler = GPTHandler(products_df)
    handler.client = MockClient()  # Insted of real Client
    return handler

@pytest.mark.asyncio
async def test_gpt_response(gpt_handler):
    response = await gpt_handler.generate_response("کفش", "سلام")
    assert "✅ پاسخ آزمایشی" in response
