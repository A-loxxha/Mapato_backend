class Customer:
    def __init__(self, customer_id, name, phone):
        self.id = customer_id
        self.name = name
        self.phone = phone
        self.orders = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if value.strip() != "":
            self._name = value.strip()
        else:
            raise ValueError("Name is empty")

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        if value.isdigit() and 7 <= len(value) <= 15:
            self._phone = value
        else:
            raise ValueError("Phone number invalid")

    def total_spent(self):
        return sum(order.total() for order in self.orders)

    def to_dictionary(self):
        return {"id": self.id, "name": self.name, "phone": self.phone}