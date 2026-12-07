import sys

class BankAccount:
    def __init__(self, account_holder, initial_balance=0.0):
        self.account_holder = account_holder
        self.balance = initial_balance
        print(f"\n✨ Account successfully created for {self.account_holder}!")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"💵 Deposited: ${amount:.2f}")
            self.display_balance()
        else:
            print("❌ Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("❌ Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("❌ Insufficient funds! Transaction cancelled.")
        else:
            self.balance -= amount
            print(f"💸 Withdrew: ${amount:.2f}")
            self.display_balance()

    def display_balance(self):
        print(f"🏦 Current Balance: ${self.balance:.2f}")


def main():
    print("=== Welcome to the Simple Banking Application ===")
    name = input("Enter customer name to create an account: ").strip()
    if not name:
        print("Invalid name. Exiting application.")
        sys.exit()
        
    account = BankAccount(name)

    while True:
        print("\n--- Menu ---")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Display Account Balance")
        print("4. Exit")
        
        choice = input("Select an option (1-4): ").strip()
        
        if choice == '1':
            try:
                amt = float(input("Enter deposit amount: $"))
                account.deposit(amt)
            except ValueError:
                print("❌ Invalid input. Please enter a valid number.")
        elif choice == '2':
            try:
                amt = float(input("Enter withdrawal amount: $"))
                account.withdraw(amt)
            except ValueError:
                print("❌ Invalid input. Please enter a valid number.")
        elif choice == '3':
            account.display_balance()
        elif choice == '4':
            print(f"\nThank you for banking with us, {account.account_holder}! Goodbye.")
            break
        else:
            print("❌ Invalid choice. Please select a valid option from the menu.")

if __name__ == "__main__":
    main()