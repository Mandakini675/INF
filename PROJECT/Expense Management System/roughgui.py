import customtkinter as ctk
from tkinter import messagebox

from database import login_user, register_user


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


app = ctk.CTk()
app.title("Expense Manager")
app.geometry("500x500")


def show_login():
    clear_screen()

    title = ctk.CTkLabel(
        app,
        text="Expense Manager",
        font=("Arial", 28, "bold")
    )
    title.pack(pady=30)

    username_entry = ctk.CTkEntry(
        app,
        placeholder_text="Username",
        width=300
    )
    username_entry.pack(pady=10)

    password_entry = ctk.CTkEntry(
        app,
        placeholder_text="Password",
        show="*",
        width=300
    )
    password_entry.pack(pady=10)

    def login():
        username = username_entry.get()
        password = password_entry.get()

        if not username or not password:
            messagebox.showwarning(
                "Warning",
                "Please enter username and password."
            )
            return

        user = login_user(username, password)

        if user:
            messagebox.showinfo(
                "Success",
                f"Welcome, {user[1]}!"
            )
            show_dashboard(user)
        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid username or password."
            )

    ctk.CTkButton(
        app,
        text="Login",
        width=300,
        command=login
    ).pack(pady=20)

    ctk.CTkButton(
        app,
        text="Create Account",
        width=300,
        fg_color="transparent",
        border_width=1,
        command=show_register
    ).pack(pady=10)


def show_register():
    clear_screen()

    title = ctk.CTkLabel(
        app,
        text="Create Account",
        font=("Arial", 28, "bold")
    )
    title.pack(pady=30)

    username_entry = ctk.CTkEntry(
        app,
        placeholder_text="Username",
        width=300
    )
    username_entry.pack(pady=10)

    email_entry = ctk.CTkEntry(
        app,
        placeholder_text="Email",
        width=300
    )
    email_entry.pack(pady=10)

    password_entry = ctk.CTkEntry(
        app,
        placeholder_text="Password",
        show="*",
        width=300
    )
    password_entry.pack(pady=10)

    def register():
        username = username_entry.get()
        email = email_entry.get()
        password = password_entry.get()

        if not username or not email or not password:
            messagebox.showwarning(
                "Warning",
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
        app,
        text="Register",
        width=300,
        command=register
    ).pack(pady=20)

    ctk.CTkButton(
        app,
        text="Back to Login",
        width=300,
        fg_color="transparent",
        border_width=1,
        command=show_login
    ).pack(pady=10)


def clear_screen():
    for widget in app.winfo_children():
        widget.destroy()


def show_dashboard(user):
    clear_screen()

    username = user[1]

    title = ctk.CTkLabel(
        app,
        text=f"Welcome, {username}!",
        font=("Arial", 28, "bold")
    )
    title.pack(pady=50)

    ctk.CTkLabel(
        app,
        text="Dashboard coming next..."
    ).pack()


show_login()

app.mainloop()