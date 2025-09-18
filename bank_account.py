class BankAccount:
    bank_title = "Global Bank"  # Class attribute

    def __init__(self, customer_name, current_balance, minimum_balance, account_number, routing_number):
        self.customer_name = customer_name
        self.current_balance = current_balance
        self.minimum_balance = minimum_balance
        self._account_number = account_number   # protected
        self.__routing_number = routing_number  # private

    def deposit(self, amount):
        if amount > 0:
            self.current_balance += amount
            print(f"{amount} deposited. New balance: {self.current_balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif self.current_balance - amount < self.minimum_balance:
            print("Cannot withdraw. Balance would fall below minimum.")
        else:
            self.current_balance -= amount
            print(f"{amount} withdrawn. New balance: {self.current_balance}")

    def print_customer_information(self):
        print(f"Bank: {BankAccount.bank_title}")
        print(f"Customer: {self.customer_name}")
        print(f"Balance: {self.current_balance}")
        print(f"Minimum Balance: {self.minimum_balance}")
        print(f"Account Number: {self._account_number}")
