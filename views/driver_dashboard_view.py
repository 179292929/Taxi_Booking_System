
import tkinter as tk
from tkinter import messagebox


class DriverDashboardView:

    def __init__(self, root, user, logout_callback):

        self.root = root
        self.user = user
        self.logout_callback = logout_callback

        self.root.title("Taxi Booking System - Driver Dashboard")
        self.root.geometry("1100x700")
        self.root.resizable(False, False)
        self.root.configure(bg="#f1f5f9")

        self.create_widgets()

    def create_widgets(self):

        # Sidebar
        sidebar = tk.Frame(
            self.root,
            bg="#101827",
            width=240
        )
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="🚕 TAXIGO",
            font=("Arial", 22, "bold"),
            bg="#101827",
            fg="white"
        ).pack(pady=(35, 10))

        tk.Label(
            sidebar,
            text="DRIVER PANEL",
            font=("Arial", 10, "bold"),
            bg="#101827",
            fg="#94a3b8"
        ).pack(pady=(0, 35))

        # Main content
        content = tk.Frame(
            self.root,
            bg="#f1f5f9"
        )
        content.pack(side="left", fill="both", expand=True)

        # Header
        header = tk.Frame(
            content,
            bg="white",
            height=90
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text=f"Welcome, {self.user['name']}!",
            font=("Arial", 22, "bold"),
            bg="white",
            fg="#1e293b"
        ).pack(side="left", padx=30, pady=25)

        # Dashboard heading
        tk.Label(
            content,
            text="Driver Dashboard",
            font=("Arial", 24, "bold"),
            bg="#f1f5f9",
            fg="#1e293b"
        ).pack(anchor="w", padx=35, pady=(35, 10))

        tk.Label(
            content,
            text="Manage your trips and driving activities.",
            font=("Arial", 11),
            bg="#f1f5f9",
            fg="#64748b"
        ).pack(anchor="w", padx=35)

        # Dashboard cards
        cards_frame = tk.Frame(
            content,
            bg="#f1f5f9"
        )
        cards_frame.pack(fill="both", expand=True, padx=35, pady=30)

        features = [
            ("🚕", "Assigned Trips", "View your assigned bookings."),
            ("✓", "Accept Trips", "Accept available passenger bookings."),
            ("🏁", "Complete Trips", "Update your completed journeys."),
            ("●", "Availability", "Manage your driver availability.")
        ]

        for index, feature in enumerate(features):

            icon, title, description = feature

            row = index // 2
            column = index % 2

            card = tk.Frame(
                cards_frame,
                bg="white",
                highlightbackground="#e2e8f0",
                highlightthickness=1,
                width=330,
                height=180
            )

            card.grid(
                row=row,
                column=column,
                padx=12,
                pady=12,
                sticky="nsew"
            )

            card.grid_propagate(False)

            tk.Label(
                card,
                text=icon,
                font=("Arial", 25),
                bg="white"
            ).pack(anchor="w", padx=20, pady=(20, 5))

            tk.Label(
                card,
                text=title,
                font=("Arial", 15, "bold"),
                bg="white",
                fg="#1e293b"
            ).pack(anchor="w", padx=20)

            tk.Label(
                card,
                text=description,
                font=("Arial", 9),
                bg="white",
                fg="#64748b",
                wraplength=280
            ).pack(anchor="w", padx=20, pady=8)

        cards_frame.grid_columnconfigure(0, weight=1)
        cards_frame.grid_columnconfigure(1, weight=1)

        # Logout button
        tk.Button(
            sidebar,
            text="LOGOUT",
            font=("Arial", 11, "bold"),
            bg="#dc2626",
            fg="white",
            activebackground="#b91c1c",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.logout_callback
        ).pack(side="bottom", fill="x", padx=25, pady=30)
