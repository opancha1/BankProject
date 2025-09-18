from bank_account import BankAccount

class CheckingAccount(BankAccount):
    def __init__(self, customer_name, current_balance, minimum_balance, account_number, routing_number, transfer_limit):
        super().__init__(customer_name, current_balance, minimum_balance, account_number, routing_number)
        self.transfer_limit = transfer_limit

    def transfer(self, amount, recipient):
        if amount > self.transfer_limit:
            print("Transfer failed: exceeds transfer limit.")
        elif self.current_balance - amount < self.minimum_balance:
            print("Transfer failed: balance too low.")
        else:
            self.current_balance -= amount
            recipient.current_balance += amount
            print(f"{amount} transferred to {recipient.customer_name}. New balance: {self.current_balance}")
