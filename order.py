from order_item import OrderItem
from transaction import Transaction

class Order(Transaction):

    def __init__(self, order_id, customer, transaction_time):
        super().__init__(order_id, transaction_time)
        self.customer = customer
        self.items = []
        customer.orders.append(self)

    def add_item(self, product, quantity):
        if quantity < 0:
            raise ValueError("Invalid quantity")
        else:
            product.stock = product.stock - quantity
            self.items.append(OrderItem(product,quantity))

    def total(self):
        total = 0
        for item in self.items:
            total += item.subtotal()
        return total

    def to_dictionary(self):
        item_list = []
        for item in self.items:
            item_list.append(item.to_dictionary())
        return{
            "id": self.id,
            "date":self.date,
            "customer_id":self.customer_id,
            "items":item_list,
        }