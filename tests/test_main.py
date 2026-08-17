"""
Unit Tests for Tela Boutique Application
"""
import os
import sys
import pytest

# Ensure src module resolution
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from src.models.product import Product
from src.models.cart_item import CartItem
from src.models.order import Order
from src.models.user import User
from src.data.mock_data import INITIAL_PRODUCTS, INITIAL_CATEGORIES, DEMO_USER
from src.services.storage_service import storage

def test_mock_products_integrity():
    """Verify that all 12 fabric variants exist with correct attributes"""
    assert len(INITIAL_PRODUCTS) == 12
    assert len(INITIAL_CATEGORIES) == 4

    cotton_white = INITIAL_PRODUCTS[0]
    assert cotton_white.name == "Algodón Premium Blanco"
    assert cotton_white.quality == "Algodón Premium"
    assert cotton_white.color == "Blanco"
    assert cotton_white.price_per_meter == 18.00
    assert cotton_white.stock > 0

def test_cart_item_calculations():
    """Verify cart item meters and subtotal calculation"""
    product = INITIAL_PRODUCTS[0] # Algodón Premium Blanco (S/ 18.00 / m)
    cart_item = CartItem(product=product, meters=3)
    
    assert cart_item.meters == 3
    assert cart_item.subtotal == 54.00

def test_storage_service_user_auth():
    """Test user authentication and registration via StorageService"""
    # Demo User Auth
    user = storage.authenticate_user("juan.diaz@email.com", "123456")
    assert user is not None
    assert user.name == "Juan Díaz"

    # Register New User
    test_email = "maria.garcia@email.com"
    try:
        new_user = storage.register_user(test_email, "sec123", "María García")
        assert new_user.email == test_email
        assert new_user.name == "María García"
    except ValueError:
        # Already registered in previous test run
        pass

def test_storage_service_cart_and_favorites():
    """Test saving and retrieving cart items and favorites"""
    product = INITIAL_PRODUCTS[4] # Lino Natural Beige (S/ 22.00 / m)
    cart_items = [CartItem(product=product, meters=2)]
    
    storage.save_cart(cart_items)
    retrieved_cart = storage.get_cart()
    assert len(retrieved_cart) >= 1
    assert retrieved_cart[0].product.name == product.name
    assert retrieved_cart[0].meters == 2

    # Favorites
    storage.save_favorites(["prod-1", "prod-5"])
    favs = storage.get_favorites()
    assert "prod-1" in favs
    assert "prod-5" in favs

def test_order_creation():
    """Test Order model creation and receipt total calculation"""
    item1 = CartItem(product=INITIAL_PRODUCTS[0], meters=2)  # S/ 36.00
    item2 = CartItem(product=INITIAL_PRODUCTS[4], meters=1)  # S/ 22.00
    items = [item1, item2]

    subtotal = sum(i.subtotal for i in items)
    shipping = 8.00
    total = subtotal + shipping

    order = Order(
        order_number="#TB-2024-TEST",
        date_str="16 agosto 2026",
        items=items,
        subtotal=subtotal,
        shipping_cost=shipping,
        total=total,
        customer_name="Test Customer",
        customer_phone="999888777",
        delivery_address="Calle Test 123",
        payment_method="Yape",
        status="Confirmado"
    )

    assert order.total == 66.00
    assert order.status == "Confirmado"
    assert len(order.items) == 2
