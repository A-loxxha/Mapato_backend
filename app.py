class Customer:
    def __init__(self, customer_id, name, phone_number):
        self._id = customer_id
        self.name = name
        self.phone_number = phone_number
        self.orders = []