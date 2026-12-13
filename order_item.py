class OrderItem:
    def __init__(self, product, quantity, price):
        self.product = product
        self.quantity = quantity
        self.price = price

    def subtotal(self):
        return self.price * self.quantity

    def to_dictionary(self):
        return {
            "product_id": self.product.id,
            "name": self.product.name,
            "quantity": self.quantity,
            "price": self.price,
        }