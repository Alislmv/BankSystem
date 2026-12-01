from models.bankAccount import BankAccount
from payments.payment import CardPayment, CashPayment
from services.bankService import BankService


bank = BankService()


def createAccount():
    try:
        owner = input("Enter account owner: ")
        accountNumber = input("Enter account number: ")
        balance = float(input("Enter initial balance: "))
        
    except ValueError:
        print("Invalid input. Please enter a valid number for the balance.")
        return

    bank.createAccount(owner, accountNumber, balance)


def deposit():
    try:
        accountNumber = input("Enter account number: ")
        amount = float(input("Enter amount: "))

        bank.deposit(accountNumber, amount)

    except ValueError:
        print("Please enter a valid amount")


def withdraw():
    try:
        accountNumber = input("Enter account number: ")
        amount = float(input("Enter amount: "))

        bank.withdraw(accountNumber, amount)

    except ValueError:
        print("Please enter a valid amount")


def showBalance():
    accountNumber = input("Enter account number: ")
    bank.showBalance(accountNumber)


def showTransactions():
    accountNumber = input("Enter account number: ")
    bank.showTransactions(accountNumber)

def makePayment():
    try:
        accountNumber = input("Enter account number: ")
        amount = float(input("Enter amount: "))

        print("""
        1. Cash Payment
        2. Card Payment
        """)

        choice = int(input("Choose payment method: "))

        if choice == 1:
            payment = CashPayment()

        elif choice == 2:
            payment = CardPayment()

        else:
            print("Invalid choice")
            return

        bank.makePayment(accountNumber, amount, payment)

    except ValueError:
        print("Please enter a valid amount")


def startApp():
    while True:
        print(f"""

        =================================
          {BankAccount.bankName}
           Bank Management System
        =================================

        1. Create Bank Account
        2. Show All Accounts
        3. Deposit
        4. Withdraw
        5. Show Balance
        6. Show Transactions
        7. Change Bank Name
        8. Show Total Account Count
        9. Make Payment

        0. Exit

        """)

        try:
        
            choice = input("Enter your choice: ")

            if choice == "1":
                createAccount()

            elif choice == "2":
                bank.showAllAccounts()

            elif choice == "3":
                deposit()

            elif choice == "4":
                withdraw()

            elif choice == "5":
                showBalance()

            elif choice == "6":
                showTransactions()

            elif choice == "7":
                BankAccount.changeBankName()

            elif choice == "8":
                BankAccount.showAllAccountCount()

            elif choice == "9":
                makePayment()

            elif choice == "0":
                print("Exiting the application...")
                break

            else:
                print("Invalid choice. Please try again.")

        except Exception as e:
            print(e)

startApp()