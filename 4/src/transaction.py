class Transaction:
    def transfer(self, amount, from_account, to_account):
        if from_account.withdraw(amount): #Kontrollera att det finns tillräcklig med pengar på kontot
            to_account.deposit(amount)