class OrderItem:
    def __init__(self, product_id, product, quantity, price):
        self.product_id = product_id
        self.product = product
        self.quantity = quantity
        self.price = price

    def subtotal(self):
        return self.price * self.quantity

    def to_dictionary(self):
        return {
            "product_id": self.product_id,
            "name" : self.name, 
            "quantity": self.quantity, 
            "price" : self.price
        }

    