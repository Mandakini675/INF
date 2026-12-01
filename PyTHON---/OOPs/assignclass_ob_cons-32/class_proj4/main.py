
from models.bankaccount import Account 
accounts = []


# Create 5 Account objects
for i in range(5):

    print(f"\nEnter details for Account {i + 1}")

    acc = int(input("Enter Account No: "))
    name = input("Enter Customer Name: ")
    bal = float(input("Enter Balance: "))

    account = Account(acc, name, bal)

    accounts.append(account)


# Display all accounts
print("\nAll Accounts:")

for account in accounts:
    account.display()


# Search account for deposit
search_acc = int(input("\nEnter Account No for Deposit: "))
found_account = None

for account in accounts:
    if account.account_no == search_acc:
        found_account = account
        break


if found_account is not None:

    amount = float(input("Enter amount to deposit: "))

    found_account.deposit(amount)

    print("\nAfter Deposit:")
    found_account.display()

else:
    print("Account Not Found")


# Search account for withdrawal
search_acc = int(input("\nEnter Account No for Withdrawal: "))
found_account = None

for account in accounts:
    if account.account_no == search_acc:
        found_account = account
        break


if found_account is not None:

    amount = float(input("Enter amount to withdraw: "))

    found_account.withdraw(amount)

    print("\nAfter Withdrawal:")
    found_account.display()

else:
    print("Account Not Found")


# Accounts having balance greater than 50000
print("\nAccounts having balance greater than 50000:")

for account in accounts:
    if account.balance > 50000:
        account.display()


# Find account having highest balance
highest_account = accounts[0]

for account in accounts:
    if account.balance > highest_account.balance:
        highest_account = account


print("\nHighest Balance Account:")
highest_account.display()