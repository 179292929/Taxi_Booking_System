
import tkinter as tk
from tkinter import messagebox

from views.dashboard_view import DashboardView
from views.driver_dashboard_view import DriverDashboardView
from views.admin_dashboard_view import AdminDashboardView
from views.register_view import RegisterView
class LoginView:

    def __init__(self, root, auth_controller):

        self.root = root
        self.auth_controller = auth_controller

        # Window settings
        self.root.title("Taxi Booking System")
        self.root.geometry("600x720")
        self.root.resizable(False, False)
        self.root.configure(bg="#101827")

        # Main background
        main_frame = tk.Frame(
            root,
            bg="#101827"
        )
        main_frame.pack(fill="both", expand=True)

        # Logo / Brand
        tk.Label(
            main_frame,
            text="🚕",
            font=("Arial", 38),
            bg="#101827",
            fg="white"
        ).pack(pady=(25, 5))

        tk.Label(
            main_frame,
            text="TAXI BOOKING SYSTEM",
            font=("Arial", 21, "bold"),
            bg="#101827",
            fg="white"
        ).pack()

        tk.Label(
            main_frame,
            text="Your journey, our priority.",
            font=("Arial", 11),
            bg="#101827",
            fg="#94a3b8"
        ).pack(pady=(5, 20))

        # Login card
        card = tk.Frame(
            main_frame,
            bg="white",
            padx=40,
            pady=35,
            highlightbackground="#263b5b",
            highlightthickness=1
        )

        card.pack(
            padx=65,
            pady=(5, 15),
            fill="x"
        )

        tk.Label(
            card,
            text="Welcome Back!",
            font=("Arial", 22, "bold"),
            bg="white",
            fg="#172554"
        ).pack(anchor="w")

        tk.Label(
            card,
            text="Please login to your account",
            font=("Arial", 10),
            bg="white",
            fg="#64748b"
        ).pack(anchor="w", pady=(5, 25))

        # Email label
        tk.Label(
            card,
            text="EMAIL ADDRESS",
            font=("Arial", 9, "bold"),
            bg="white",
            fg="#334155"
        ).pack(anchor="w")

        # Email entry
        self.email_entry = tk.Entry(
            card,
            font=("Arial", 12),
            bg="#f1f5f9",
            fg="#1e293b",
            relief="flat",
            bd=0
        )
        self.email_entry.pack(fill="x", ipady=13, pady=(8, 22))

        # Password label
        tk.Label(
            card,
            text="PASSWORD",
            font=("Arial", 9, "bold"),
            bg="white",
            fg="#334155"
        ).pack(anchor="w")

        # Password entry
        self.password_entry = tk.Entry(
            card,
            font=("Arial", 12),
            bg="#f1f5f9",
            fg="#1e293b",
            relief="flat",
            bd=0,
            show="*"
        )
        self.password_entry.pack(fill="x", ipady=13, pady=(8, 22))

        # Login button
        tk.Button(
            card,
            text="LOGIN TO YOUR ACCOUNT",
            font=("Arial", 11, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            bd=0,
            cursor="hand2",
            command=self.login
        ).pack(fill="x", ipady=12)

        # Register section
        tk.Label(
            card,
            text="Don't have an account?",
            font=("Arial", 10),
            bg="white",
            fg="#64748b"
        ).pack(pady=(22, 5))

        tk.Button(
            card,
            text="CREATE NEW ACCOUNT",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#2563eb",
            activebackground="#eff6ff",
            activeforeground="#1d4ed8",
            relief="flat",
            bd=0,
            cursor="hand2",
            command=self.register
        ).pack()

        # Footer
        tk.Label(
            main_frame,
            text="© 2026 Taxi Booking System | Safe • Fast • Reliable",
            font=("Arial", 9),
            bg="#101827",
            fg="#64748b"
        ).pack(side="bottom", pady=18)

    # Login method

    # Login method
    def login(self):

        email = self.email_entry.get().strip()
        password = self.password_entry.get()

        if not email or not password:
            messagebox.showerror(
                "Login Error",
                "Please enter your email and password."
            )
            return

        user = self.auth_controller.login_user(
            email,
            password
        )

        if user:

            messagebox.showinfo(
                "Login Successful",
                f"Welcome, {user['name']}!"
            )

            # Clear login screen
            for widget in self.root.winfo_children():
                widget.destroy()

            # Open dashboard according to user role
            role = user['role']

            if role == "Passenger":

                DashboardView(
                    self.root,
                    user,
                    self.logout
                )

            elif role == "Driver":

                DriverDashboardView(
                    self.root,
                    user,
                    self.logout
                )

            elif role == "Administrator":

                AdminDashboardView(
                    self.root,
                    user,
                    self.logout
                )

            else:

                messagebox.showerror(
                    "Login Error",
                    "Unknown user role."
                )

                self.logout()

        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid email or password."
            )

    # Logout method
    def logout(self):

        for widget in self.root.winfo_children():
            widget.destroy()

        LoginView(
            self.root,
            self.auth_controller
        )

    # Register method
    def register(self):

        # Clear the login screen
        for widget in self.root.winfo_children():
            widget.destroy()

        # Open registration screen
        RegisterView(
            self.root,
            self.auth_controller,
            self.back_to_login
        )
    # Return to login screen
    def back_to_login(self):

        # Clear registration screen
        for widget in self.root.winfo_children():
            widget.destroy()

    # Open login screen again
        LoginView(
            self.root,
            self.auth_controller
        )
