class AccountHolder:

    def __init__(self):
        self._bal = 10000

    def get_bal(self):
        return self._bal

    def set_bal(self, amt):
        if amt > 0:
            self._bal = amt
        else:
            print("Invalid Amount")


ah = AccountHolder()

print("Initial Balance:", ah.get_bal())

ah.set_bal(20000)

print("Updated Balance:", ah.get_bal())

ah.set_bal(-2000)