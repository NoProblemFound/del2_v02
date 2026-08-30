import pytest
from src.bankaccount import BankAccount
from src.logger import Logger


@pytest.fixture
def fixture_with_spy(mocker):
    logger = Logger()
    spy = mocker.spy(logger, "log")
    new_account = BankAccount(logger)
    return new_account, spy #Returnerar en tuple med 2 olika objekt

@pytest.mark.integration
def test_deposit(fixture_with_spy):
    #Arrange
    new_account, spy = fixture_with_spy # "Packa upp" objekten i fixture_with_spy

    #Act - Sätter in 100kr på kontot
    new_account.deposit(100)

    #Assert
    spy.assert_called_once_with("Deposit: 100 kr, Saldo 100 kr")
    assert new_account.balance == 100 #Det skall finnas 100kr på kontot nu.

@pytest.mark.integration
def test_withdraw_success(fixture_with_spy):
    #Arrange
    new_account, spy = fixture_with_spy
    new_account.deposit(200) #Sätter in 200 kr

    spy.reset_mock() #Nollställer call_count på spionen.

    #Act - Ta ut 100kr
    result = new_account.withdraw(100)

    #Assert
    assert result is True # Lyckas att ta ut pengar
    assert new_account.balance == 100 # 100kr kvar på kontot

    # Spionen övervakar vilka meddelanden som skickas till log().
    spy.assert_called_once_with("Withdraw: 100 kr, Saldo 100 kr")

@pytest.mark.integration
def test_withdraw_failure(fixture_with_spy):
    #Arrange
    new_account, spy = fixture_with_spy

    #Act
    amount = 100
    result = new_account.withdraw(amount)

    #Arrange - 0 kr på kontot
    assert result is False #Misslyckas att plocka ut beloppet
    spy.assert_called_once_with(f"Withdraw: kunde inte ta ut {amount} kr från kontot" )