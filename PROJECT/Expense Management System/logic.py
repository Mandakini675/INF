
from database import(
    login_user,
    add_expense,
    get_expenses,
    delete_expense,
    update_expense,
    set_budget,
    get_budget,
    get_monthly_expense,
    get_expense_summary
)
from datetime import date 

username = input("Username :")
password = input("Password: ")

user = login_user(username, password)

if user:
    user_id = user[0]
    username = user[1]

    print(f"\nWelcome,{username}!")

    while True:
        print("\n------ EXPENSE MANAGER ------")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expences")
        print("4. Update Expense")
        print("5. Set Monthly Budget")
        print("6. View Budget Status")
        print("7. view Budget Summary")
        print("8. Logout")
        
        choice = input("Enter choice: ")

        if choice == "1":
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            description = input("Enter description: ")

            add_expense(
                user_id,
                amount,
                category,
                description
            )
            print("Expense added successfully!")

        elif choice == "2":
            expenses = get_expenses(user_id)
            if not expenses:
                print("No expenses found.")
            else:
                print("\n------ YOUR EXPENSES ------")
                for expense in expenses:
                    print(*expense)

        elif choice == "3":

            expense_id = int(input("Enter expense ID to delete: "))

            deleted = delete_expense(expense_id, user_id)

            if deleted:
                print("Expense deleted successfully!")
            else:
                print("Expense not found.")
        elif choice == "4":
            expense_id = int(input("Enter expense ID to update: "))
            amount = float(input("Enter new amount: "))
            category = input("Enter new category: ")
            description = input("Enter new description: ")

            updated = update_expense(
                expense_id,
                user_id,
                amount,
                category,
                description
            )

            if updated:
                print("Expense updated successfully!")
            else:
                print("Expense not found.")

        elif choice == "5":
            amount = float(input("Enter monthly budget: "))

            today = date.today()

            set_budget(
                user_id,
                amount,
                today.month,
                today.year
            )

            print("Monthly budget set successfully!")

        elif choice == "6":
            today = date.today()

            budget = get_budget(
                user_id,
                today.month,
                today.year
            )

            spent = get_monthly_expense(
                user_id,
                today.month,
                today.year
            )

            remaining = budget - spent

            print("\n------ BUDGET STATUS ------")
            print(f"Monthly Budget : ₹{budget}")
            print(f"Total Spent    : ₹{spent}")
            print(f"Remaining      : ₹{remaining}")      
        
        elif choice == "7":
            summary = get_expense_summary(user_id)

            count = summary[0]
            total = summary[1]
            highest = summary[2]
            average = summary[3]

            print("\n------ EXPENSE SUMMARY ------")
            print(f"Total Expenses   : ₹{total}")
            print(f"Number of Expenses : {count}")
            print(f"Highest Expense  : ₹{highest}")
            print(f"Average Expense  : ₹{average:.2f}")
            
        elif choice == "8":
            print("Logged out successfully.")
            break

        else:
            print("Invalid choice.")

else:
    print("Invalid username or password.")