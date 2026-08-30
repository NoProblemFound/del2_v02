class BankAccount:
    def __init__(self, logger):
        self.balance = 0
        self.logger = logger

    def deposit(self, amount):
        self.balance = self.balance + amount #Lägger
        self.logger.log(f"Deposit: {amount} kr, Saldo {self.balance} kr")

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount # Tar ut pengar och minskar saldot med amount.
            self.logger.log(f"Withdraw: {amount} kr, Saldo {self.balance} kr")
            return True

        #För lite pengar på kontot
        self.logger.log(f"Withdraw: kunde inte ta ut {amount} kr från kontot")
        return False
