import pytest

from src.car import Car
from src.driver import Driver

#Skapa en låtsatsbil
@pytest.fixture
def fake_car(mocker):
    return mocker.Mock()

#Skapa en driver med en låtsatsbil
@pytest.fixture
def driver(fake_car):
    return Driver("Jade", 25, fake_car)

#Skapar en riktig bil för integration test.
@pytest.fixture
def integration_driver():
    car = Car("Volvo", 50)
    return Driver("Jade", 25, car)