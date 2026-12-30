from .shipping import calculate_shipping

def test_standard_shipping():
    assert calculate_shipping(12) == 24

def test_express_shipping():
    assert calculate_shipping(12, express=True) == 36
