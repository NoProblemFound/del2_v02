class Inventory:

    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def in_stock(self, item_id):
        for item in self.items:
            if item.id == item_id:
                return item.amount_in_stock #Om produkten finns på lager

        return 0 #Om produkten saknas på lager