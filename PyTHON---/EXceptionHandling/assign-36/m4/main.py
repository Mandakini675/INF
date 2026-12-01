from classes import (
    BankAccount,
    InvalidWithdrawalException,
    InvalidAmountException,
    InsufficientBalanceException
    )


no = input("Enter Account Number:")
name = input("Enter Account Holder:")
bal = int(input("Enter Initial Balance:"))

holder = BankAccount(no,name,bal)
            
while True:
    print("=====================")
    print("BANK ACCOUNT SYSTEM")
    print("=====================")
    
    
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Display Account Details")
    print("5. Exit")

    ch = int(input("Enter your choice:"))
    match ch:

        case 1:
            amount = int(input("Enter deposit amount:"))
            try :
                holder.deposit(amount)
            except (NegativeDepositException,InvalidAmountException) as e:
                print(e)
            
        case 2:
            amount = int(input("Enter Withdraw amount:"))
            try :
                holder.withdraw(amount)
            except (InvalidAmountException,InvalidWithdrawalException,InsufficientBalanceException) as e:
                print(e)
            
        case 3:
            print(f"Available Balance :{holder.check_balance()}")
        case 4:
            holder.display_account_details()
        case 5:
            print("thank you for using Bank Account System")
            break 
        case _:
            print("WRONG CHOICE\n")