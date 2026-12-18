# Name: Sagar Raj
# Roll Number: RU-26-02335
# Unit: 3
# Question Number: 3.1 - Multi-Account Banking Application

from datetime import datetime


class BankAccount:
    total_accounts = 0          # class variable
    interest_rate = 4.0         # class variable (% per year)
    MIN_BALANCE = 0.0           # overdraft protection: balance can never go below this

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be exactly 6 digits")
        self._account_number = account_number      # protected
        self.holder = holder
        self.__balance = 0.0                       # private
        self.transactions = []
        BankAccount.total_accounts += 1
        if opening_balance > 0:
            self.deposit(opening_balance, "Opening deposit")

    # ----- accessors -----
    @property
    def account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    # ----- operations -----
    def _log(self, kind, amount, note=""):
        self.transactions.append(
            f"{datetime.now():%Y-%m-%d %H:%M:%S} | {kind:<10} | {amount:>10.2f} | "
            f"Bal: {self.__balance:>10.2f} {note}")

    def deposit(self, amount, note=""):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.__balance += amount
        self._log("DEPOSIT", amount, note)

    def withdraw(self, amount, note=""):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if self.__balance - amount < BankAccount.MIN_BALANCE:
            raise ValueError(f"Insufficient funds. Available balance: {self.__balance:.2f}")
        self.__balance -= amount
        self._log("WITHDRAW", amount, note)

    def transfer(self, target, amount):
        if target is self:
            raise ValueError("Cannot transfer to the same account")
        self.withdraw(amount, f"-> to {target.account_number}")
        target.deposit(amount, f"<- from {self.account_number}")

    def show_history(self):
        print(f"\nTransaction history for {self.holder} ({self.account_number}):")
        if not self.transactions:
            print("  (no transactions)")
        for t in self.transactions:
            print("  " + t)

    def __str__(self):
        return f"[{self._account_number}] {self.holder:<15} Balance: {self.__balance:,.2f}"

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative")
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 6


def read_amount(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        raise ValueError("Please enter a valid number")


def find(accounts, prompt="Account number: "):
    number = input(prompt).strip()
    if number not in accounts:
        raise KeyError(f"Account {number} not found")
    return accounts[number]


def main():
    accounts = {}
    while True:
        print("\n===== BANK MENU =====")
        print("1. Create account      5. Transaction history")
        print("2. Deposit             6. List all accounts")
        print("3. Withdraw            7. Update interest rate")
        print("4. Transfer            0. Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                num = input("New 6-digit account number: ").strip()
                if num in accounts:
                    raise ValueError("Account already exists")
                name = input("Holder name: ").strip()
                opening = read_amount("Opening deposit (0 for none): ")
                accounts[num] = BankAccount(num, name, opening)
                print("  Account created.")
            elif choice == "2":
                acc = find(accounts)
                acc.deposit(read_amount("Amount: "))
                print("  Deposit successful.", acc)
            elif choice == "3":
                acc = find(accounts)
                acc.withdraw(read_amount("Amount: "))
                print("  Withdrawal successful.", acc)
            elif choice == "4":
                src = find(accounts, "From account: ")
                dst = find(accounts, "To account  : ")
                src.transfer(dst, read_amount("Amount: "))
                print("  Transfer successful.")
            elif choice == "5":
                find(accounts).show_history()
            elif choice == "6":
                for acc in accounts.values():
                    print(" ", acc)
                print(f"Total accounts: {BankAccount.total_accounts} | "
                      f"Interest rate: {BankAccount.interest_rate}%")
            elif choice == "7":
                BankAccount.update_interest_rate(read_amount("New rate (%): "))
                print(f"  Interest rate is now {BankAccount.interest_rate}%")
            elif choice == "0":
                print("Thank you for banking with us!")
                break
            else:
                print("  Invalid choice.")
        except (ValueError, KeyError) as e:
            print(f"  Error: {e}")


if __name__ == "__main__":
    main()
