import pytest
from src.bankaccount import BankAccount
from src.logger import Logger
from src.transaction import Transaction

@pytest.fixture
def fixture_transaction(mocker):
    logger = Logger()
    spy = mocker.spy(logger, "log")
    from_acc = BankAccount(logger)
    to_acc = BankAccount(logger)
    return from_acc, to_acc, spy #Returnerar en tuple med 3 olika objekt

@pytest.mark.integration
def test_Transaction_success(fixture_transaction):
    #Arrange
    from_acc, to_acc, spy = fixture_transaction # Packa upp tuple
    from_acc.deposit(300) #Sätter in 300 kr på from_acc
    transaction = Transaction()

    #Act
    transaction.transfer(100,from_acc, to_acc)

    #Assert
    assert from_acc.balance == 200
    assert to_acc.balance == 100

################3
@pytest.mark.integration
def test_Transaction_failure(fixture_transaction):
    #Arrange - 0 kr på konto
    from_acc, to_acc, spy = fixture_transaction #Packa upp tuple
    belopp = 400


    #Act
    Transaction().transfer(belopp, from_acc ,to_acc)

    #Assert
    assert from_acc.balance == 0 #Balance är 0 eftersom ingen deposit i detta test
    assert to_acc.balance == 0
    spy.assert_any_call(f"Withdraw: kunde inte ta ut {belopp} kr från kontot")
