import pytest
from src.car import Car


@pytest.mark.unit
def test_drive():

    # Arrange
    car = Car("Volvo", 30)

    # Act
    result = car.drive()

    # Assert
    assert result == "Volvo is on its way."


@pytest.mark.unit
def test_refuel():

    # Arrange
    car = Car("Volvo", 30)

    # Act
    result = car.refuel(30)

    # Assert
    assert result == 60