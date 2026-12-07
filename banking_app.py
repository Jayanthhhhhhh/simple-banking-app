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

    def apply_for_loan(self):
        print("\n--- 📝 Loan Application Feature ---")
        # Set max loan eligibility threshold (e.g., 5 times their current balance)
        max_eligible = self.balance * 5
        
        if max_eligible <= 0:
            print("❌ Loan Denied: You need a positive balance to be eligible for a loan.")
            return

        print(f"Based on your current balance, you are eligible to borrow up to: ${max_eligible:.2f}")
        
        try:
            requested_amount = float(input("Enter the loan amount you wish to apply for: $"))
            if requested_amount <= 0:
                print("❌ Invalid Amount: Loan request must be greater than $0.")
            elif requested_amount > max_eligible:
                print(f"❌ Loan Denied: Requested amount exceeds your maximum eligibility of ${max_eligible:.2f}.")
            else:
                self.balance += requested_amount
                print(f"🎉 Loan Approved! ${requested_amount:.2f} has been credited to your account.")
                self.display_balance()
        except ValueError:
            print("❌ Invalid input. Please enter a valid number.")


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
        print("4. Apply for a Loan")
        print("5. Exit")
        
        choice = input("Select an option (1-5): ").strip()
        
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
            account.apply_for_loan()
        elif choice == '5':
            print(f"\nThank you for banking with us, {account.account_holder}! Goodbye.")
            break
        else:
            print("❌ Invalid choice. Please select a valid option from the menu.")

if __name__ == "__main__":
    main()