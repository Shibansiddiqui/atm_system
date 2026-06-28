from account import Account

class Bank:
    """Manages all accounts and handles authentication."""

    def __init__(self):
        self.accounts = [
            Account(account_number="11", pin="11", name="Shiban Siddiqui", balance=5000.0),
            Account(account_number="222222", pin="5678", name="Alice Johnson", balance=1200.0),
            Account(account_number="333333", pin="0000", name="Bob Smith", balance=300.0),
        ]

    def find_account(self, account_number):
        """Searches for an account by account number.
        Returns the Account object if found, otherwise returns None."""
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        return None

    def authenticate(self, account_number, pin):
        """Checks if the account_number and pin combination is valid.
        Returns the Account object if authentication succeeds, otherwise returns None."""
        account = self.find_account(account_number)
        if account and account.pin == pin:
            return account
        return None