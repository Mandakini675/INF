import customtkinter as ctk
from tkinter import messagebox
from datetime import date

from database import (
    login_user,
    register_user,
    add_expense,
    get_expenses,
    delete_expense,
    update_expense,
    set_budget,
    get_budget,
    get_monthly_expense,
    get_expense_summary
)


# ---------------- theme ----------------

ctk.set_appearance_mode("dark")

BG = "#171522"
CARD = "#242039"
ENTRY = "#302A4A"
PURPLE = "#8B5CF6"
HOVER = "#A855F7"
TEXT = "#F5F3FF"
MUTED = "#B8B1CC"


# ---------------- MAIN WINDOW ----------------

app = ctk.CTk()
app.title("Expense Manager")
app.geometry("850x600")
app.configure(fg_color=BG)


# ---------------- HELPER ----------------

def clear_screen():
    for widget in app.winfo_children():
        widget.destroy()


# ---------------- REGISTER ----------------

def show_register():

    clear_screen()

    card = ctk.CTkFrame(
        app,
        width=450,
        height=500,
        corner_radius=20,
        fg_color=CARD
    )
    card.place(relx=0.5, rely=0.5, anchor="center")

    ctk.CTkLabel(
        card,
        text="Create Account",
        font=("Segoe UI", 22, "bold"),
        text_color=TEXT
    ).pack(pady=(35, 25))

    username_entry = ctk.CTkEntry(
        card,
        width=300,
        height=40,
        placeholder_text="Username",
        fg_color=ENTRY
    )
    username_entry.pack(pady=8)

    email_entry = ctk.CTkEntry(
        card,
        width=300,
        height=40,
        placeholder_text="Email",
        fg_color=ENTRY
    )
    email_entry.pack(pady=8)

    password_entry = ctk.CTkEntry(
        card,
        width=300,
        height=40,
        placeholder_text="Password",
        show="*",
        fg_color=ENTRY
    )
    password_entry.pack(pady=8)

    def register():

        username = username_entry.get()
        email = email_entry.get()
        password = password_entry.get()

        if not username or not email or not password:
            messagebox.showwarning(
                "Missing Information",
                "Please fill all fields."
            )
            return

        try:
            register_user(username, email, password)

            messagebox.showinfo(
                "Success",
                "Account created successfully!"
            )

            show_login()

        except Exception as e:

            messagebox.showerror(
                "Registration Failed",
                str(e)
            )

    ctk.CTkButton(
        card,
        text="Create Account",
        width=300,
        height=40,
        fg_color=PURPLE,
        hover_color=HOVER,
        command=register
    ).pack(pady=20)

    ctk.CTkButton(
        card,
        text="← Back to Login",
        width=200,
        fg_color="transparent",
        text_color=MUTED,
        hover_color=ENTRY,
        command=show_login
    ).pack()


# ---------------- LOGIN ----------------

def show_login():

    clear_screen()

    card = ctk.CTkFrame(
        app,
        width=450,
        height=450,
        corner_radius=20,
        fg_color=CARD
    )
    card.place(relx=0.5, rely=0.5, anchor="center")

    ctk.CTkLabel(
        card,
        text="Expense Manager",
        font=("Segoe UI", 24, "bold"),
        text_color=TEXT
    ).pack(pady=(45, 8))

    ctk.CTkLabel(
        card,
        text="Manage your money, simply.",
        font=("Segoe UI", 12),
        text_color=MUTED
    ).pack(pady=(0, 25))

    username_entry = ctk.CTkEntry(
        card,
        width=300,
        height=40,
        placeholder_text="Username",
        fg_color=ENTRY
    )
    username_entry.pack(pady=8)

    password_entry = ctk.CTkEntry(
        card,
        width=300,
        height=40,
        placeholder_text="Password",
        show="*",
        fg_color=ENTRY
    )
    password_entry.pack(pady=8)

    def login():

        username = username_entry.get()
        password = password_entry.get()

        if not username or not password:
            messagebox.showwarning(
                "Missing Information",
                "Please enter username and password."
            )
            return

        user = login_user(username, password)

        if user:
            show_dashboard(user)
        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid username or password."
            )

    ctk.CTkButton(
        card,
        text="Login",
        width=300,
        height=40,
        fg_color=PURPLE,
        hover_color=HOVER,
        command=login
    ).pack(pady=20)

    ctk.CTkButton(
        card,
        text="Create an account",
        width=200,
        fg_color="transparent",
        text_color=MUTED,
        hover_color=ENTRY,
        command=show_register
    ).pack()


# ---------------- DASHBOARD ----------------

def show_dashboard(user):

    clear_screen()

    user_id = user[0]
    username = user[1]

    header = ctk.CTkFrame(
        app,
        height=80,
        fg_color=CARD,
        corner_radius=0
    )
    header.pack(fill="x")

    ctk.CTkLabel(
        header,
        text=f"Hi, {username} ♡",
        font=("Segoe UI", 20, "bold"),
        text_color=TEXT
    ).pack(side="left", padx=30, pady=20)

    ctk.CTkButton(
        header,
        text="Logout",
        width=90,
        fg_color="transparent",
        hover_color=ENTRY,
        text_color=MUTED,
        command=show_login
    ).pack(side="right", padx=30)

    content = ctk.CTkFrame(
        app,
        fg_color=BG
    )
    content.pack(fill="both", expand=True, padx=40, pady=30)

    ctk.CTkLabel(
        content,
        text="What would you like to do?",
        font=("Segoe UI", 18, "bold"),
        text_color=TEXT
    ).pack(pady=(10, 25))

    buttons = ctk.CTkFrame(
        content,
        fg_color="transparent"
    )
    buttons.pack()

    def create_action_button(text, command, row, column):

        button = ctk.CTkButton(
            buttons,
            text=text,
            width=250,
            height=55,
            corner_radius=14,
            fg_color=CARD,
            hover_color=PURPLE,
            text_color=TEXT,
            font=("Segoe UI", 13),
            command=command
        )

        button.grid(
            row=row,
            column=column,
            padx=10,
            pady=10
        )

    create_action_button(
        "＋  Add Expense",
        lambda: add_expense_window(user_id),
        0, 0
    )

    create_action_button(
        "◷  View Expenses",
        lambda: view_expenses_window(user_id),
        0, 1
    )

    create_action_button(
        "✎  Update Expense",
        lambda: update_expense_window(user_id),
        1, 0
    )

    create_action_button(
        "⌫  Delete Expense",
        lambda: delete_expense_window(user_id),
        1, 1
    )

    create_action_button(
        "₹  Set Monthly Budget",
        lambda: budget_window(user_id),
        2, 0
    )

    create_action_button(
        "♡  Budget Status",
        lambda: budget_status_window(user_id),
        2, 1
    )

    create_action_button(
        "▣  Expense Summary",
        lambda: summary_window(user_id),
        3, 0
    )


# ---------------- ADD EXPENSE ----------------

def add_expense_window(user_id):

    window = ctk.CTkToplevel(app)
    window.title("Add Expense")
    window.geometry("400x450")
    window.configure(fg_color=BG)

    ctk.CTkLabel(
        window,
        text="Add Expense",
        font=("Segoe UI", 22, "bold")
    ).pack(pady=30)

    amount_entry = ctk.CTkEntry(
        window,
        width=280,
        placeholder_text="Amount"
    )
    amount_entry.pack(pady=10)

    category_entry = ctk.CTkEntry(
        window,
        width=280,
        placeholder_text="Category"
    )
    category_entry.pack(pady=10)

    description_entry = ctk.CTkEntry(
        window,
        width=280,
        placeholder_text="Description"
    )
    description_entry.pack(pady=10)

    def save():

        try:
            amount = float(amount_entry.get())
            category = category_entry.get()
            description = description_entry.get()

            if not category:
                messagebox.showwarning(
                    "Missing Information",
                    "Enter a category."
                )
                return

            add_expense(
                user_id,
                amount,
                category,
                description
            )

            messagebox.showinfo(
                "Success",
                "Expense added successfully!"
            )

            window.destroy()

        except ValueError:
            messagebox.showerror(
                "Invalid Amount",
                "Please enter a valid amount."
            )

    ctk.CTkButton(
        window,
        text="Save Expense",
        width=280,
        fg_color=PURPLE,
        hover_color=HOVER,
        command=save
    ).pack(pady=25)


# ---------------- VIEW EXPENSES ----------------

def view_expenses_window(user_id):

    window = ctk.CTkToplevel(app)
    window.title("Your Expenses")
    window.geometry("700x500")
    window.configure(fg_color=BG)

    ctk.CTkLabel(
        window,
        text="Your Expenses",
        font=("Segoe UI", 22, "bold")
    ).pack(pady=25)

    expenses = get_expenses(user_id)

    if not expenses:

        ctk.CTkLabel(
            window,
            text="No expenses found.",
            text_color=MUTED
        ).pack(pady=30)

        return

    for expense in expenses:

        expense_id, amount, category, description, expense_date = expense

        text = (
            f"#{expense_id}   ₹{amount}   "
            f"{category}   {description}   "
            f"{expense_date}"
        )

        ctk.CTkLabel(
            window,
            text=text,
            font=("Segoe UI", 12),
            text_color=TEXT
        ).pack(anchor="w", padx=30, pady=5)


# ---------------- DELETE EXPENSE ----------------

def delete_expense_window(user_id):

    window = ctk.CTkToplevel(app)
    window.title("Delete Expense")
    window.geometry("400x300")
    window.configure(fg_color=BG)

    ctk.CTkLabel(
        window,
        text="Delete Expense",
        font=("Segoe UI", 22, "bold")
    ).pack(pady=30)

    expense_entry = ctk.CTkEntry(
        window,
        width=280,
        placeholder_text="Expense ID"
    )
    expense_entry.pack(pady=15)

    def delete():

        try:
            expense_id = int(expense_entry.get())

            result = delete_expense(
                expense_id,
                user_id
            )

            if result:
                messagebox.showinfo(
                    "Success",
                    "Expense deleted successfully!"
                )
                window.destroy()
            else:
                messagebox.showwarning(
                    "Not Found",
                    "Expense not found."
                )

        except ValueError:
            messagebox.showerror(
                "Invalid ID",
                "Enter a valid expense ID."
            )

    ctk.CTkButton(
        window,
        text="Delete",
        width=280,
        fg_color="#7C3AED",
        hover_color="#A855F7",
        command=delete
    ).pack(pady=20)


# ---------------- UPDATE EXPENSE ----------------

def update_expense_window(user_id):

    window = ctk.CTkToplevel(app)
    window.title("Update Expense")
    window.geometry("400x500")
    window.configure(fg_color=BG)

    ctk.CTkLabel(
        window,
        text="Update Expense",
        font=("Segoe UI", 22, "bold")
    ).pack(pady=25)

    id_entry = ctk.CTkEntry(
        window,
        width=280,
        placeholder_text="Expense ID"
    )
    id_entry.pack(pady=8)

    amount_entry = ctk.CTkEntry(
        window,
        width=280,
        placeholder_text="New Amount"
    )
    amount_entry.pack(pady=8)

    category_entry = ctk.CTkEntry(
        window,
        width=280,
        placeholder_text="New Category"
    )
    category_entry.pack(pady=8)

    description_entry = ctk.CTkEntry(
        window,
        width=280,
        placeholder_text="New Description"
    )
    description_entry.pack(pady=8)

    def update():

        try:

            expense_id = int(id_entry.get())
            amount = float(amount_entry.get())
            category = category_entry.get()
            description = description_entry.get()

            result = update_expense(
                expense_id,
                user_id,
                amount,
                category,
                description
            )

            if result:
                messagebox.showinfo(
                    "Success",
                    "Expense updated successfully!"
                )
                window.destroy()
            else:
                messagebox.showwarning(
                    "Not Found",
                    "Expense not found."
                )

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter valid values."
            )

    ctk.CTkButton(
        window,
        text="Update",
        width=280,
        fg_color=PURPLE,
        hover_color=HOVER,
        command=update
    ).pack(pady=25)


# ---------------- BUDGET ----------------

def budget_window(user_id):

    window = ctk.CTkToplevel(app)
    window.title("Set Budget")
    window.geometry("400x300")
    window.configure(fg_color=BG)

    ctk.CTkLabel(
        window,
        text="Monthly Budget",
        font=("Segoe UI", 22, "bold")
    ).pack(pady=30)

    amount_entry = ctk.CTkEntry(
        window,
        width=280,
        placeholder_text="Budget Amount"
    )
    amount_entry.pack(pady=15)

    def save_budget():

        try:

            amount = float(amount_entry.get())
            today = date.today()

            set_budget(
                user_id,
                amount,
                today.month,
                today.year
            )

            messagebox.showinfo(
                "Success",
                "Budget saved successfully!"
            )

            window.destroy()

        except ValueError:

            messagebox.showerror(
                "Invalid Amount",
                "Enter a valid amount."
            )

    ctk.CTkButton(
        window,
        text="Save Budget",
        width=280,
        fg_color=PURPLE,
        hover_color=HOVER,
        command=save_budget
    ).pack(pady=20)


# ---------------- BUDGET STATUS ----------------

def budget_status_window(user_id):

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

    window = ctk.CTkToplevel(app)
    window.title("Budget Status")
    window.geometry("450x350")
    window.configure(fg_color=BG)

    ctk.CTkLabel(
        window,
        text="Budget Status",
        font=("Segoe UI", 22, "bold")
    ).pack(pady=30)

    ctk.CTkLabel(
        window,
        text=f"Monthly Budget   ₹{budget:.2f}",
        font=("Segoe UI", 14)
    ).pack(pady=8)

    ctk.CTkLabel(
        window,
        text=f"Total Spent      ₹{spent:.2f}",
        font=("Segoe UI", 14)
    ).pack(pady=8)

    ctk.CTkLabel(
        window,
        text=f"Remaining        ₹{remaining:.2f}",
        font=("Segoe UI", 14, "bold"),
        text_color=HOVER
    ).pack(pady=15)


# ---------------- SUMMARY ----------------

def summary_window(user_id):

    count, total, highest, average = get_expense_summary(
        user_id
    )

    window = ctk.CTkToplevel(app)
    window.title("Expense Summary")
    window.geometry("450x400")
    window.configure(fg_color=BG)

    ctk.CTkLabel(
        window,
        text="Expense Summary",
        font=("Segoe UI", 22, "bold")
    ).pack(pady=30)

    data = [
        ("Total Expenses", f"₹{total:.2f}"),
        ("Number of Expenses", str(count)),
        ("Highest Expense", f"₹{highest:.2f}"),
        ("Average Expense", f"₹{average:.2f}")
    ]

    for label, value in data:

        ctk.CTkLabel(
            window,
            text=f"{label}:  {value}",
            font=("Segoe UI", 14),
            text_color=TEXT
        ).pack(pady=10)


# ---------------- START APP ----------------

show_login()

app.mainloop()