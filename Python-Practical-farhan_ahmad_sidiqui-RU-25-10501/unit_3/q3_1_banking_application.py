# Name: Farhan Ahmad Sidiqui
# Roll Number: RU-25-10501
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.1 - Multi-Account Banking Application

from datetime import datetime


class BankAccount:
    total_accounts = 0
    interest_rate = 4.0  # percent per annum

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.is_valid_account_number(account_number):
            raise ValueError("Account number must be exactly 8 digits")
        self._account_number = account_number  # protected
        self.holder = holder
        self.__balance = 0.0  # private
        self.history = []
        BankAccount.total_accounts += 1
        if opening_balance > 0:
            self.deposit(opening_balance)

    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    def _log(self, kind, amount):
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append(f"{stamp} | {kind:<12} | {amount:>10.2f} | balance {self.__balance:.2f}")

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self.__balance:  # overdraft protection
            raise ValueError(f"Insufficient funds (available {self.__balance:.2f})")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = self.history[-1].replace("WITHDRAW", "TRANSFER OUT")
        other.history[-1] = other.history[-1].replace("DEPOSIT", "TRANSFER IN")

    def apply_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        if interest > 0:
            self.__balance += interest
            self._log("INTEREST", interest)

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative")
        cls.interest_rate = rate

    @staticmethod
    def is_valid_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 8

    def __str__(self):
        return f"[{self._account_number}] {self.holder:<15} Balance: {self.__balance:,.2f}"


def find(accounts, number):
    if number not in accounts:
        raise KeyError(f"No account {number}")
    return accounts[number]


def main():
    accounts = {}
    while True:
        print("\n===== BANK MENU =====")
        print("1 Create  2 Deposit  3 Withdraw  4 Transfer  5 Show all")
        print("6 History  7 Set interest rate  8 Apply interest  9 Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                num = input("Account number (8 digits): ")
                acc = BankAccount(num, input("Holder name: "), float(input("Opening balance: ")))
                accounts[num] = acc
                print("Created:", acc)
            elif choice == "2":
                find(accounts, input("Account no: ")).deposit(float(input("Amount: ")))
                print("Deposit successful.")
            elif choice == "3":
                find(accounts, input("Account no: ")).withdraw(float(input("Amount: ")))
                print("Withdrawal successful.")
            elif choice == "4":
                src = find(accounts, input("From account: "))
                dst = find(accounts, input("To account: "))
                src.transfer(dst, float(input("Amount: ")))
                print("Transfer successful.")
            elif choice == "5":
                for a in accounts.values():
                    print(a)
                print(f"Total accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
            elif choice == "6":
                for line in find(accounts, input("Account no: ")).history:
                    print(line)
            elif choice == "7":
                BankAccount.set_interest_rate(float(input("New rate %: ")))
                print("Rate updated.")
            elif choice == "8":
                for a in accounts.values():
                    a.apply_interest()
                print("Interest applied.")
            elif choice == "9":
                break
            else:
                print("Invalid choice.")
        except (ValueError, KeyError) as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
