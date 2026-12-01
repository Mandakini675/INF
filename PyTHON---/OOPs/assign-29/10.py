

# Assignment 10: Personal Expense Calculator

#  A person wants to calculate monthly expenses and savings.

# Create a class ExpenseTracker with the following attributes:

# Person name

# Monthly salary

# Rent

# Food expenses

# Travel expenses

# Other expenses

# Create the following methods:

# calculate_total_expenses() – Calculate all expenses.

# calculate_savings() – Calculate salary minus total expenses.

# display_expense_report() – Display salary, expenses, and savings.

# Formula:

# Total Expenses = Rent + Food + Travel + Other Expenses
# Savings = Monthly Salary - Total Expenses

# Sample data:

# Monthly Salary: 60000
# Rent: 12000
# Food: 8000
# Travel: 5000
# Other Expenses: 3000

# Expected result:

# Total Expenses: 28000
# Savings: 32000

class ExpenseTracker:
    def __init__(self, name, salary, rent, food, travel, other):
        self.name = name
        self.salary = salary
        self.rent = rent
        self.food = food
        self.travel = travel
        self.other_expenses = other

    def calculate_total_expenses(self):
        return self.rent + self.food + self.travel + self.other_expenses

    def calculate_savings(self):
        return self.salary - self.calculate_total_expenses()

    def display_expense_report(self):
        print("Person Name       :", self.name)
        print("Monthly Salary    :", self.salary)
        print("Rent              :", self.rent)
        print("Food Expenses     :", self.food)
        print("Travel Expenses   :", self.travel)
        print("Other Expenses    :", self.other_expenses)
        print("Total Expenses    :", self.calculate_total_expenses())
        print("Savings            :", self.calculate_savings())


e1 = ExpenseTracker("Mahek", 60000, 12000, 8000, 5000, 3000)

e1.display_expense_report()