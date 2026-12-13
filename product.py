class Product:
    def __init__(self, product_id, name, price, stock):
        self.id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value > 0:
            self._price = value
        else:
            raise ValueError("Price can't be negative")

    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, value):
        if value >= 0:
            self._stock = value
        else:
            raise ValueError("Invalid stock")

    def to_dictionary(self):
        return{ 
            "id": self.id, 
            "name": self.name, 
            "price" : self.price, 
            "stock": self.stock
        }