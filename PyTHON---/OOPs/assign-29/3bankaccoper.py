
# Assignment 3: Bank Account Operations
#  A bank wants to perform basic operations on a customer's account.

# Create a class BankAccount with the following attributes:

# Account number
# Account holder name
# Balance

# Create the following methods:
# deposit() – Add an amount to the balance.
# withdraw() – Subtract an amount from the balance.
# display_account() – Display account details and final balance.
# Sample data:

# Account Number: 1001
# Account Holder: Rahul
# Opening Balance: 25000
# Deposit: 5000
# Withdrawal: 3000

# Expected result:
# Final Balance: 27000

class BankAccount:
    def __init__(self,no,n,bal):
        self.acc_no = no
        self.name = n
        self.balance = bal 
        self.opening_balance = bal
        self.deposit_amount = 0
        self.withdrawal_amount = 0

    def deposit(self,am):
        self.balance += am
        self.deposit_amount = am

    def withdraw(self,amoun):
        if self.balance>= amoun:
            self.balance-=amoun 
            self.withdrawal_amount = amoun
        else:
            print("NOT enough balance you owe")


    def display_account(self):
        print("Account Number :", self.acc_no)
        print("Account Holder :", self.name)
        print("Opening Balance:", self.opening_balance)
        print("Deposit        :", self.deposit_amount)
        print("Withdrawal     :", self.withdrawal_amount)
        print()
        print("Final Balance  :", self.balance)
b1 = BankAccount(1001,"MAHEK",25000)
b1.deposit(5000)
b1.withdraw(3000)
b1.display_account()