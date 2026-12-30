def calculate_shipping(weight, express=False):
    if weight <= 0:
        raise ValueError("Weight must be positive")
    charge = 2 * weight
    if express:
        charge *= 1.5
    if weight > 100:
        charge += 50
    return charge

def free_shipping_eligible(order_total):
    return order_total >= 1000
