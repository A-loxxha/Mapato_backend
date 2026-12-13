class Transaction:
    def __init__(self, transaction_id, transaction_time):
        self.id = transaction_id
        self.transaction_time = transaction_time

    def total(self):
        return 0