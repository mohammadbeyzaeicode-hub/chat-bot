import pytest
from modules.product_manager import ProductManager
import pandas as pd

@pytest.fixture
def sample_products(tmp_path):
    # Create Temporary Data for test
    data = [
        {"name": "کفش اسپرت", "description": "سبک و راحت", "price": 450000},
        {"name": "شلوار جین", "description": "کلاسیک و بادوام", "price": 400000}
    ]
    file_path = tmp_path / "products.csv"
    pd.DataFrame(data).to_csv(file_path, index=False)
    return str(file_path)

def test_load_products(sample_products):
    manager = ProductManager(sample_products)
    assert not manager.products_df.empty
    assert len(manager.products_df) == 2

def test_search_found(sample_products):
    manager = ProductManager(sample_products)
    result = manager.search("کفش")
    assert "کفش اسپرت" in result

def test_search_not_found(sample_products):
    manager = ProductManager(sample_products)
    result = manager.search("کلاه")
    assert result is None
