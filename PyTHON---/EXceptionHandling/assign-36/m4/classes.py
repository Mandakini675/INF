
class InsufficientBalanceException(Exception):
    pass
class NegativeDepositException(Exception):
    pass
class InvalidWithdrawalException(Exception):
    pass
class InvalidAmountException(Exception):
    pass

class BankAccount:
    def __init__(self,no,name,balance):
        self.account_number = no
        self.account_holder = name 
        self.balance = balance 

    def deposit(self,amount):
        if amount<0:
            raise NegativeDepositException(" Deposit amount cannot be negative")
        elif amount==0:
            raise InvalidAmountException(" Deposit amount must be greater than zero")
        else:
            self.balance +=amount 
            print(f"Deposit successful.\nAvailable Balance: {self.balance}")

    def withdraw(self,amount):
        if amount<0:
            raise InvalidWithdrawalException(" Withdrawal amount cannot be negative")
        elif amount==0:
            raise  InvalidAmountException(" Withdrawal amount must be greater than zero")
        elif amount>self.balance:
            raise InsufficientBalanceException("Insufficient balance")
        else:
            self.balance-=amount 
            print(f"Deposit successful.\nAvailable Balance: {self.balance}")
    def check_balance(self):
        return self.balance 

    def display_account_details(self):
        print(f"Account Number: ACC{101}")
        print(f"Account Holder: {self.account_holder}")
        print(f"Available Balance: {self.balance}")
