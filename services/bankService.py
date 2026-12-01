from models.bankAccount import BankAccount


class BankService:
    def __init__(self):
        self.accounts = []

    def createAccount(self, owner, accountNumber, balance=0):
        if self.findAccount(accountNumber):
            print("This account number already exists")
            return

        account = BankAccount(owner, accountNumber, balance)
        self.accounts.append(account)

        print("Account created successfully!")

    def findAccount(self, accountNumber):
        for account in self.accounts:
            if account.getAccountNumber() == accountNumber:
                return account

        return None

    def showAllAccounts(self):
        if not self.accounts:
            print("There are no accounts")
            return

        for account in self.accounts:
            print("-------------------------")
            print(f"Owner: {account.getOwner()}")
            print(f"Account Number: {account.getAccountNumber()}")
            account.showBalance()

    def deposit(self, accountNumber, amount):
        account = self.findAccount(accountNumber)

        if account is None:
            print("Account not found")
            return

        account.deposit(amount)

    def withdraw(self, accountNumber, amount):
        account = self.findAccount(accountNumber)

        if account is None:
            print("Account not found")
            return

        account.withdraw(amount)

    def showBalance(self, accountNumber):
        account = self.findAccount(accountNumber)

        if account is None:
            print("Account not found")
            return

        account.showBalance()

    def showTransactions(self, accountNumber):
        account = self.findAccount(accountNumber)

        if account is None:
            print("Account not found")
            return

        account.showTransactions()

    def makePayment(self, accountNumber, amount, paymentMethod):
        account = self.findAccount(accountNumber)

        if account is None:
            print("Account not found")
            return

        paymentMethod.pay(amount, account)
