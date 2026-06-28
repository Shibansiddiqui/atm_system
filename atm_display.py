class ATMDisplay:
    """Handles all printed output for the ATM."""

    def welcome(self):
        """Prints the welcome banner."""
        print("=" * 35)
        print("      Welcome to PyBank ATM")
        print("=" * 35)

    def show_menu(self):
        """Prints the main options menu."""
        print("\nWhat would you like to do?")
        print("  1. Check balance")
        print("  2. Deposit money")
        print("  3. Withdraw money")
        print("  4. View transaction history")
        print("  5. Exit")

    def show_balance(self, name, balance):
        """Prints the current balance for a named account."""
        print(f"\nHello, {name}!")
        print(f"Your current balance is: ${balance:.2f}")

    def show_history(self, history):
        """Prints all past transactions. Shows a message if none exist."""
        print("\n--- Transaction History ---")
        if not history:
            print("No transactions yet.")
        for entry in history:
            print(f"  {entry}")
        print("---------------------------")

    def show_message(self, message):
        """Prints a generic message to the user."""
        print(f"\n{message}")