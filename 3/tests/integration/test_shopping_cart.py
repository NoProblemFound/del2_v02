import pytest
from src.inventory import Inventory
from src.inventory_item import InventoryItem
from src.shopping_cart import ShoppingCart
from src.cart_item import CartItem

@pytest.fixture
def inventory_fixture():
    return Inventory()

@pytest.fixture
def gurka():
    return InventoryItem(1,"Gurka",14,0)

@pytest.fixture
def tomat():
    return InventoryItem(2,"Tomat",30,3)

@pytest.mark.integration
def test_fail_to_add_item(inventory_fixture,gurka, tomat):
    #Arrange - Lägger till gurka och tomat i inventory
    inventory_fixture.add_item(gurka)
    inventory_fixture.add_item(tomat)

    #Skapa ett ShoppingCart objekt med det inventory som jag skapat ovan.
    cart = ShoppingCart(inventory_fixture)

    #Act - Testar om jag kan lägga 6 gurkor i vagnen
    result = cart.add_inventory_item(gurka, 6)

    #Assert
    assert result is False #Kunde inte lägga till varan i vagnen.
    assert len(cart.my_cart_items) == 0 #Vagnen  är tom.

@pytest.mark.integration
def test_can_add_item(inventory_fixture, gurka, tomat):
    #Arrange
    inventory_fixture.add_item(gurka)
    inventory_fixture.add_item(tomat)
    cart = ShoppingCart(inventory_fixture)

    #Act - Lägger till 2 tomater i varuvagnen
    result = cart.add_inventory_item(tomat, 2)

    #Assert
    assert result is True #Lyckades lägga till en item from inventory.add_item.
    assert len(cart.my_cart_items) == 1 #Nu skall det finnas en sak i vagnen