
import tkinter as tk
from tkinter import messagebox


class LoginView:

    def __init__(self, root, auth_controller):

        self.root = root
        self.auth_controller = auth_controller

        # Window settings
        self.root.title("Taxi Booking System")
        self.root.geometry("500x550")
        self.root.resizable(False, False)
        self.root.configure(bg="#f4f6f9")

        # Heading
        tk.Label(
            root,
            text="TAXI BOOKING SYSTEM",
            font=("Arial", 22, "bold"),
            bg="#f4f6f9",
            fg="#1e3a5f"
        ).pack(pady=(60, 10))

        tk.Label(
            root,
            text="Welcome! Login to continue",
            font=("Arial", 12),
            bg="#f4f6f9",
            fg="gray"
        ).pack(pady=10)

        # Login form
        form = tk.Frame(root, bg="#f4f6f9")
        form.pack(pady=30)

        # Email
        tk.Label(
            form,
            text="Email Address",
            font=("Arial", 11),
            bg="#f4f6f9"
        ).grid(row=0, column=0, sticky="w", pady=8)

        self.email_entry = tk.Entry(
            form,
            width=35,
            font=("Arial", 12)
        )
        self.email_entry.grid(row=1, column=0, pady=8)

        # Password
        tk.Label(
            form,
            text="Password",
            font=("Arial", 11),
            bg="#f4f6f9"
        ).grid(row=2, column=0, sticky="w", pady=8)

        self.password_entry = tk.Entry(
            form,
            width=35,
            font=("Arial", 12),
            show="*"
        )
        self.password_entry.grid(row=3, column=0, pady=8)

        # Login button
        tk.Button(
            root,
            text="LOGIN",
            font=("Arial", 12, "bold"),
            bg="#2563eb",
            fg="white",
            width=25,
            command=self.login
        ).pack(pady=20)

        # Register option
        tk.Button(
            root,
            text="Create New Account",
            font=("Arial", 10),
            bg="#f4f6f9",
            fg="#2563eb",
            bd=0,
            command=self.register
        ).pack()

    def login(self):

        email = self.email_entry.get().strip()
        password = self.password_entry.get()

        # Check empty fields
        if not email or not password:
            messagebox.showerror(
                "Login Error",
                "Please enter your email and password."
            )
            return

        # Authenticate user
        user = self.auth_controller.login_user(
            email,
            password
        )

        if user:

            messagebox.showinfo(
                "Login Successful",
                f"Welcome, {user['name']}!\nRole: {user['role']}"
            )

            print("Logged-in User:", user)

        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid email or password."
            )

    def register(self):

        messagebox.showinfo(
            "Register",
            "Registration page will be connected next."
        )
