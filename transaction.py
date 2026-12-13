from datetime import datetime

class Transaction:
    def __init__(self, transaction_id, date=None):
        self.id = transaction_id
        self.date = date or datetime.now().strftime("%Y-%m-%d %H:%M")

    def total(self):
        return 0