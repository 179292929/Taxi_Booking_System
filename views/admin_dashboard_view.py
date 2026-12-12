import tkinter as tk


class AdminDashboardView:

    def __init__(self, root, user, logout_callback):

        self.root = root
        self.user = user
        self.logout_callback = logout_callback

        self.root.title("Taxi Booking System - Admin Dashboard")
        self.root.geometry("1100x700")
        self.root.resizable(False, False)
        self.root.configure(bg="#f1f5f9")

        self.create_widgets()

    def create_widgets(self):

        heading = tk.Label(
            self.root,
            text="ADMINISTRATOR DASHBOARD",
            font=("Arial", 24, "bold"),
            bg="#101827",
            fg="white",
            pady=30
        )
        heading.pack(fill="x")

        welcome = tk.Label(
            self.root,
            text=f"Welcome, {self.user['name']}!",
            font=("Arial", 18, "bold"),
            bg="#f1f5f9",
            fg="#1e293b"
        )
        welcome.pack(pady=40)

        logout_button = tk.Button(
            self.root,
            text="Logout",
            font=("Arial", 12, "bold"),
            bg="#dc2626",
            fg="white",
            command=self.logout_callback
        )
        logout_button.pack(pady=20)