from order_item import OrderItem
from transaction import Transaction

class Order(Transaction):
    def __init__(self, order_id, customer, date=None):
        super().__init__(order_id, date)
        self.customer = customer
        self.items = []
        customer.orders.append(self)

    def add_item(self, product, quantity):
        if quantity <= 0:
            raise ValueError("Invalid quantity")
        if quantity > product.stock:
            raise ValueError("Not enough stock")
        product.stock -= quantity
        self.items.append(OrderItem(product, quantity, product.price))

    def total(self):
        return sum(item.subtotal() for item in self.items)

    def to_dictionary(self):
        return {
            "id": self.id,
            "date": self.date,
            "customer_id": self.customer.id,
            "items": [item.to_dictionary() for item in self.items],
        }