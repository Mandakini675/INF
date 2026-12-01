# QNO 1: Bank Account Management System

# ABC Bank wants to develop a software application to manage customer accounts.

# Each customer has:

# Account Number
# Customer Name
# Account Balance

# A customer should be able to:

# Deposit money
# Withdraw money
# Check account balance
# Transfer money to another customer

# The bank also wants to maintain information that is common for all customers:

# Bank Name
# Interest Rate

# The bank management may change the interest rate in the future, and the change should apply to all customers.

# Additionally, the application should provide some utility operations:

# Validate whether an account number is valid.
# Calculate interest on a given amount.
# Generate a transaction ID.
# Requirements

class BankAccountManagement:
#Class Variables-------bank_name , interest_rate
    bank_name = ""
    interest_rate = 7

    def __init__(self,acc,name,balance):
        self.account_no = acc 
        self.account_name = name 
        self.balance = balance 
# Instance Variables--account_no,customer_name  ,balance
# Instance Methods
    def deposit(self,amount):
        self.balance+=amount
        return self.balance

    def withdraw(self,amount):
        if self.balance>=amount:
            self.balance-=amount
        else:
            print("YOU DON`T have enough balance")
        return self.balance

    def transfer_money(self,receiver, amount):
        self.balance = receiver
        self.balance+=amount
        return self.balance 

    def display_balance(self):
        print("Account No : ",self.account_no)
        print("Name       : ",self.account_name)
        print("Balance    : ",self.balance)

# Class Methods
    @classmethod 
    def change_interest_rate(cls,new_rate):
        cls.interest_rate = new_rate
        return cls.interest_rate
    @classmethod
    def change_bank_name(cls,new_name):
        cls.bank_name = new_name
        return cls.bank_name
    @classmethod
    def display_bank_info(cls):
        print("Bank Name      : ",cls.bank_name)
        print("Interest Rate  : ",cls.interest_rate)
        print("Transaction ID : ","")

# Static Methods
    @staticmethod
    def validate_account_number(account_no):
        if account_no>0 and account_no<10000:
            return "Yes"
    @staticmethod
    def calculate_interest(amount, rate):
        si = amount * BankAccountManagement.interest_rate*1/100
        return si 
    @staticmethod
    def generate_transaction_id():
     pass
c1 = BankAccountManagement(1001,"DEEPIKA",50000)
c1.display_balance()
print()
c2 =BankAccountManagement(1002,"DEEPuuuuu",30000)
c1.display_balance()
print("After deposit the money ")
c1.deposit(2000)
c1.display_balance()
print("After the withdrawl process ")
c1.withdraw(1200)
c1.display_balance()
print()
c1.change_interest_rate(8)
c1.display_bank_info()
# Sample Input
# Customer 1
# Account No : 1001
# Name       : deepika
# Balance    : 50000

# Customer 2
# Account No : 1002
# Name       : Priya
# Balance    : 30000

# Deposit Amount : 10000
# Transfer Amount : 15000
# New Interest Rate : 7.5
# Sample Output
# Customer : deepika
# Balance  : 45000

# Customer : Priya
# Balance  : 45000

# Bank Name      : ABC Bank
# Interest Rate  : 7.5%
# Transaction ID : TXN1025

# Task: Design a Python class named BankAccount
# and implement all the above methods using instance
# methods, class methods, and static methods appropriately.