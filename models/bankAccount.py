class BankAccount:
    bankName = "ABB"
    countOfUsers = 0

    def __init__(self, owner, accountNumber, balance=0):

        self.owner = owner
        self.accountNumber = accountNumber
        self.balance = balance

        BankAccount.countOfUsers += 1
        self.transactions = []

    @staticmethod
    def validateAmount(amount):
        pass

    # def deposit(self):
    # def withdraw(self):
    # def showBalance(self)
    # def showTransactions(self):

    @classmethod
    def showAllAccountCount(cls):
        pass

    @classmethod
    def changeBankName(cls, name):
        pass