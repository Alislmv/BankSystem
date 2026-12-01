class Payment:
    def pay(self, amount, account):
        raise NotImplementedError("Pay method must be implemented")

class CashPayment(Payment):
    def pay(self, amount, account):
        print("Cash payment selected")

        account.withdraw(amount)

class CardPayment(Payment):
    def pay(self, amount, account):
        print("Card payment selected")

        account.withdraw(amount)