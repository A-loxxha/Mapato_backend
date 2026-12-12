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
        def phone(self):
            return self._phone

        @phone.setter
        def phone(self, value):
            self._phone = value.strip()

        