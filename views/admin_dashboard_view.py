
import tkinter as tk
from tkinter import messagebox, ttk

from controllers.admin_controller import AdminController
from controllers.profile_controller import ProfileController


class AdminDashboardView:

    def __init__(self, root, user, logout_callback):

        self.root = root
        self.user = user
        self.logout_callback = logout_callback

        self.admin_controller = AdminController()
        self.profile_controller = ProfileController()
        self.root.title("TAXIGO - Admin Dashboard")
        self.root.geometry("1100x700")
        self.root.resizable(False, False)
        self.root.configure(bg="#f1f5f9")

        self.create_widgets()
        self.show_dashboard()

    # ---------------- MAIN LAYOUT ----------------

    def create_widgets(self):

        # Main container
        self.main_frame = tk.Frame(
            self.root,
            bg="#f1f5f9"
        )
        self.main_frame.pack(fill="both", expand=True)

        # Sidebar
        self.sidebar = tk.Frame(
            self.main_frame,
            bg="#101827",
            width=230
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Content area
        self.content_frame = tk.Frame(
            self.main_frame,
            bg="#f1f5f9"
        )
        self.content_frame.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.create_sidebar()

    # ---------------- SIDEBAR ----------------

    def create_sidebar(self):

        logo = tk.Label(
            self.sidebar,
            text="🚕 TAXIGO",
            font=("Arial", 23, "bold"),
            bg="#101827",
            fg="white"
        )
        logo.pack(pady=(30, 5))

        subtitle = tk.Label(
            self.sidebar,
            text="ADMIN PANEL",
            font=("Arial", 10, "bold"),
            bg="#101827",
            fg="#94a3b8"
        )
        subtitle.pack(pady=(0, 35))

        menu_items = [
            ("Dashboard", self.show_dashboard),
            ("Manage Users", self.show_manage_users),
            ("Manage Drivers", self.show_manage_drivers),
            ("Manage Taxis", self.show_manage_taxis),
            ("Manage Bookings", self.show_manage_bookings),
            ("My Profile", self.show_my_profile),
        ]

        for name, command in menu_items:

            button = tk.Button(
                self.sidebar,
                text="   " + name,
                font=("Arial", 11, "bold"),
                bg="#1e293b",
                fg="white",
                activebackground="#2563eb",
                activeforeground="white",
                relief="flat",
                anchor="w",
                padx=15,
                pady=13,
                cursor="hand2",
                command=command
            )
            button.pack(fill="x", padx=15, pady=5)

        # Logout button
        logout_button = tk.Button(
            self.sidebar,
            text="   Logout",
            font=("Arial", 11, "bold"),
            bg="#dc2626",
            fg="white",
            activebackground="#b91c1c",
            activeforeground="white",
            relief="flat",
            anchor="w",
            padx=15,
            pady=13,
            cursor="hand2",
            command=self.logout_callback
        )
        logout_button.pack(
            side="bottom",
            fill="x",
            padx=15,
            pady=25
        )

    # ---------------- DASHBOARD ----------------

    def show_dashboard(self):

        # Clear previous content
        for widget in self.content_frame.winfo_children():
            widget.destroy()

        # Header
        header = tk.Frame(
            self.content_frame,
            bg="white",
            height=90
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        heading = tk.Label(
            header,
            text="Dashboard Overview",
            font=("Arial", 22, "bold"),
            bg="white",
            fg="#101827"
        )
        heading.pack(side="left", padx=30, pady=25)

        refresh_button = tk.Button(
            header,
            text="↻ Refresh",
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            relief="flat",
            cursor="hand2",
            command=self.refresh_dashboard
        )
        refresh_button.pack(side="right", padx=30, pady=25)

        # Welcome message
        welcome = tk.Label(
            self.content_frame,
            text=f"Welcome back, {self.user['name']}!",
            font=("Arial", 17, "bold"),
            bg="#f1f5f9",
            fg="#1e293b"
        )
        welcome.pack(anchor="w", padx=30, pady=(30, 5))

        description = tk.Label(
            self.content_frame,
            text="Here is what's happening in your taxi booking system.",
            font=("Arial", 10),
            bg="#f1f5f9",
            fg="#64748b"
        )
        description.pack(anchor="w", padx=30)

        # Get statistics from database
        statistics = self.admin_controller.get_dashboard_statistics()

        if statistics is None:

            messagebox.showerror(
                "Database Error",
                "Unable to load dashboard statistics."
            )

            return

        # Statistics cards
        cards_frame = tk.Frame(
            self.content_frame,
            bg="#f1f5f9"
        )
        cards_frame.pack(
            fill="x",
            padx=20,
            pady=30
        )

        self.create_stat_card(
            cards_frame,
            "TOTAL USERS",
            statistics["total_users"],
            "#2563eb",
            0,
            0
        )

        self.create_stat_card(
            cards_frame,
            "TOTAL DRIVERS",
            statistics["total_drivers"],
            "#16a34a",
            0,
            1
        )

        self.create_stat_card(
            cards_frame,
            "TOTAL TAXIS",
            statistics["total_taxis"],
            "#7c3aed",
            1,
            0
        )

        self.create_stat_card(
            cards_frame,
            "TOTAL BOOKINGS",
            statistics["total_bookings"],
            "#d97706",
            1,
            1
        )

        # Additional information section
        info_frame = tk.Frame(
            self.content_frame,
            bg="white",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )
        info_frame.pack(
            fill="x",
            padx=30,
            pady=10
        )

        section_title = tk.Label(
            info_frame,
            text="Booking Summary",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#101827"
        )
        section_title.pack(anchor="w", padx=20, pady=(20, 15))

        summary_text = (
            f"Total Passengers: {statistics['total_passengers']}\n\n"
            f"Pending Bookings: {statistics['pending_bookings']}\n\n"
            f"Total Bookings: {statistics['total_bookings']}"
        )

        summary = tk.Label(
            info_frame,
            text=summary_text,
            font=("Arial", 12),
            bg="white",
            fg="#475569",
            justify="left"
        )
        summary.pack(anchor="w", padx=20, pady=(0, 20))

    # ---------------- STATISTIC CARD ----------------

    def create_stat_card(self, parent, title, value, color, row, column):

        card = tk.Frame(
            parent,
            bg="white",
            width=350,
            height=130,
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )

        card.grid(
            row=row,
            column=column,
            padx=10,
            pady=10,
            sticky="nsew"
        )

        card.grid_propagate(False)

        # Colored top border
        top_border = tk.Frame(
            card,
            bg=color,
            height=5
        )
        top_border.pack(fill="x")

        title_label = tk.Label(
            card,
            text=title,
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#64748b"
        )
        title_label.pack(anchor="w", padx=20, pady=(18, 5))

        value_label = tk.Label(
            card,
            text=str(value),
            font=("Arial", 25, "bold"),
            bg="white",
            fg=color
        )
        value_label.pack(anchor="w", padx=20)

    # ---------------- REFRESH ----------------

    def refresh_dashboard(self):

        self.show_dashboard()


    # ---------------- MANAGE USERS ----------------

    def show_manage_users(self):

        for widget in self.content_frame.winfo_children():
            widget.destroy()

        # Header
        header = tk.Frame(self.content_frame, bg="white", height=85)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Manage Users",
            font=("Arial", 22, "bold"),
            bg="white",
            fg="#101827"
        ).pack(side="left", padx=30, pady=22)

        # Search and filter section
        filter_frame = tk.Frame(
            self.content_frame,
            bg="#f1f5f9"
        )
        filter_frame.pack(fill="x", padx=25, pady=20)

        tk.Label(
            filter_frame,
            text="Search:",
            font=("Arial", 11, "bold"),
            bg="#f1f5f9",
            fg="#334155"
        ).pack(side="left", padx=(0, 8))

        self.user_search = tk.Entry(
            filter_frame,
            font=("Arial", 11),
            width=27,
            relief="solid",
            bd=1
        )
        self.user_search.pack(side="left", ipady=7)
        self.user_search.bind(
            "<KeyRelease>",
            lambda event: self.filter_users()
        )

        tk.Label(
            filter_frame,
            text="Role:",
            font=("Arial", 11, "bold"),
            bg="#f1f5f9",
            fg="#334155"
        ).pack(side="left", padx=(20, 8))

        self.role_filter = ttk.Combobox(
            filter_frame,
            values=[
                "All",
                "Passenger",
                "Driver",
                "Administrator"
            ],
            state="readonly",
            width=16,
            font=("Arial", 10)
        )
        self.role_filter.set("All")
        self.role_filter.pack(side="left", ipady=5)
        self.role_filter.bind(
            "<<ComboboxSelected>>",
            lambda event: self.filter_users()
        )

        refresh_button = tk.Button(
            filter_frame,
            text="Refresh",
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.load_users
        )
        refresh_button.pack(side="right", padx=5, ipady=6, ipadx=12)

        # User table
        table_frame = tk.Frame(
            self.content_frame,
            bg="white"
        )
        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 15)
        )

        columns = (
            "user_id",
            "name",
            "email",
            "phone",
            "role"
        )

        self.user_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=15
        )

        self.user_table.heading("user_id", text="User ID")
        self.user_table.heading("name", text="Full Name")
        self.user_table.heading("email", text="Email")
        self.user_table.heading("phone", text="Phone")
        self.user_table.heading("role", text="Role")

        self.user_table.column("user_id", width=70, anchor="center")
        self.user_table.column("name", width=150)
        self.user_table.column("email", width=210)
        self.user_table.column("phone", width=120)
        self.user_table.column("role", width=120, anchor="center")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.user_table.yview
        )

        self.user_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.user_table.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(10, 0),
            pady=10
        )

        scrollbar.pack(
            side="right",
            fill="y",
            padx=(0, 10),
            pady=10
        )

        # Double-click to view details
        self.user_table.bind(
            "<Double-1>",
            lambda event: self.view_user_details()
        )

        # Bottom action buttons
        action_frame = tk.Frame(
            self.content_frame,
            bg="#f1f5f9"
        )
        action_frame.pack(fill="x", padx=25, pady=(0, 20))

        tk.Button(
            action_frame,
            text="View Details",
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.view_user_details
        ).pack(side="left", padx=5, ipadx=12, ipady=8)

        tk.Button(
            action_frame,
            text="Delete Selected User",
            font=("Arial", 10, "bold"),
            bg="#dc2626",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.delete_selected_user
        ).pack(side="left", padx=5, ipadx=12, ipady=8)

        self.load_users()

    # ---------------- LOAD USERS ----------------

    def load_users(self):

        users = self.admin_controller.get_all_users()

        if users is None:
            messagebox.showerror(
                "Database Error",
                "Unable to retrieve users from database."
            )
            return

        self.all_users = users
        self.filter_users()

    # ---------------- FILTER AND SEARCH USERS ----------------

    def filter_users(self):

        if not hasattr(self, "user_table"):
            return

        search_text = self.user_search.get().strip().lower()
        selected_role = self.role_filter.get()

        for item in self.user_table.get_children():
            self.user_table.delete(item)

        for user in getattr(self, "all_users", []):

            # Search by name, email or phone
            searchable_text = (
                str(user["name"]) + " " +
                str(user["email"]) + " " +
                str(user["phone"] or "")
            ).lower()

            if search_text not in searchable_text:
                continue

            # Filter by role
            if selected_role != "All":
                if user["role"] != selected_role:
                    continue

            self.user_table.insert(
                "",
                "end",
                values=(
                    user["user_id"],
                    user["name"],
                    user["email"],
                    user["phone"] or "",
                    user["role"]
                )
            )

    # ---------------- VIEW USER DETAILS ----------------

    def view_user_details(self):

        selected = self.user_table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a user first."
            )
            return

        values = self.user_table.item(
            selected[0],
            "values"
        )

        details = (
            f"User ID: {values[0]}\n\n"
            f"Name: {values[1]}\n\n"
            f"Email: {values[2]}\n\n"
            f"Phone: {values[3]}\n\n"
            f"Role: {values[4]}"
        )

        messagebox.showinfo(
            "User Details",
            details
        )

    # ---------------- DELETE SELECTED USER ----------------

    def delete_selected_user(self):

        selected = self.user_table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a user to delete."
            )
            return

        values = self.user_table.item(
            selected[0],
            "values"
        )

        user_id = int(values[0])
        user_name = values[1]

        confirm = messagebox.askyesno(
            "Confirm Deletion",
            f"Are you sure you want to delete {user_name}?\n\n"
            "This action cannot be undone."
        )

        if not confirm:
            return

        current_admin_id = self.user["user_id"]

        result = self.admin_controller.delete_user(
            user_id,
            current_admin_id
        )

        if result == "success":

            messagebox.showinfo(
                "Success",
                f"{user_name} has been deleted successfully."
            )

            self.load_users()

        elif result == "cannot_delete_self":

            messagebox.showwarning(
                "Action Not Allowed",
                "You cannot delete your own administrator account."
            )

        elif result == "has_bookings":

            messagebox.showwarning(
                "Cannot Delete User",
                "This user has existing booking records.\n\n"
                "To protect booking history, this user cannot be deleted."
            )

        elif result == "last_admin":

            messagebox.showwarning(
                "Action Not Allowed",
                "You cannot delete the last administrator account."
            )

        elif result == "not_found":

            messagebox.showerror(
                "User Not Found",
                "The selected user no longer exists."
            )

        else:

            messagebox.showerror(
                "Deletion Failed",
                "Something went wrong while deleting the user."
            )


    # ---------------- MANAGE DRIVERS ----------------


    # ---------------- MANAGE DRIVERS ----------------

    def show_manage_drivers(self):

        for widget in self.content_frame.winfo_children():
            widget.destroy()

        # Header
        header = tk.Frame(
            self.content_frame,
            bg="white",
            height=85
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Manage Drivers",
            font=("Arial", 22, "bold"),
            bg="white",
            fg="#101827"
        ).pack(side="left", padx=30, pady=22)

        # Search and filter
        filter_frame = tk.Frame(
            self.content_frame,
            bg="#f1f5f9"
        )
        filter_frame.pack(fill="x", padx=25, pady=20)

        tk.Label(
            filter_frame,
            text="Search:",
            font=("Arial", 11, "bold"),
            bg="#f1f5f9",
            fg="#334155"
        ).pack(side="left", padx=(0, 8))

        self.driver_search = tk.Entry(
            filter_frame,
            font=("Arial", 11),
            width=25,
            relief="solid",
            bd=1
        )
        self.driver_search.pack(side="left", ipady=7)

        self.driver_search.bind(
            "<KeyRelease>",
            lambda event: self.filter_drivers()
        )

        tk.Label(
            filter_frame,
            text="Availability:",
            font=("Arial", 11, "bold"),
            bg="#f1f5f9",
            fg="#334155"
        ).pack(side="left", padx=(15, 8))

        self.driver_availability_filter = ttk.Combobox(
            filter_frame,
            values=["All", "Available", "Unavailable"],
            state="readonly",
            width=14,
            font=("Arial", 10)
        )
        self.driver_availability_filter.set("All")
        self.driver_availability_filter.pack(side="left", ipady=5)

        self.driver_availability_filter.bind(
            "<<ComboboxSelected>>",
            lambda event: self.filter_drivers()
        )

        tk.Button(
            filter_frame,
            text="Refresh",
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.load_drivers
        ).pack(side="right", padx=5, ipady=6, ipadx=12)

        # Driver table
        table_frame = tk.Frame(
            self.content_frame,
            bg="white"
        )
        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 15)
        )

        columns = (
            "user_id",
            "name",
            "email",
            "phone",
            "license_no",
            "availability"
        )

        self.driver_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=15
        )

        self.driver_table.heading("user_id", text="Driver ID")
        self.driver_table.heading("name", text="Driver Name")
        self.driver_table.heading("email", text="Email")
        self.driver_table.heading("phone", text="Phone")
        self.driver_table.heading("license_no", text="License Number")
        self.driver_table.heading("availability", text="Availability")

        self.driver_table.column("user_id", width=65, anchor="center")
        self.driver_table.column("name", width=125)
        self.driver_table.column("email", width=165)
        self.driver_table.column("phone", width=100)
        self.driver_table.column("license_no", width=125)
        self.driver_table.column("availability", width=105, anchor="center")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.driver_table.yview
        )

        self.driver_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.driver_table.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(10, 0),
            pady=10
        )

        scrollbar.pack(
            side="right",
            fill="y",
            padx=(0, 10),
            pady=10
        )

        # Double-click to view driver details
        self.driver_table.bind(
            "<Double-1>",
            lambda event: self.view_driver_details()
        )

        # Action buttons
        action_frame = tk.Frame(
            self.content_frame,
            bg="#f1f5f9"
        )
        action_frame.pack(fill="x", padx=25, pady=(0, 20))

        tk.Button(
            action_frame,
            text="View Details",
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.view_driver_details
        ).pack(side="left", padx=5, ipadx=12, ipady=8)

        tk.Button(
            action_frame,
            text="Delete Driver",
            font=("Arial", 10, "bold"),
            bg="#dc2626",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.delete_selected_driver
        ).pack(side="left", padx=5, ipadx=12, ipady=8)

        self.load_drivers()

    # ---------------- LOAD DRIVERS ----------------

    def load_drivers(self):

        drivers = self.admin_controller.get_all_drivers()

        if drivers is None:
            messagebox.showerror(
                "Database Error",
                "Unable to retrieve driver records."
            )
            return

        self.all_drivers = drivers
        self.filter_drivers()

    # ---------------- FILTER DRIVERS ----------------

    def filter_drivers(self):

        if not hasattr(self, "driver_table"):
            return

        search_text = self.driver_search.get().strip().lower()
        selected_availability = self.driver_availability_filter.get()

        for item in self.driver_table.get_children():
            self.driver_table.delete(item)

        for driver in getattr(self, "all_drivers", []):

            searchable_text = (
                str(driver["name"]) + " " +
                str(driver["email"]) + " " +
                str(driver["phone"] or "") + " " +
                str(driver["license_no"])
            ).lower()

            if search_text not in searchable_text:
                continue

            is_available = driver["is_available"]

            if is_available in (1, True):
                availability = "Available"
            else:
                availability = "Unavailable"

            if (
                selected_availability != "All"
                and availability != selected_availability
            ):
                continue

            self.driver_table.insert(
                "",
                "end",
                values=(
                    driver["user_id"],
                    driver["name"],
                    driver["email"],
                    driver["phone"] or "",
                    driver["license_no"],
                    availability
                )
            )

    # ---------------- VIEW DRIVER DETAILS ----------------

    def view_driver_details(self):

        selected = self.driver_table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a driver first."
            )
            return

        values = self.driver_table.item(
            selected[0],
            "values"
        )

        details = (
            f"Driver ID: {values[0]}\n\n"
            f"Name: {values[1]}\n\n"
            f"Email: {values[2]}\n\n"
            f"Phone: {values[3]}\n\n"
            f"License Number: {values[4]}\n\n"
            f"Availability: {values[5]}"
        )

        messagebox.showinfo(
            "Driver Details",
            details
        )

    # ---------------- DELETE SELECTED DRIVER ----------------

    def delete_selected_driver(self):

        selected = self.driver_table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a driver to delete."
            )
            return

        values = self.driver_table.item(
            selected[0],
            "values"
        )

        driver_id = int(values[0])
        driver_name = values[1]

        confirm = messagebox.askyesno(
            "Confirm Deletion",
            f"Are you sure you want to delete driver {driver_name}?\n\n"
            "The driver's user account will also be deleted."
        )

        if not confirm:
            return

        result = self.admin_controller.delete_driver(driver_id)

        if result == "success":

            messagebox.showinfo(
                "Success",
                f"Driver {driver_name} has been deleted."
            )

            self.load_drivers()

        elif result == "has_bookings":

            messagebox.showwarning(
                "Cannot Delete Driver",
                "This driver has existing booking records.\n\n"
                "To protect booking history, this driver cannot be deleted."
            )

        elif result == "not_found":

            messagebox.showerror(
                "Driver Not Found",
                "The selected driver no longer exists."
            )

        else:

            messagebox.showerror(
                "Deletion Failed",
                "Unable to delete this driver. Check the terminal for details."
            )


    # ---------------- MANAGE TAXIS ----------------

    def show_manage_taxis(self):

        for widget in self.content_frame.winfo_children():
            widget.destroy()

        # Header
        header = tk.Frame(
            self.content_frame,
            bg="white",
            height=85
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Manage Taxis",
            font=("Arial", 22, "bold"),
            bg="white",
            fg="#101827"
        ).pack(side="left", padx=30, pady=22)

        # Search section
        filter_frame = tk.Frame(
            self.content_frame,
            bg="#f1f5f9"
        )
        filter_frame.pack(fill="x", padx=25, pady=20)

        tk.Label(
            filter_frame,
            text="Search:",
            font=("Arial", 11, "bold"),
            bg="#f1f5f9",
            fg="#334155"
        ).pack(side="left", padx=(0, 8))

        self.taxi_search = tk.Entry(
            filter_frame,
            font=("Arial", 11),
            width=30,
            relief="solid",
            bd=1
        )
        self.taxi_search.pack(side="left", ipady=7)

        self.taxi_search.bind(
            "<KeyRelease>",
            lambda event: self.filter_taxis()
        )

        tk.Button(
            filter_frame,
            text="Refresh",
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.load_taxis
        ).pack(side="right", padx=5, ipady=6, ipadx=12)

        # Taxi table
        table_frame = tk.Frame(
            self.content_frame,
            bg="white"
        )
        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 15)
        )

        columns = (
            "taxi_id",
            "plate_number",
            "model",
            "status"
        )

        self.taxi_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=15
        )

        self.taxi_table.heading("taxi_id", text="Taxi ID")
        self.taxi_table.heading("plate_number", text="Plate Number")
        self.taxi_table.heading("model", text="Taxi Model")
        self.taxi_table.heading("status", text="Status")

        self.taxi_table.column("taxi_id", width=80, anchor="center")
        self.taxi_table.column("plate_number", width=180)
        self.taxi_table.column("model", width=200)
        self.taxi_table.column("status", width=130, anchor="center")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.taxi_table.yview
        )

        self.taxi_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.taxi_table.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(10, 0),
            pady=10
        )

        scrollbar.pack(
            side="right",
            fill="y",
            padx=(0, 10),
            pady=10
        )

        self.taxi_table.bind(
            "<Double-1>",
            lambda event: self.edit_selected_taxi()
        )

        # Action buttons
        action_frame = tk.Frame(
            self.content_frame,
            bg="#f1f5f9"
        )
        action_frame.pack(fill="x", padx=25, pady=(0, 20))

        tk.Button(
            action_frame,
            text="Add Taxi",
            font=("Arial", 10, "bold"),
            bg="#16a34a",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.add_taxi_window
        ).pack(side="left", padx=5, ipadx=12, ipady=8)

        tk.Button(
            action_frame,
            text="Edit Selected",
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.edit_selected_taxi
        ).pack(side="left", padx=5, ipadx=12, ipady=8)

        tk.Button(
            action_frame,
            text="Delete Selected",
            font=("Arial", 10, "bold"),
            bg="#dc2626",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.delete_selected_taxi
        ).pack(side="left", padx=5, ipadx=12, ipady=8)

        self.load_taxis()

    # ---------------- LOAD TAXIS ----------------

    def load_taxis(self):

        taxis = self.admin_controller.get_all_taxis()

        if taxis is None:
            messagebox.showerror(
                "Database Error",
                "Unable to retrieve taxi records."
            )
            return

        self.all_taxis = taxis
        self.filter_taxis()

    # ---------------- FILTER TAXIS ----------------

    def filter_taxis(self):

        if not hasattr(self, "taxi_table"):
            return

        search_text = self.taxi_search.get().strip().lower()

        for item in self.taxi_table.get_children():
            self.taxi_table.delete(item)

        for taxi in getattr(self, "all_taxis", []):

            searchable_text = (
                str(taxi["plate_number"]) + " " +
                str(taxi["model"] or "") + " " +
                str(taxi["status"])
            ).lower()

            if search_text not in searchable_text:
                continue

            self.taxi_table.insert(
                "",
                "end",
                values=(
                    taxi["taxi_id"],
                    taxi["plate_number"],
                    taxi["model"] or "",
                    taxi["status"]
                )
            )

    # ---------------- ADD TAXI WINDOW ----------------

    def add_taxi_window(self):

        window = tk.Toplevel(self.root)
        window.title("Add New Taxi")
        window.geometry("420x350")
        window.resizable(False, False)
        window.configure(bg="#f1f5f9")
        window.transient(self.root)
        window.grab_set()

        tk.Label(
            window,
            text="Add New Taxi",
            font=("Arial", 20, "bold"),
            bg="#f1f5f9",
            fg="#101827"
        ).pack(pady=25)

        tk.Label(
            window,
            text="Plate Number",
            font=("Arial", 11, "bold"),
            bg="#f1f5f9"
        ).pack(anchor="w", padx=45)

        plate_entry = tk.Entry(
            window,
            font=("Arial", 12),
            width=32
        )
        plate_entry.pack(pady=(5, 15), ipady=5)

        tk.Label(
            window,
            text="Taxi Model",
            font=("Arial", 11, "bold"),
            bg="#f1f5f9"
        ).pack(anchor="w", padx=45)

        model_entry = tk.Entry(
            window,
            font=("Arial", 12),
            width=32
        )
        model_entry.pack(pady=(5, 20), ipady=5)

        def save_taxi():

            plate = plate_entry.get().strip()
            model = model_entry.get().strip()

            if not plate or not model:
                messagebox.showwarning(
                    "Validation",
                    "Please fill in all fields.",
                    parent=window
                )
                return

            result = self.admin_controller.add_taxi(
                plate,
                model
            )

            if result == "success":
                messagebox.showinfo(
                    "Success",
                    "Taxi added successfully.",
                    parent=window
                )
                window.destroy()
                self.load_taxis()

            elif result == "duplicate":
                messagebox.showerror(
                    "Duplicate Plate",
                    "This plate number is already registered.",
                    parent=window
                )

            else:
                messagebox.showerror(
                    "Error",
                    "Unable to add taxi.",
                    parent=window
                )

        tk.Button(
            window,
            text="Save Taxi",
            font=("Arial", 11, "bold"),
            bg="#16a34a",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=save_taxi
        ).pack(pady=10, ipadx=30, ipady=8)

    # ---------------- EDIT SELECTED TAXI ----------------

    def edit_selected_taxi(self):

        selected = self.taxi_table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a taxi to edit."
            )
            return

        values = self.taxi_table.item(
            selected[0],
            "values"
        )

        taxi_id = int(values[0])

        window = tk.Toplevel(self.root)
        window.title("Edit Taxi")
        window.geometry("420x400")
        window.resizable(False, False)
        window.configure(bg="#f1f5f9")
        window.transient(self.root)
        window.grab_set()

        tk.Label(
            window,
            text="Edit Taxi Details",
            font=("Arial", 20, "bold"),
            bg="#f1f5f9",
            fg="#101827"
        ).pack(pady=25)

        tk.Label(
            window,
            text="Plate Number",
            font=("Arial", 11, "bold"),
            bg="#f1f5f9"
        ).pack(anchor="w", padx=45)

        plate_entry = tk.Entry(
            window,
            font=("Arial", 12),
            width=32
        )
        plate_entry.insert(0, values[1])
        plate_entry.pack(pady=(5, 15), ipady=5)

        tk.Label(
            window,
            text="Taxi Model",
            font=("Arial", 11, "bold"),
            bg="#f1f5f9"
        ).pack(anchor="w", padx=45)

        model_entry = tk.Entry(
            window,
            font=("Arial", 12),
            width=32
        )
        model_entry.insert(0, values[2])
        model_entry.pack(pady=(5, 15), ipady=5)

        tk.Label(
            window,
            text="Taxi Status",
            font=("Arial", 11, "bold"),
            bg="#f1f5f9"
        ).pack(anchor="w", padx=45)

        status_box = ttk.Combobox(
            window,
            values=["Available", "Booked", "Maintenance"],
            state="readonly",
            width=29,
            font=("Arial", 11)
        )
        status_box.set(values[3])
        status_box.pack(pady=(5, 20), ipady=4)

        def save_changes():

            plate = plate_entry.get().strip()
            model = model_entry.get().strip()
            status = status_box.get()

            if not plate or not model or not status:
                messagebox.showwarning(
                    "Validation",
                    "Please fill in all fields.",
                    parent=window
                )
                return

            result = self.admin_controller.update_taxi(
                taxi_id,
                plate,
                model,
                status
            )

            if result == "success":
                messagebox.showinfo(
                    "Success",
                    "Taxi details updated successfully.",
                    parent=window
                )
                window.destroy()
                self.load_taxis()

            elif result == "duplicate":
                messagebox.showerror(
                    "Duplicate Plate",
                    "This plate number is already registered.",
                    parent=window
                )

            else:
                messagebox.showerror(
                    "Error",
                    "Unable to update taxi.",
                    parent=window
                )

        tk.Button(
            window,
            text="Save Changes",
            font=("Arial", 11, "bold"),
            bg="#2563eb",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=save_changes
        ).pack(pady=10, ipadx=25, ipady=8)

    # ---------------- DELETE SELECTED TAXI ----------------

    def delete_selected_taxi(self):

        selected = self.taxi_table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a taxi to delete."
            )
            return

        values = self.taxi_table.item(
            selected[0],
            "values"
        )

        taxi_id = int(values[0])
        plate_number = values[1]

        confirm = messagebox.askyesno(
            "Confirm Deletion",
            f"Are you sure you want to delete taxi {plate_number}?"
        )

        if not confirm:
            return

        result = self.admin_controller.delete_taxi(taxi_id)

        if result == "success":

            messagebox.showinfo(
                "Success",
                f"Taxi {plate_number} deleted successfully."
            )

            self.load_taxis()

        elif result == "has_bookings":

            messagebox.showwarning(
                "Cannot Delete Taxi",
                "This taxi is linked to existing booking records.\n\n"
                "To protect booking history, it cannot be deleted."
            )

        elif result == "not_found":

            messagebox.showerror(
                "Taxi Not Found",
                "The selected taxi no longer exists."
            )

        else:

            messagebox.showerror(
                "Deletion Failed",
                "Unable to delete this taxi. Check the terminal."
            )


    # ---------------- MANAGE BOOKINGS ----------------

    # ---------------- BOOKING SUMMARY CARD ----------------

    def create_booking_card(self, parent, title, value, color, column):

        card = tk.Frame(
            parent,
            bg="white",
            height=95,
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )

        card.grid(
            row=0,
            column=column,
            padx=7,
            sticky="nsew"
        )

        parent.grid_columnconfigure(column, weight=1)
        card.grid_propagate(False)

        tk.Frame(
            card,
            bg=color,
            width=5
        ).pack(side="left", fill="y")

        content = tk.Frame(card, bg="white")
        content.pack(side="left", padx=15, pady=12)

        tk.Label(
            content,
            text=title,
            font=("Arial", 9, "bold"),
            bg="white",
            fg="#64748b"
        ).pack(anchor="w")

        value_label = tk.Label(
            content,
            text=value,
            font=("Arial", 23, "bold"),
            bg="white",
            fg=color
        )
        value_label.pack(anchor="w", pady=(5, 0))

        return value_label
    
    def show_manage_bookings(self):

        # Clear previous content
        for widget in self.content_frame.winfo_children():
            widget.destroy()

        # Header
        header = tk.Frame(
            self.content_frame,
            bg="white",
            height=85
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Manage Bookings",
            font=("Arial", 22, "bold"),
            bg="white",
            fg="#101827"
        ).pack(side="left", padx=30, pady=22)

        # ---------------- BOOKING SUMMARY CARDS ----------------

        summary_frame = tk.Frame(
            self.content_frame,
            bg="#f1f5f9"
        )
        summary_frame.pack(fill="x", padx=20, pady=(20, 10))

        self.booking_total_label = self.create_booking_card(
            summary_frame, "TOTAL BOOKINGS", "0", "#2563eb", 0
        )

        self.booking_pending_label = self.create_booking_card(
            summary_frame, "PENDING", "0", "#d97706", 1
        )

        self.booking_accepted_label = self.create_booking_card(
            summary_frame, "ACCEPTED", "0", "#0891b2", 2
        )

        self.booking_completed_label = self.create_booking_card(
            summary_frame, "COMPLETED", "0", "#16a34a", 3
        )

        # Search and filter section
        filter_frame = tk.Frame(
            self.content_frame,
            bg="#f1f5f9"
        )
        filter_frame.pack(fill="x", padx=25, pady=20)

        tk.Label(
            filter_frame,
            text="Search:",
            font=("Arial", 10, "bold"),
            bg="#f1f5f9",
            fg="#334155"
        ).pack(side="left", padx=(0, 8))

        self.booking_search = tk.Entry(
            filter_frame,
            font=("Arial", 11),
            width=23,
            relief="solid",
            bd=1
        )
        self.booking_search.pack(side="left", ipady=7)

        self.booking_search.bind(
            "<KeyRelease>",
            lambda event: self.filter_bookings()
        )

        tk.Label(
            filter_frame,
            text="Status:",
            font=("Arial", 10, "bold"),
            bg="#f1f5f9",
            fg="#334155"
        ).pack(side="left", padx=(15, 8))

        self.booking_status_filter = ttk.Combobox(
            filter_frame,
            values=[
                "All",
                "Pending",
                "Accepted",
                "Completed",
                "Cancelled"
            ],
            state="readonly",
            width=13,
            font=("Arial", 10)
        )
        self.booking_status_filter.set("All")
        self.booking_status_filter.pack(side="left", ipady=5)

        self.booking_status_filter.bind(
            "<<ComboboxSelected>>",
            lambda event: self.filter_bookings()
        )

        tk.Button(
            filter_frame,
            text="Refresh",
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.load_bookings
        ).pack(side="right", padx=5, ipady=6, ipadx=12)

        # Booking table
        table_frame = tk.Frame(
            self.content_frame,
            bg="white"
        )
        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 15)
        )

        columns = (
            "booking_id",
            "passenger",
            "driver",
            "taxi",
            "pickup",
            "dropoff",
            "booking_time",
            "status"
        )

        self.booking_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=15
        )
        # Improve booking table appearance
        style = ttk.Style()

        style.configure(
            "Treeview",
            font=("Arial", 10),
            rowheight=35,
            background="white",
            fieldbackground="white",
            foreground="#334155"
        )

        style.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold"),
            background="#e2e8f0",
            foreground="#101827",
            padding=10
        )

        style.map(
            "Treeview",
            background=[("selected", "#bfdbfe")],
            foreground=[("selected", "#1e3a8a")]
        )
        self.booking_table.heading("booking_id", text="Booking ID")
        self.booking_table.heading("passenger", text="Passenger")
        self.booking_table.heading("driver", text="Driver")
        self.booking_table.heading("taxi", text="Taxi")
        self.booking_table.heading("pickup", text="Pickup Location")
        self.booking_table.heading("dropoff", text="Drop-off Location")
        self.booking_table.heading("booking_time", text="Booking Time")
        self.booking_table.heading("status", text="Status")

        self.booking_table.column(
            "booking_id", width=75, anchor="center"
        )
        self.booking_table.column("passenger", width=115)
        self.booking_table.column("driver", width=115)
        self.booking_table.column("taxi", width=110)
        self.booking_table.column("pickup", width=160)
        self.booking_table.column("dropoff", width=160)
        self.booking_table.column("booking_time", width=135)
        self.booking_table.column(
            "status", width=90, anchor="center"
        )

        # Vertical scrollbar
        vertical_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.booking_table.yview
        )

        # Horizontal scrollbar
        horizontal_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.booking_table.xview
        )

        self.booking_table.configure(
            yscrollcommand=vertical_scrollbar.set,
            xscrollcommand=horizontal_scrollbar.set
        )

        self.booking_table.pack(
            side="top",
            fill="both",
            expand=True,
            padx=(10, 0),
            pady=(10, 0)
        )

        vertical_scrollbar.pack(
            side="right",
            fill="y",
            padx=(0, 10),
            pady=(10, 0)
        )

        horizontal_scrollbar.pack(
            side="bottom",
            fill="x",
            padx=10,
            pady=(0, 10)
        )

        # Double-click to view booking details
        self.booking_table.bind(
            "<Double-1>",
            lambda event: self.view_booking_details()
        )
        # Colour-coded booking rows
        self.booking_table.tag_configure(
            "Pending",
            background="#fff7ed",
            foreground="#c2410c"
        )

        self.booking_table.tag_configure(
            "Accepted",
            background="#eff6ff",
            foreground="#1d4ed8"
        )

        self.booking_table.tag_configure(
            "Completed",
            background="#f0fdf4",
            foreground="#15803d"
        )

        self.booking_table.tag_configure(
            "Cancelled",
            background="#fef2f2",
            foreground="#dc2626"
        )
        # Bottom action buttons
        action_frame = tk.Frame(
            self.content_frame,
            bg="#f1f5f9"
        )
        action_frame.pack(
            fill="x",
            padx=25,
            pady=(0, 20)
        )

        tk.Button(
            action_frame,
            text="View Booking Details",
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.view_booking_details
        ).pack(
            side="left",
            padx=5,
            ipadx=12,
            ipady=8
        )

        self.load_bookings()

    # ---------------- LOAD BOOKINGS ----------------

    def load_bookings(self):

        bookings = self.admin_controller.get_all_bookings()

        if bookings is None:
            messagebox.showerror(
                "Database Error",
                "Unable to retrieve bookings from database."
            )
            return

        self.all_bookings = bookings

        total = len(bookings)
        pending = sum(1 for b in bookings if b["status"] == "Pending")
        accepted = sum(1 for b in bookings if b["status"] == "Accepted")
        completed = sum(1 for b in bookings if b["status"] == "Completed")

        self.booking_total_label.config(text=str(total))
        self.booking_pending_label.config(text=str(pending))
        self.booking_accepted_label.config(text=str(accepted))
        self.booking_completed_label.config(text=str(completed))

        self.filter_bookings()

    # ---------------- FILTER AND SEARCH BOOKINGS ----------------

    def filter_bookings(self):

        if not hasattr(self, "booking_table"):
            return

        search_text = self.booking_search.get().strip().lower()
        selected_status = self.booking_status_filter.get()

        # Clear existing table rows
        for item in self.booking_table.get_children():
            self.booking_table.delete(item)

        # Display matching bookings
        for booking in getattr(self, "all_bookings", []):

            booking_id = str(booking["booking_id"])
            passenger_name = str(booking["passenger_name"])

            searchable_text = (
                booking_id + " " + passenger_name
            ).lower()

            if search_text not in searchable_text:
                continue

            if (
                selected_status != "All"
                and booking["status"] != selected_status
            ):
                continue

            driver_name = booking["driver_name"] or "Not Assigned"

            if booking["plate_number"]:
                taxi_info = booking["plate_number"]
            else:
                taxi_info = "Not Assigned"

            booking_time = booking["booking_time"]

            self.booking_table.insert(
                "",
                "end",
                values=(
                    booking["booking_id"],
                    booking["passenger_name"],
                    driver_name,
                    taxi_info,
                    booking["pickup_address"],
                    booking["dropoff_address"],
                    str(booking_time),
                    booking["status"]
                ),
                tags=(booking["status"],)
            )

    # ---------------- VIEW BOOKING DETAILS ----------------

    def view_booking_details(self):

        selected = self.booking_table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a booking first."
            )
            return

        values = self.booking_table.item(
            selected[0],
            "values"
        )

        booking_id = int(values[0])

        booking = self.admin_controller.get_booking_details(
            booking_id
        )

        if booking is None:
            messagebox.showerror(
                "Error",
                "Unable to retrieve booking details."
            )
            return

        details = (
            f"BOOKING INFORMATION\n"
            f"------------------------------\n\n"
            f"Booking ID: {booking['booking_id']}\n"
            f"Booking Time: {booking['booking_time']}\n"
            f"Status: {booking['status']}\n\n"

            f"PASSENGER INFORMATION\n"
            f"------------------------------\n\n"
            f"Passenger ID: {booking['passenger_id']}\n"
            f"Name: {booking['passenger_name']}\n"
            f"Phone: {booking['passenger_phone'] or 'N/A'}\n\n"

            f"DRIVER INFORMATION\n"
            f"------------------------------\n\n"
            f"Driver ID: {booking['driver_id'] or 'Not Assigned'}\n"
            f"Name: {booking['driver_name'] or 'Not Assigned'}\n"
            f"Phone: {booking['driver_phone'] or 'Not Assigned'}\n\n"

            f"TAXI INFORMATION\n"
            f"------------------------------\n\n"
            f"Taxi ID: {booking['taxi_id'] or 'Not Assigned'}\n"
            f"Plate Number: {booking['plate_number'] or 'Not Assigned'}\n"
            f"Model: {booking['model'] or 'Not Assigned'}\n\n"

            f"JOURNEY INFORMATION\n"
            f"------------------------------\n\n"
            f"Pickup: {booking['pickup_address']}\n\n"
            f"Drop-off: {booking['dropoff_address']}"
        )

        messagebox.showinfo(
            f"Booking #{booking_id} Details",
            details
        )

    # ---------------- MY PROFILE ----------------

    def show_my_profile(self):

        # Clear previous content
        for widget in self.content_frame.winfo_children():
            widget.destroy()

        # Header
        header = tk.Frame(
            self.content_frame,
            bg="white",
            height=85
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="My Profile",
            font=("Arial", 22, "bold"),
            bg="white",
            fg="#101827"
        ).pack(side="left", padx=30, pady=22)

        # Profile content
        profile_frame = tk.Frame(
            self.content_frame,
            bg="#f1f5f9"
        )
        profile_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=25
        )

        # Left profile card
        left_card = tk.Frame(
            profile_frame,
            bg="#101827",
            width=260,
            height=350
        )
        left_card.pack(side="left", fill="y", padx=(0, 20))
        left_card.pack_propagate(False)

        tk.Label(
            left_card,
            text="👤",
            font=("Arial", 55),
            bg="#101827",
            fg="white"
        ).pack(pady=(45, 15))

        tk.Label(
            left_card,
            text=self.user["name"],
            font=("Arial", 17, "bold"),
            bg="#101827",
            fg="white",
            wraplength=220
        ).pack(pady=5)

        tk.Label(
            left_card,
            text="ADMINISTRATOR",
            font=("Arial", 10, "bold"),
            bg="#101827",
            fg="#93c5fd"
        ).pack(pady=5)

        tk.Label(
            left_card,
            text=f"Admin ID: {self.user['user_id']}",
            font=("Arial", 10),
            bg="#101827",
            fg="#cbd5e1"
        ).pack(pady=10)

        # Right information card
        right_card = tk.Frame(
            profile_frame,
            bg="white",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )
        right_card.pack(
            side="right",
            fill="both",
            expand=True
        )

        tk.Label(
            right_card,
            text="Personal Information",
            font=("Arial", 17, "bold"),
            bg="white",
            fg="#101827"
        ).pack(anchor="w", padx=30, pady=(30, 25))

        self.create_admin_profile_detail(
            right_card, "Full Name", self.user["name"]
        )

        self.create_admin_profile_detail(
            right_card, "Email Address", self.user["email"]
        )

        self.create_admin_profile_detail(
            right_card, "Phone Number", self.user.get("phone") or "Not provided"
        )

        self.create_admin_profile_detail(
            right_card, "Account Role", self.user["role"]
        )

        tk.Button(
            right_card,
            text="✎  Edit Profile",
            font=("Arial", 11, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            relief="flat",
            cursor="hand2",
            command=self.show_admin_profile_edit
        ).pack(anchor="w", padx=30, pady=25, ipadx=15, ipady=9)

    # ---------------- PROFILE INFORMATION ----------------

    def create_admin_profile_detail(self, parent, title, value):

        detail_frame = tk.Frame(
            parent,
            bg="white"
        )
        detail_frame.pack(
            fill="x",
            padx=30,
            pady=10
        )

        tk.Label(
            detail_frame,
            text=title,
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#64748b"
        ).pack(anchor="w")

        tk.Label(
            detail_frame,
            text=value,
            font=("Arial", 12),
            bg="white",
            fg="#1e293b"
        ).pack(anchor="w", pady=(5, 0))

        tk.Frame(
            parent,
            bg="#e2e8f0",
            height=1
        ).pack(fill="x", padx=30, pady=5)

    # ---------------- EDIT ADMIN PROFILE ----------------

    def show_admin_profile_edit(self):

        for widget in self.content_frame.winfo_children():
            widget.destroy()

        # Header
        header = tk.Frame(
            self.content_frame,
            bg="white",
            height=85
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Edit My Profile",
            font=("Arial", 22, "bold"),
            bg="white",
            fg="#101827"
        ).pack(side="left", padx=30, pady=22)

        # Form container
        form_frame = tk.Frame(
            self.content_frame,
            bg="white",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )
        form_frame.pack(
            fill="x",
            padx=60,
            pady=35
        )

        tk.Label(
            form_frame,
            text="Update Personal Information",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#101827"
        ).pack(anchor="w", padx=30, pady=(25, 20))

        # Name
        tk.Label(
            form_frame,
            text="Full Name",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#334155"
        ).pack(anchor="w", padx=30)

        self.admin_name_entry = tk.Entry(
            form_frame,
            font=("Arial", 12),
            relief="solid",
            bd=1
        )
        self.admin_name_entry.pack(
            fill="x", padx=30, pady=(5, 18), ipady=7
        )
        self.admin_name_entry.insert(0, self.user["name"])

        # Email
        tk.Label(
            form_frame,
            text="Email Address",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#334155"
        ).pack(anchor="w", padx=30)

        self.admin_email_entry = tk.Entry(
            form_frame,
            font=("Arial", 12),
            relief="solid",
            bd=1
        )
        self.admin_email_entry.pack(
            fill="x", padx=30, pady=(5, 18), ipady=7
        )
        self.admin_email_entry.insert(0, self.user["email"])

        # Phone
        tk.Label(
            form_frame,
            text="Phone Number",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#334155"
        ).pack(anchor="w", padx=30)

        self.admin_phone_entry = tk.Entry(
            form_frame,
            font=("Arial", 12),
            relief="solid",
            bd=1
        )
        self.admin_phone_entry.pack(
            fill="x", padx=30, pady=(5, 20), ipady=7
        )
        self.admin_phone_entry.insert(
            0, self.user.get("phone") or ""
        )

        # Buttons
        button_frame = tk.Frame(
            form_frame,
            bg="white"
        )
        button_frame.pack(anchor="w", padx=30, pady=(0, 25))

        tk.Button(
            button_frame,
            text="Save Changes",
            font=("Arial", 10, "bold"),
            bg="#16a34a",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.save_admin_profile
        ).pack(side="left", padx=(0, 10), ipadx=15, ipady=8)

        tk.Button(
            button_frame,
            text="Cancel",
            font=("Arial", 10, "bold"),
            bg="#64748b",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.show_my_profile
        ).pack(side="left", ipadx=15, ipady=8)

    # ---------------- SAVE ADMIN PROFILE ----------------

    def save_admin_profile(self):

        name = self.admin_name_entry.get().strip()
        email = self.admin_email_entry.get().strip()
        phone = self.admin_phone_entry.get().strip()

        # Validation
        if not name or not email or not phone:
            messagebox.showwarning(
                "Validation Error",
                "Please fill in all fields."
            )
            return

        if not all(part.isalpha() for part in name.split()):
            messagebox.showwarning(
                "Invalid Name",
                "Name should contain only letters and spaces."
            )
            return

        if " " in email or "@" not in email or "." not in email:
            messagebox.showwarning(
                "Invalid Email",
                "Please enter a valid email address."
            )
            return

        if not phone.lstrip("+").isdigit():
            messagebox.showwarning(
                "Invalid Phone",
                "Phone number should contain only digits and an optional +."
            )
            return

        # Update database
        result = self.profile_controller.update_profile(
            self.user["user_id"],
            name,
            email,
            phone
        )

        if result == "success":

            self.user["name"] = name
            self.user["email"] = email
            self.user["phone"] = phone

            messagebox.showinfo(
                "Success",
                "Your profile has been updated successfully."
            )

            self.show_my_profile()

        elif result == "email_exists":

            messagebox.showerror(
                "Email Already Exists",
                "This email address is already registered."
            )

        else:

            messagebox.showerror(
                "Update Failed",
                "Unable to update your profile. Please try again."
            )

    # ---------------- OTHER PAGES ----------------

    def show_placeholder(self, page_name):

        for widget in self.content_frame.winfo_children():
            widget.destroy()

        heading = tk.Label(
            self.content_frame,
            text=page_name,
            font=("Arial", 22, "bold"),
            bg="#f1f5f9",
            fg="#101827"
        )
        heading.pack(anchor="w", padx=30, pady=30)

        message = tk.Label(
            self.content_frame,
            text=f"{page_name} page will be implemented next.",
            font=("Arial", 13),
            bg="#f1f5f9",
            fg="#64748b"
        )
        message.pack(anchor="w", padx=30)
