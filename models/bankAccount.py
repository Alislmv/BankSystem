class BankAccount:
    bankName = "ABB"
    countOfUsers = 0

    def __init__(self, owner, accountNumber, balance=0):


        self.__owner = owner
        self.__accountNumber = accountNumber
        self.__balance = balance
        self.transactions = []

        BankAccount.countOfUsers += 1


    def getOwner(self):
        return self.__owner

    def getAccountNumber(self):
        return self.__accountNumber

    def getBalance(self):
        return self.__balance
    
    @staticmethod
    def validateAmountForDeposit(amount):
        if amount <= 0:
            print("Amount must be greater than 0")
            return False
        return True

    @staticmethod
    def validateAmountForWithdraw(self, amount):
        if amount <= 0:
            print("Amount must be greater than 0")
            return False
        if amount > self.__balance:
            print("Amount cannot be greater than balance")
            return False
        return True


    def deposit(self, amount):
        if not BankAccount.validateAmountForDeposit(amount):
            print("Invalid amount")
            return False

        self.__balance += amount
        transaction = transaction(f"Balance added to: {self.getAccountNumber()}\nAmount: {amount}")
        print(transaction)
        self.transactions.append(transaction)

        print("Money deposited successfully!")
        return True
        
    def withdraw(self, amount):
        if not self.validateAmountForWithdraw(amount):
            return False

        self.__balance -= amount

        transaction = transaction(f"Balance withdrawn from: {self.getAccountNumber()}\nAmount: {amount}")
        print(transaction)

        self.transactions.append(transaction)
        print("Money withdrawn successfully!")
        return True

        
    def showBalance(self):
        balance = self.getBalance()
        print(f"Current balance: {balance}")

    def showTransactions(self):
        if not self.transactions:
            print("There are no transactions")
            return

        for transaction in self.transactions:
            print(transaction)

    @classmethod
    def showAllAccountCount(cls):
        print(f"Total accounts: {cls.countOfUsers}")

    @classmethod
    def changeBankName(cls):
        def getInt(text):
            while True:
                try:
                    return int(input(text))
                except ValueError:
                    print("Please enter a valid number")

        print("""

            1. ABB
            2. Unibank
            3. Bank of Baku

            0. Exit (do not change bank name)
        
        """)

        choice = getInt("Enter your choice: ")

        try:
            if choice == 1:
                cls.bankName = "ABB"
                print("Bank name changed to ABB")

            elif choice == 2:
                cls.bankName = "Unibank"
                print("Bank name changed to Unibank")

            elif choice == 3:
                cls.bankName = "Bank of Baku"
                print("Bank name changed to Bank of Baku")

            elif choice == 0:
                print("Closing bank name change menu")
                return
            else:
                print("Invalid choice")
                return

        except Exception as e:
            print(e)