# Name: Rajeev Ranjan
# ERP: RU- 25 - 11103
# Course: B.Tech CSE (AI & ML in Association with IBM)
# Section: 3A
# Unit: 3
# Question: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 3.5

    def __init__(self, number):
        if not self.valid_number(number):
            raise ValueError("Use a six-digit account number.")
        self._number = number
        self.__balance = 0
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def valid_number(number):
        return len(number) == 6 and number.isascii() and number.isdigit()

    @classmethod
    def set_rate(cls, rate):
        if not 0 <= rate <= 100:
            raise ValueError("Rate must be between 0 and 100.")
        cls.interest_rate = rate

    def deposit(self, amount, note="Deposit"):
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        self.__balance += amount
        self.history.append(f"{note}: +{amount}")

    def withdraw(self, amount, note="Withdrawal"):
        if not 0 < amount <= self.__balance:
            raise ValueError("Invalid amount or insufficient funds.")
        self.__balance -= amount
        self.history.append(f"{note}: -{amount}")

    def transfer(self, other, amount):
        if self is other:
            raise ValueError("Choose another account.")
        self.withdraw(amount, f"To {other._number}")
        other.deposit(amount, f"From {self._number}")

    def statement(self):
        print(*self.history, sep="\n")
        print(f"Account {self._number} | Balance: Rs {self.__balance}")


def main():
    accounts = {}
    while True:
        print(f"Accounts: {BankAccount.total_accounts} | Interest: {BankAccount.interest_rate}%")
        action = input("create, deposit, withdraw, transfer, statement, rate, quit: ").strip()
        try:
            if action == "quit":
                break
            if action == "rate":
                BankAccount.set_rate(float(input("New rate (%): ")))
                continue
            if action not in ("create", "deposit", "withdraw", "transfer", "statement"):
                print("Unknown action")
                continue
            number = input("Account number (6 digits): ")
            if action == "create":
                if number in accounts:
                    raise ValueError("Account already exists.")
                accounts[number] = BankAccount(number)
                continue
            account = accounts[number]
            if action == "statement":
                account.statement()
                continue
            amount = int(input("Amount in whole rupees: "))
            if action == "transfer":
                account.transfer(accounts[input("Recipient number: ")], amount)
            elif action == "deposit":
                account.deposit(amount)
            else:
                account.withdraw(amount)
            account.statement()
        except KeyError:
            print("Unknown account.")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
