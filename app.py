class Customer:
    def __init__(self, customer_id, name, phone_number):
        self._id = customer_id
        self.name = name
        self.phone_number = phone_number
        self.orders = []

        @property
        def id(self):
            return self._id

        @property
        def name(self):
            return self.name

        @name.setter
        def name(self, value):
            if not (value).strip():
                print("Name cannot be Empty")
            self._name = value.strip()

        @property
        def phone_number(self):
            return self._phone_number

        @phone.setter
        def phone(self, value):
            self._phone = value.strip()

        @property
        def total_spent(self):
            return sum(order.amount for order in self.orders)

        def to_dict(self):
            return{"customer_id": self._id, "name":self._name, "phone_number": self.phone_number}

class Product:
    def __init__(self,product_id, name, price, stock):
        self._id = product_id
        self.name= name
        self.price = price
        self.stock = stock

        @property
        def id(self):
            return self.id