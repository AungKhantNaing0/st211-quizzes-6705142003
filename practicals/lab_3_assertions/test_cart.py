import pytest
from .shopping_cart import ShoppingCart

class TestShoppingCart:
    def test_cart_initially_empty(self):
        cart = ShoppingCart()
        assert cart.count() == 0
        assert cart.total() == 0

    @pytest.mark.smoke
    def test_adding_an_item(self):
        cart = ShoppingCart()
        cart.add("Notebook", 45)
        assert cart.count() == 1

    @pytest.mark.regression
    def test_total_includes_every_item(self):
        cart = ShoppingCart()
        cart.add("Notebook", 45)
        cart.add("Pencil", 12)
        cart.add("Ruler", 18)
        assert cart.total() == 75

    @pytest.mark.slow
    def test_cart_with_many_items(self):
        cart = ShoppingCart()
        for index in range(100):
            cart.add(f"Item {index}", 2)
        assert cart.count() == 100
        assert cart.total() == 200

    @pytest.mark.smoke
    def test_decimal_prices(self):
        cart = ShoppingCart()
        cart.add("A", 0.1)
        cart.add("B", 0.2)
        assert cart.total() == pytest.approx(0.3)
