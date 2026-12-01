

class Account:
    def __init__(self,no,name,balance):
        self.account_number = no 
        self.customer_name = name 
        self.balance = balance 
    
    @property
    def balance(self):
        return self._balance 

    @balance.setter
    def balance(self,value):
        if value < 0:
            print("Balance cannot be negative")
        else:
            self._balance = value

    @balance.deleter
    def  balance(self):
        del self._balance

    
    def display_account(self):
        print("Account number :",self.account_number)
        print("Costomer name  :",self.customer_name)
        print("Balance        :",self.balance)

    def deposit(self,amount):
        self.balance+=amount 
        return self.balance 

    def withdraw(self,amount):
        if self.balance>=amount:
            self.balance-=amount 
            return self.balance
        else:
            print("Insufficient balance")
class SavingsAccount(Account):

    def __init__(self,no,name,balance,rate):
        super().__init__(no,name,balance)
        self.interest_rate = rate 
        
    def display_account(self):
        super().display_account()
        print("Interest rate  :",self.interest_rate)
        
class PremiumSavingsAccount(SavingsAccount):
    
    def __init__(self,no,name,balance,rate,cashback ):
        super().__init__(no,name,balance,rate)
        self.cashback_percentage = cashback
        
    def display_account(self):
        super().display_account()
        print("CASHBACK REward :",self.cashback_percentage)

print("============================================================")
print("                 BANK ACCOUNT ")
print("============================================================")


# obj.display_account()

account_no = int(input("Enter account no: "))
account_name = input("Enter account Name: ")
balance = float(input("Enter Initial Balance:"))


print("\n1. Savings Account")
print("2. Premium Savings Account")

account_type = int(input("Enter account Type: "))

if account_type == 1:
    print("For Savings Account:")
    interest_rate = input("Enter interest rate : ")
    account = SavingsAccount(
        account_no,
        account_name,
        balance,
        interest_rate
    )

elif account_type == 2:
    print("For Premium Savings Account:")
    interest_rate = input("Enter interest rate : ")
    cashback_percentage = int(input("Enter Cashback Percentage: "))
    account = PremiumSavingsAccount(
        account_no,
        account_name,
        balance,
        interest_rate,
        cashback_percentage
    )

account.display_account()

amount = int(input("Enter amount to deposit:"))
account.deposit(amount)
print("Balance :",account.balance)
amoun = int(input("Enter amount to withdraw:"))
new_balance = account.withdraw(amoun)
# print("after Withdrawl balance :",new_balance)
# Ov
print("Balance :",account.balance)

# print("Balance :",amoun)
# SAMPLE INPUT:

# Enter Account Number: 1001
# Enter Customer Name: Amit
# Enter Initial Balance: 25000
# Enter Account Type: 2
# Enter Interest Rate: 7
# Enter Cashback Percentage: 2
# Enter amount to deposit: 5000
# Enter amount to withdraw: 3000

# EXPECTED OUTPUT:

# ## Account Details

# Account Number: 1001
# Customer Name: Amit
# Balance: 25000

# Account Type: Premium Savings Account
# Interest Rate: 7%
# Cashback Percentage: 2%

# After Deposit:
# Balance: 30000

# After Withdrawal:
# Balance: 27000
