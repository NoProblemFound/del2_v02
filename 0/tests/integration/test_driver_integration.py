import pytest

#Testar att föraren kan starta en resa
@pytest.mark.integration
def test_start_trip_integration(integration_driver):
    #Arrange - Genom fixture för integration_driver

    #Act - Startar resan
    result = integration_driver.start_trip()

    #Assert
    assert result == "Volvo is on its way."


@pytest.mark.integration
def test_fill_tank_integration(integration_driver):
    #Arrange - Genom fixture för integration_driver

    #Act - Fyller bränsletanken mws 30 liter.
    result = integration_driver.fill_tank(30)

    #Assert 50+30  = 80
    assert result == 80