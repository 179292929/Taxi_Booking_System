
import tkinter as tk
from views.book_taxi_view import BookTaxiView
from views.my_bookings_view import MyBookingsView
from controllers.booking_controller import BookingController
from views.cancelled_bookings_view import CancelledBookingsView
from views.my_profile_view import MyProfileView

class DashboardView:

    def __init__(self, root, user, logout_callback):

        self.root = root
        self.user = user
        self.logout_callback = logout_callback

        # Window settings
        self.root.title("Taxi Booking System - Dashboard")
        self.root.geometry("1100x700")
        self.root.resizable(False, False)
        self.root.configure(bg="#f1f5f9")

        # Theme colours
        self.sidebar_color = "#101827"
        self.primary_color = "#2563eb"
        self.background_color = "#f1f5f9"
        self.text_color = "#1e293b"

        # Main layout
        self.create_sidebar()
        self.create_main_content()

    # ==================================
    # SIDEBAR
    # ==================================

    def create_sidebar(self):

        sidebar = tk.Frame(
            self.root,
            bg=self.sidebar_color,
            width=240
        )

        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        # Logo
        tk.Label(
            sidebar,
            text="🚕",
            font=("Arial", 35),
            bg=self.sidebar_color,
            fg="white"
        ).pack(pady=(30, 5))

        tk.Label(
            sidebar,
            text="TAXIGO",
            font=("Arial", 16, "bold"),
            bg=self.sidebar_color,
            fg="white"
        ).pack()

        tk.Label(
            sidebar,
            text="BOOK YOUR JOURNEY",
            font=("Arial", 8, "bold"),
            bg=self.sidebar_color,
            fg="#94a3b8"
        ).pack(pady=(5, 35))

        # Navigation heading
        tk.Label(
            sidebar,
            text="MAIN MENU",
            font=("Arial", 9, "bold"),
            bg=self.sidebar_color,
            fg="#64748b"
        ).pack(anchor="w", padx=25, pady=(0, 15))

        # Navigation buttons
        menu_items = [
            ("▦", "Dashboard"),
            ("▤", "My Bookings"),
            ("♙", "My Profile")
        ]

        
        for icon, item in menu_items:

            # Connect the Bookings menu to My Bookings page
            if item == "My Bookings" and self.user["role"] == "Passenger":
                action = self.open_my_bookings

            elif item == "My Profile":
                action = self.open_my_profile

            else:
                action = None

            tk.Button(
                sidebar,
                text=f"  {icon}   {item}",
                font=("Arial", 11),
                bg=self.sidebar_color,
                fg="#cbd5e1",
                activebackground="#26364d",
                activeforeground="white",
                relief="flat",
                bd=0,
                anchor="w",
                padx=25,
                pady=13,
                cursor="hand2",
                command=action
            ).pack(fill="x", padx=8, pady=3)

        # Bottom section
        tk.Frame(
            sidebar,
            bg="#334155",
            height=1
        ).pack(fill="x", padx=20, pady=(40, 20))

        tk.Label(
            sidebar,
            text=f"Logged in as\n{self.user['name']}",
            font=("Arial", 10, "bold"),
            bg=self.sidebar_color,
            fg="white",
            justify="left"
        ).pack(anchor="w", padx=25, pady=10)

        tk.Button(
            sidebar,
            text="↪   LOGOUT",
            font=("Arial", 11, "bold"),
            bg="#dc2626",
            fg="white",
            activebackground="#b91c1c",
            activeforeground="white",
            relief="flat",
            bd=0,
            cursor="hand2",
            command=self.logout_callback
        ).pack(side="bottom", fill="x", padx=18, pady=25, ipady=10)

    # ==================================
    # MAIN DASHBOARD
    # ==================================

    def create_main_content(self):

        main = tk.Frame(
            self.root,
            bg=self.background_color
        )

        main.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Top header
        header = tk.Frame(
            main,
            bg="white",
            height=75
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Dashboard",
            font=("Arial", 19, "bold"),
            bg="white",
            fg=self.text_color
        ).pack(side="left", padx=30, pady=20)

        tk.Label(
            header,
            text=f"● {self.user['role']}",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#16a34a"
        ).pack(side="right", padx=30)

        # Welcome section
        welcome = tk.Frame(
            main,
            bg=self.background_color
        )

        welcome.pack(fill="x", padx=30, pady=(30, 15))

        tk.Label(
            welcome,
            text=f"Welcome back, {self.user['name']}! 👋",
            font=("Arial", 23, "bold"),
            bg=self.background_color,
            fg=self.text_color
        ).pack(anchor="w")

        tk.Label(
            welcome,
            text="Here's an overview of your taxi booking system.",
            font=("Arial", 11),
            bg=self.background_color,
            fg="#64748b"
        ).pack(anchor="w", pady=8)

        # Statistics cards
        self.create_statistics(main)

        # Features section
        tk.Label(
            main,
            text="Quick Access",
            font=("Arial", 17, "bold"),
            bg=self.background_color,
            fg=self.text_color
        ).pack(anchor="w", padx=30, pady=(30, 10))

        self.create_dashboard_content(main)

    # ==================================
    # STATISTICS
    # ==================================


    def create_statistics(self, parent):

        stats_frame = tk.Frame(
            parent,
            bg=self.background_color
        )

        stats_frame.pack(fill="x", padx=20, pady=10)

        if self.user["role"] == "Passenger":

            # Retrieve passenger bookings from MySQL
            booking_controller = BookingController()

            bookings = booking_controller.get_passenger_bookings(
                self.user["user_id"]
            )

            total_bookings = len(bookings)

            completed_bookings = sum(
                1 for booking in bookings
                if booking["status"].lower() == "completed"
            )

            pending_bookings = sum(
                1 for booking in bookings
                if booking["status"].lower() == "pending"
            )

            stats = [
                ("Total Bookings", total_bookings, "#2563eb"),
                ("Completed Trips", completed_bookings, "#16a34a"),
                ("Pending Bookings", pending_bookings, "#f59e0b")
            ]

        elif self.user["role"] == "Driver":

            stats = [
                ("Assigned Trips", "—", "#2563eb"),
                ("Completed Trips", "—", "#16a34a"),
                ("Availability", "—", "#f59e0b")
            ]

        else:

            stats = [
                ("Total Users", "—", "#2563eb"),
                ("Total Drivers", "—", "#16a34a"),
                ("Total Bookings", "—", "#f59e0b")
            ]

        for index, (title, value, colour) in enumerate(stats):

            card = tk.Frame(
                stats_frame,
                bg="white",
                highlightbackground="#e2e8f0",
                highlightthickness=1,
                height=100
            )

            card.grid(
                row=0,
                column=index,
                padx=10,
                sticky="nsew"
            )

            card.grid_propagate(False)

            tk.Label(
                card,
                text=title,
                font=("Arial", 10),
                bg="white",
                fg="#64748b"
            ).pack(anchor="w", padx=15, pady=(15, 5))

            tk.Label(
                card,
                text=str(value),
                font=("Arial", 23, "bold"),
                bg="white",
                fg=colour
            ).pack(anchor="w", padx=15)

            stats_frame.grid_columnconfigure(
                index,
                weight=1
            )


    # ==================================
    # ROLE-BASED FEATURES
    # ==================================

    def create_dashboard_content(self, parent):

        role = self.user["role"]

        if role == "Passenger":

            features = [
                ("🚕", "Book a Taxi", "Find and book your ride."),
                ("📋", "My Bookings", "View your booking history."),
                ("✖", "Cancel Booking", "View your cancelled bookings."),
                ("♙", "My Profile", "View your personal information.")
            ]

        elif role == "Driver":

            features = [
                ("🚕", "Assigned Trips", "View your assigned trips."),
                ("✓", "Accept Trip", "Accept a passenger request."),
                ("🏁", "Complete Trip", "Update your trip status."),
                ("⚙", "Availability", "Manage your availability.")
            ]

        elif role == "Administrator":

            features = [
                ("👥", "Manage Users", "View and manage users."),
                ("🚕", "Manage Drivers", "Manage driver accounts."),
                ("🚘", "Manage Taxis", "Manage taxi information."),
                ("📋", "Manage Bookings", "Monitor all bookings.")
            ]

        else:
            features = []

        container = tk.Frame(
            parent,
            bg=self.background_color
        )

        container.pack(fill="x", padx=20, pady=5)

        for index, (icon, title, description) in enumerate(features):

            card = tk.Frame(
                container,
                bg="white",
                height=115,
                highlightbackground="#e2e8f0",
                highlightthickness=1
            )

            card.grid(
                row=index // 2,
                column=index % 2,
                padx=10,
                pady=10,
                sticky="nsew"
            )

            card.grid_propagate(False)

            tk.Label(
                card,
                text=icon,
                font=("Arial", 23),
                bg="white",
                fg=self.primary_color
            ).pack(side="left", padx=18)

            details = tk.Frame(
                card,
                bg="white"
            )

            details.pack(
                side="left",
                fill="both",
                expand=True,
                pady=22
            )

            tk.Label(
                details,
                text=title,
                font=("Arial", 12, "bold"),
                bg="white",
                fg=self.text_color
            ).pack(anchor="w")

            tk.Label(
                details,
                text=description,
                font=("Arial", 9),
                bg="white",
                fg="#64748b"
            ).pack(anchor="w", pady=5)

            # Make the entire card clickable
            if title == "Book a Taxi":

                action = self.open_book_taxi

            elif title == "My Bookings":

                action = self.open_my_bookings

            elif title == "Cancel Booking":

                action = self.open_cancelled_bookings

            elif title == "My Profile":
                action = self.open_my_profile

            else:
                action = None

            if action:

                widgets = [
                    card,
                    card.winfo_children()[0],
                    details
                ]

                widgets.extend(details.winfo_children())

                for widget in widgets:
                    widget.configure(cursor="hand2")
                    widget.bind(
                        "<Button-1>",
                        lambda event, callback=action: callback()
                    )

            container.grid_columnconfigure(
                index % 2,
                weight=1
            )

    # ==================================
    # BOOK TAXI NAVIGATION
    # ==================================

    def open_book_taxi(self):

        for widget in self.root.winfo_children():
            widget.destroy()

        BookTaxiView(
            self.root,
            self.user,
            self.back_to_dashboard
        )

    # ==================================
    # BACK TO DASHBOARD
    # ==================================

    def back_to_dashboard(self):

        for widget in self.root.winfo_children():
            widget.destroy()

        DashboardView(
            self.root,
            self.user,
            self.logout_callback
        )

    def open_my_bookings(self):

        for widget in self.root.winfo_children():
            widget.destroy()

        MyBookingsView(
            self.root,
            self.user,
            self.back_to_dashboard
        )

    def open_cancelled_bookings(self):

        for widget in self.root.winfo_children():
            widget.destroy()

        CancelledBookingsView(
            self.root,
            self.user,
            self.back_to_dashboard
        )

    def open_my_profile(self):

        for widget in self.root.winfo_children():
            widget.destroy()

        MyProfileView(
            self.root,
            self.user,
            self.back_to_dashboard
        )