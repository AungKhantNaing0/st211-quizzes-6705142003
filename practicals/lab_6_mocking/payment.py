class PaymentGateway:
    def charge(self, amount):
        raise NotImplementedError("External payment service is not configured")

class OrderProcessor:
    def __init__(self, gateway):
        self.gateway = gateway

    def process(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        receipt = self.gateway.charge(amount)
        return f"Order processed: {receipt}"

def charge_with_retry(gateway, amount, max_attempts=3):
    if max_attempts < 1:
        raise ValueError("At least one attempt is required")
    for attempt in range(1, max_attempts + 1):
        try:
            return gateway.charge(amount)
        except ConnectionError:
            if attempt == max_attempts:
                raise
