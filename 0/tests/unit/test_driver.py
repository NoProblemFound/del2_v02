import pytest

@pytest.mark.unit
def test_start_trip(driver, fake_car):
    # Arrange - Hämtar driver och fake_car från fixtur i conftest

    # Sätter vad låtsasbilen/mocken ska returnera när drive() anropas
    fake_car.drive.return_value = "Mock car driving"

    # Act - anropa metoden som ska testas
    result = driver.start_trip()

    # Assert - verifiera resultat och anrop
    fake_car.drive.assert_called_once()
    assert result == "Mock car driving"


@pytest.mark.unit
def test_fill_tank(driver, fake_car):
    # Arrange - Om refuel anropas svara alltid 100.
    fake_car.refuel.return_value = 100

    # Act
    result = driver.fill_tank(50)

    # Assert -Kontorllera att värde 50 skickas vidares
    fake_car.refuel.assert_called_once_with(50)
    assert result == 100