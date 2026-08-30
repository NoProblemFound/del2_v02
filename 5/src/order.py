class Order:
    def __init__(self, items, total, payment_gateway):
        self.my_items = items
        self.total = total
        self.payment_gateway = payment_gateway
        self.status = "Unpaid"

    def make_payment(self):
        #Om execute_payment returnerar True ändrar vi status till Paid på ordern.
        if self.payment_gateway.execute_payment(self.total):
            self.status = "paid"