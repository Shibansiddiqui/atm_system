class Account:
    """Models a single bank account."""

    def __init__(self, account_number, pin, name, balance=0.0):
        self.account_number = account_number
        self.pin = pin
        self.name = name
        self.balance = balance
        self.transaction_history = []

    def get_balance(self):
        """Returns the current account balance."""
        return self.balance

    def deposit(self, amount):
        """Adds amount to balance. Records the transaction."""
        self.balance += amount
        self.transaction_history.append(f"Deposited: ${amount:.2f}")

    def withdraw(self, amount):
        """Deducts amount from balance. Records the transaction.
        Returns True if successful, False if insufficient funds."""
        if amount > self.balance:
            return False
        self.balance -= amount
        self.transaction_history.append(f"Withdrew: ${amount:.2f}")
        return True

    def get_history(self):
        """Returns the list of past transactions."""
        return self.transaction_history