

class BankAccount :
    def __init__(self,no,name,bal):
        self.account_no = no
        self.holder_name = name
        self.balance = bal
        
    def calculate_interest(self):
        return self.balance*1

    def display_account(self):
        print("---------------details----------------")
        print("Account number :",self.account_no)
        print("Costomer name  :",self.holder_name)
        print("Balance        :",self.balance)

class SavingsAccount(BankAccount):
    # no need to rewrite because we are not adding any new attribute 
    def calculate_interest(self,rate):
        super().calculate_interest()
        self.interest = self.balance*rate/100
        return self.interest
    
    def display_account(self):
        super().display_account()
        print("Account Type   : Current ")
        print("Interest Rate  : 5%")
        print("Interest       : ",self.interest)
        print("Amount After Interest :",self.balance +self.interest)

class CurrentAccount(BankAccount):
   
    def calculate_interest(self,rate):
        super().calculate_interest()
        self.interest = self.balance*rate/100
        return self.interest
    
    def display_account(self):
        super().display_account()
        print("Account Type   : Savings")
        print("Interest Rate  : 2%")
        print("Interest       : ",self.interest)
        print("Amount After Interest :",self.balance +self.interest)


account_no = int(input("Enter account no: "))
account_name = input("Enter Holder Name: ")
balance = float(input("Enter Balance:"))


print("\n1. Savings Account")
print("2. Current Account")

account_type = int(input("Enter account Type (1/2): ").lower())

if account_type == 1:
    print("For Savings Account:")
    interest_rate = int(input("Enter interest rate : "))
    account = SavingsAccount(
        account_no,
        account_name,
        balance,
    )
    account.calculate_interest(interest_rate)
    account.display_account()
 
else:
    print("For Current  Account:")
    interest_rate = int(input("Enter interest rate : "))
    account = CurrentAccount(
        account_no,
        account_name,
        balance,
    )
    account.calculate_interest(interest_rate)
    account.display_account()
 