from src.cart_item import CartItem

class ShoppingCart:

    def __init__(self, inventory):
        self.inventory = inventory
        self.my_cart_items = []

    def add_inventory_item(self, item, amount):
        # Om lagersaldot är större än eller lika med det begärda antalet
        # kan produkten läggas till i varukorgen.
        if self.inventory.in_stock(item.id) >= amount:
            #Skapa ett objekt av Item som ska läggas i shoppingvagnen.
            cart_item = CartItem(item.id,item.name,item.price,amount)
            self.my_cart_items.append(cart_item) #Lägger varan i vagnen.
            return True

        return False

