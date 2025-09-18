from savings_account import SavingsAccount
from checking_account import CheckingAccount

# Create instances
savings1 = SavingsAccount("Alice", 5000, 1000, "11111", "123456", 0.05)
savings2 = SavingsAccount("Bob", 3000, 500, "22222", "654321", 0.03)

checking1 = CheckingAccount("Charlie", 2000, 500, "33333", "789012", 1000)
checking2 = CheckingAccount("Dana", 1500, 300, "44444", "345678", 500)

# Test savings account
savings1.deposit(500)
savings1.add_interest()
savings2.withdraw(1000)

# Test checking account
checking1.transfer(700, checking2)
checking2.transfer(600, checking1)  # should fail (over transfer limit)

# Print info
savings1.print_customer_information()
checking1.print_customer_information()
