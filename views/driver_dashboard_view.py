
import tkinter as tk
from tkinter import messagebox, ttk

from controllers.driver_controller import DriverController
from controllers.profile_controller import ProfileController


class DriverDashboardView:

    def __init__(self, root, user, logout_callback):

        self.root = root
        self.user = user
        self.logout_callback = logout_callback

        self.root.title("TAXIGO - Driver Dashboard")
        self.root.geometry("1100x700")
        self.root.resizable(False, False)
        self.root.configure(bg="#f1f5f9")

        self.create_widgets()

    # ==============================
    # MAIN DASHBOARD
    # ==============================

    def create_widgets(self):

        sidebar = tk.Frame(
            self.root,
            bg="#101827",
            width=235
        )
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="🚕 TAXIGO",
            font=("Arial", 23, "bold"),
            bg="#101827",
            fg="white"
        ).pack(pady=(35, 8))

        tk.Label(
            sidebar,
            text="DRIVER PANEL",
            font=("Arial", 10, "bold"),
            bg="#101827",
            fg="#94a3b8"
        ).pack(pady=(0, 35))

        menu_items = [
            ("▦", "Dashboard"),
            ("🚕", "Assigned Trips"),
            ("✓", "My Trips"),
            ("●", "Availability"),
            ("👤", "My Profile")
        ]

        self.menu_frames = {}
        self.active_menu = "Dashboard"

        for icon, title in menu_items:

            menu = tk.Frame(
                sidebar,
                bg="#26364d" if title == "Dashboard" else "#101827",
                height=48,
                cursor="hand2"
            )
            menu.pack(fill="x", padx=15, pady=4)

            self.menu_frames[title] = menu

            icon_label = tk.Label(
                menu,
                text=icon,
                font=("Arial", 13),
                bg=menu["bg"],
                fg="white",
                cursor="hand2"
            )
            icon_label.pack(side="left", padx=(15, 12))

            text_label = tk.Label(
                menu,
                text=title,
                font=("Arial", 10, "bold"),
                bg=menu["bg"],
                fg="white",
                cursor="hand2"
            )
            text_label.pack(side="left")

            for widget in (menu, icon_label, text_label):
                widget.bind(
                    "<Button-1>",
                    lambda event, name=title: self.select_menu(name)
                )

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
            command=self.confirm_logout
        ).pack(
            side="bottom",
            fill="x",
            padx=22,
            pady=30,
            ipady=10
        )

        content = tk.Frame(
            self.root,
            bg="#f1f5f9"
        )
        content.pack(side="left", fill="both", expand=True)

        self.dashboard_frame = content

        # HEADER

        header = tk.Frame(
            content,
            bg="white",
            height=85
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        self.welcome_label = tk.Label(
            header,
            text=f"Welcome, {self.user['name']}!",
            font=("Arial", 21, "bold"),
            bg="white",
            fg="#1e293b"
        )
        self.welcome_label.pack(side="left", padx=30, pady=25)

        tk.Label(
            header,
            text="DRIVER ACCOUNT",
            font=("Arial", 9, "bold"),
            bg="white",
            fg="#64748b"
        ).pack(side="right", padx=30)

        # DASHBOARD TITLE

        tk.Label(
            content,
            text="Dashboard Overview",
            font=("Arial", 23, "bold"),
            bg="#f1f5f9",
            fg="#1e293b"
        ).pack(anchor="w", padx=30, pady=(25, 5))

        tk.Label(
            content,
            text="Monitor your trips and manage your driving activities.",
            font=("Arial", 10),
            bg="#f1f5f9",
            fg="#64748b"
        ).pack(anchor="w", padx=30)

        # STATISTICS

        stats_frame = tk.Frame(
            content,
            bg="#f1f5f9"
        )
        stats_frame.pack(fill="x", padx=20, pady=22)

        controller = DriverController()
        driver_id = self.user["user_id"]

        my_trips = controller.get_my_trips(driver_id)
        available_bookings = controller.get_assigned_trips()

        active_trips = [
            trip for trip in my_trips
            if trip["status"] == "Accepted"
        ]

        completed_trips = [
            trip for trip in my_trips
            if trip["status"] == "Completed"
        ]

        statistics = [
            ("🚕", "Available Bookings", len(available_bookings), "#2563eb"),
            ("◷", "Active Trips", len(active_trips), "#d97706"),
            ("✓", "Completed Trips", len(completed_trips), "#16a34a"),
            ("▣", "Total Trips", len(my_trips), "#7c3aed")
        ]

        self.stat_value_labels = []

        for index, item in enumerate(statistics):

            icon, title, value, color = item

            card = tk.Frame(
                stats_frame,
                bg="white",
                highlightbackground="#e2e8f0",
                highlightthickness=1,
                height=125
            )

            card.grid(
                row=0,
                column=index,
                padx=7,
                sticky="nsew"
            )

            card.grid_propagate(False)

            tk.Label(
                card,
                text=icon,
                font=("Arial", 19),
                bg="white",
                fg=color
            ).pack(anchor="w", padx=15, pady=(12, 2))

            value_label = tk.Label(
                card,
                text=str(value),
                font=("Arial", 21, "bold"),
                bg="white",
                fg="#1e293b"
            )
            value_label.pack(anchor="w", padx=15)

            self.stat_value_labels.append(value_label)

            tk.Label(
                card,
                text=title,
                font=("Arial", 9),
                bg="white",
                fg="#64748b"
            ).pack(anchor="w", padx=15)

            stats_frame.grid_columnconfigure(index, weight=1)

        # LOWER SECTION

        lower_frame = tk.Frame(
            content,
            bg="#f1f5f9"
        )
        lower_frame.pack(
            fill="both",
            expand=True,
            padx=27,
            pady=(0, 20)
        )

        availability_card = tk.Frame(
            lower_frame,
            bg="white",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )
        availability_card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        tk.Label(
            availability_card,
            text="Driver Availability",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#1e293b"
        ).pack(anchor="w", padx=20, pady=(22, 15))

        tk.Label(
            availability_card,
            text="Current Status",
            font=("Arial", 10),
            bg="white",
            fg="#64748b"
        ).pack(anchor="w", padx=20)

        self.availability_value_label = tk.Label(
            availability_card,
            text="Loading...",
            font=("Arial", 20, "bold"),
            bg="white",
            fg="#64748b"
        )
        self.availability_value_label.pack(
            anchor="w",
            padx=20,
            pady=8
        )

        tk.Label(
            availability_card,
            text="Manage your availability from the\n"
                 "Availability section in the sidebar.",
            font=("Arial", 9),
            bg="white",
            fg="#64748b",
            justify="left"
        ).pack(anchor="w", padx=20, pady=5)

        activity_card = tk.Frame(
            lower_frame,
            bg="white",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )
        activity_card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(10, 0)
        )

        tk.Label(
            activity_card,
            text="Recent Activity",
            font=("Arial", 15, "bold"),
            bg="white",
            fg="#1e293b"
        ).pack(anchor="w", padx=20, pady=(22, 15))

        self.activity_list_frame = tk.Frame(
            activity_card,
            bg="white"
        )
        self.activity_list_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=5
        )

        self.populate_recent_activity(my_trips)
        self.refresh_dashboard_availability()

    # ==============================
    # RECENT ACTIVITY
    # ==============================

    def populate_recent_activity(self, trips):

        for widget in self.activity_list_frame.winfo_children():
            widget.destroy()

        if not trips:

            tk.Label(
                self.activity_list_frame,
                text="No recent trips available.",
                font=("Arial", 10),
                bg="white",
                fg="#64748b"
            ).pack(anchor="w", pady=10)

            return

        for trip in trips[:3]:

            activity = tk.Frame(
                self.activity_list_frame,
                bg="#f8fafc",
                padx=12,
                pady=10
            )
            activity.pack(fill="x", pady=5)

            tk.Label(
                activity,
                text=f"Booking #{trip['booking_id']}",
                font=("Arial", 10, "bold"),
                bg="#f8fafc",
                fg="#1e293b"
            ).pack(anchor="w")

            tk.Label(
                activity,
                text=f"Passenger: {trip['passenger_name']}",
                font=("Arial", 9),
                bg="#f8fafc",
                fg="#475569"
            ).pack(anchor="w", pady=2)

            tk.Label(
                activity,
                text=f"Status: {trip['status']}",
                font=("Arial", 9, "bold"),
                bg="#f8fafc",
                fg="#16a34a" if trip["status"] == "Completed" else "#d97706"
            ).pack(anchor="w")

            tk.Label(
                activity,
                text=f"Drop-off: {trip['dropoff_address']}",
                font=("Arial", 9),
                bg="#f8fafc",
                fg="#64748b",
                wraplength=350,
                justify="left"
            ).pack(anchor="w", pady=(2, 0))

    # ==============================
    # DASHBOARD AVAILABILITY
    # ==============================

    def refresh_dashboard_availability(self):

        controller = DriverController()

        availability = controller.get_driver_availability(
            self.user["user_id"]
        )

        active_trip = controller.has_active_trip(
            self.user["user_id"]
        )

        if availability is None or active_trip is None:

            self.availability_value_label.config(
                text="Unknown",
                fg="#64748b"
            )
            return

        if active_trip:

            status = "Busy"
            color = "#d97706"

        elif availability:

            status = "Available"
            color = "#16a34a"

        else:

            status = "Unavailable"
            color = "#dc2626"

        self.availability_value_label.config(
            text=status,
            fg=color
        )

    # ==============================
    # LOGOUT
    # ==============================

    def confirm_logout(self):

        answer = messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?"
        )

        if answer:
            self.logout_callback()

    # ==============================
    # SIDEBAR MENU
    # ==============================

    def select_menu(self, selected_menu):

        self.active_menu = selected_menu

        for title, frame in self.menu_frames.items():

            if title == selected_menu:
                frame.configure(bg="#26364d")
            else:
                frame.configure(bg="#101827")

            for widget in frame.winfo_children():
                widget.configure(
                    bg="#26364d" if title == selected_menu else "#101827"
                )

        if selected_menu == "Assigned Trips":
            self.show_assigned_trips()

        elif selected_menu == "My Trips":
            self.show_my_trips()

        elif selected_menu == "Availability":
            self.show_availability()

        elif selected_menu == "Dashboard":
            self.show_dashboard()

        elif selected_menu == "My Profile":
            self.show_profile()

    # ==============================
    # MY PROFILE PAGE
    # ==============================

    def show_profile(self):

        if hasattr(self, "page_frame"):
            self.page_frame.destroy()

        self.dashboard_frame.pack_forget()

        # Retrieve license number from database
        controller = ProfileController()

        license_no = controller.get_driver_license(
            self.user["user_id"]
        )

        self.user["license_no"] = license_no

        # Main page
        self.page_frame = tk.Frame(
            self.root,
            bg="#f1f5f9"
        )
        self.page_frame.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Header
        header = tk.Frame(
            self.page_frame,
            bg="white",
            height=85
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="My Profile",
            font=("Arial", 21, "bold"),
            bg="white",
            fg="#1e293b"
        ).pack(side="left", padx=30, pady=25)

        # Scrollable content area
        content = tk.Frame(
            self.page_frame,
            bg="#f1f5f9"
        )
        content.pack(fill="both", expand=True)

        canvas = tk.Canvas(
            content,
            bg="#f1f5f9",
            highlightthickness=0
        )
        canvas.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(
            content,
            orient="vertical",
            command=canvas.yview
        )
        scrollbar.pack(side="right", fill="y")

        canvas.configure(yscrollcommand=scrollbar.set)

        # Frame inside canvas
        scroll_frame = tk.Frame(
            canvas,
            bg="#f1f5f9"
        )

        canvas_window = canvas.create_window(
            (0, 0),
            window=scroll_frame,
            anchor="nw"
        )

        # Update scroll region
        def update_scroll_region(event):
            canvas.configure(
                scrollregion=canvas.bbox("all")
            )

        def update_width(event):
            canvas.itemconfigure(
                canvas_window,
                width=event.width
            )

        scroll_frame.bind(
            "<Configure>",
            update_scroll_region
        )

        canvas.bind(
            "<Configure>",
            update_width
        )

        # Description
        tk.Label(
            scroll_frame,
            text="View and manage your driver account information.",
            font=("Arial", 11),
            bg="#f1f5f9",
            fg="#64748b"
        ).pack(
            anchor="w",
            padx=30,
            pady=(20, 15)
        )

        # Profile card
        card = tk.Frame(
            scroll_frame,
            bg="white",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )
        card.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(0, 25)
        )

        # Left panel
        left = tk.Frame(
            card,
            bg="#101827",
            width=250
        )
        left.pack(
            side="left",
            fill="y"
        )
        left.pack_propagate(False)

        tk.Label(
            left,
            text="👤",
            font=("Arial", 65),
            bg="#101827",
            fg="white"
        ).pack(pady=(55, 15))

        tk.Label(
            left,
            text=self.user.get("name", "Driver"),
            font=("Arial", 17, "bold"),
            bg="#101827",
            fg="white",
            wraplength=220
        ).pack(pady=8)

        tk.Label(
            left,
            text="DRIVER",
            font=("Arial", 11, "bold"),
            bg="#101827",
            fg="#60a5fa"
        ).pack()

        tk.Label(
            left,
            text=f"Driver ID: {self.user.get('user_id', 'N/A')}",
            font=("Arial", 10),
            bg="#101827",
            fg="#cbd5e1"
        ).pack(pady=25)

        # Right panel
        right = tk.Frame(
            card,
            bg="white"
        )
        right.pack(
            side="left",
            fill="both",
            expand=True,
            padx=30,
            pady=25
        )

        tk.Label(
            right,
            text="Personal Information",
            font=("Arial", 18, "bold"),
            bg="white",
            fg="#101827"
        ).pack(
            anchor="w",
            pady=(5, 15)
        )

        # Profile details
        self.create_profile_detail(
            right, "DRIVER ID", self.user.get("user_id")
        )

        self.create_profile_detail(
            right, "FULL NAME", self.user.get("name")
        )

        self.create_profile_detail(
            right, "EMAIL ADDRESS", self.user.get("email")
        )

        self.create_profile_detail(
            right, "PHONE NUMBER", self.user.get("phone")
        )

        self.create_profile_detail(
            right, "LICENSE NUMBER",
            self.user.get("license_no") or "Not available"
        )

        self.create_profile_detail(
            right, "ACCOUNT ROLE", self.user.get("role", "Driver")
        )

        # Edit Profile button
        tk.Button(
            right,
            text="✎  EDIT PROFILE",
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.show_profile_edit
        ).pack(
            anchor="w",
            pady=18,
            ipadx=15,
            ipady=9
        )

        # Mouse wheel scrolling
        def on_mousewheel(event):
            canvas.yview_scroll(
                int(-1 * (event.delta / 120)),
                "units"
            )

        canvas.bind(
            "<MouseWheel>",
            on_mousewheel
        )


    # ==============================
    # PROFILE INFORMATION ROW
    # ==============================

    def create_profile_detail(self, parent, label, value):

        frame = tk.Frame(
            parent,
            bg="#f8fafc",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )
        frame.pack(fill="x", pady=5)

        tk.Label(
            frame,
            text=label,
            font=("Arial", 9, "bold"),
            bg="#f8fafc",
            fg="#64748b"
        ).pack(anchor="w", padx=15, pady=(7, 2))

        tk.Label(
            frame,
            text=str(value if value not in (None, "") else "Not available"),
            font=("Arial", 10, "bold"),
            bg="#f8fafc",
            fg="#101827"
        ).pack(anchor="w", padx=15, pady=(2, 7))

    # ==============================
    # EDIT PROFILE PAGE
    # ==============================

    def show_profile_edit(self):

        if hasattr(self, "page_frame"):
            self.page_frame.destroy()

        self.page_frame = tk.Frame(
            self.root,
            bg="#f1f5f9"
        )
        self.page_frame.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Header
        header = tk.Frame(
            self.page_frame,
            bg="white",
            height=85
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Edit My Profile",
            font=("Arial", 21, "bold"),
            bg="white",
            fg="#1e293b"
        ).pack(side="left", padx=30, pady=25)

        # Scrollable area
        content = tk.Frame(
            self.page_frame,
            bg="#f1f5f9"
        )
        content.pack(fill="both", expand=True)

        canvas = tk.Canvas(
            content,
            bg="#f1f5f9",
            highlightthickness=0
        )
        canvas.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(
            content,
            orient="vertical",
            command=canvas.yview
        )
        scrollbar.pack(side="right", fill="y")

        canvas.configure(yscrollcommand=scrollbar.set)

        # Form card inside canvas
        form = tk.Frame(
            canvas,
            bg="white",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )

        form_window = canvas.create_window(
            (0, 0),
            window=form,
            anchor="nw"
        )

        def update_scroll_region(event):
            canvas.configure(
                scrollregion=canvas.bbox("all")
            )

        def update_form_width(event):
            canvas.itemconfigure(
                form_window,
                width=event.width
            )

        form.bind("<Configure>", update_scroll_region)
        canvas.bind("<Configure>", update_form_width)

        # Form heading
        tk.Label(
            form,
            text="Update Your Personal Information",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#101827"
        ).pack(anchor="w", padx=35, pady=(25, 10))

        tk.Label(
            form,
            text="Your changes will be saved to your driver account.",
            font=("Arial", 10),
            bg="white",
            fg="#64748b"
        ).pack(anchor="w", padx=35, pady=(0, 15))

        # Personal information fields
        self.profile_name_entry = self.create_profile_input(
            form,
            "Full Name",
            self.user.get("name", "")
        )

        self.profile_email_entry = self.create_profile_input(
            form,
            "Email Address",
            self.user.get("email", "")
        )

        self.profile_phone_entry = self.create_profile_input(
            form,
            "Phone Number",
            self.user.get("phone", "")
        )

        self.profile_license_entry = self.create_profile_input(
            form,
            "License Number",
            self.user.get("license_no", "")
        )

        # Buttons
        buttons = tk.Frame(
            form,
            bg="white"
        )
        buttons.pack(anchor="w", padx=35, pady=25)

        tk.Button(
            buttons,
            text="SAVE CHANGES",
            font=("Arial", 10, "bold"),
            bg="#16a34a",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.save_driver_profile
        ).pack(
            side="left",
            padx=(0, 12),
            ipadx=15,
            ipady=9
        )

        tk.Button(
            buttons,
            text="CANCEL",
            font=("Arial", 10, "bold"),
            bg="#64748b",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.show_profile
        ).pack(
            side="left",
            ipadx=15,
            ipady=9
        )

        # Mouse-wheel scrolling
        def on_mousewheel(event):
            canvas.yview_scroll(
                int(-1 * (event.delta / 120)),
                "units"
            )

        canvas.bind("<MouseWheel>", on_mousewheel)

    # ==============================
    # PROFILE INPUT FIELD
    # ==============================

    def create_profile_input(self, parent, label, value):

        frame = tk.Frame(
            parent,
            bg="white"
        )
        frame.pack(
            fill="x",
            padx=35,
            pady=7
        )

        tk.Label(
            frame,
            text=label,
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#334155"
        ).pack(anchor="w", pady=(0, 5))

        entry = tk.Entry(
            frame,
            font=("Arial", 11),
            relief="solid",
            bd=1
        )
        entry.pack(fill="x", ipady=7)

        entry.insert(0, value or "")

        return entry

    # ==============================
    # SAVE DRIVER PROFILE
    # ==============================

    def save_driver_profile(self):

        name = self.profile_name_entry.get().strip()
        email = self.profile_email_entry.get().strip()
        phone = self.profile_phone_entry.get().strip()
        license_no = self.profile_license_entry.get().strip()

        # Check empty fields

        if not name or not email or not phone or not license_no:

            messagebox.showwarning(
                "Missing Information",
                "Please fill in all fields."
            )
            return

        # Validate name

        if not all(
            char.isalpha() or char.isspace()
            for char in name
        ):

            messagebox.showwarning(
                "Invalid Name",
                "Name should contain only letters and spaces."
            )
            return

        # Validate email

        if (
            " " in email
            or "@" not in email
            or "." not in email
        ):

            messagebox.showwarning(
                "Invalid Email",
                "Please enter a valid email address."
            )
            return

        # Validate phone

        phone_digits = (
            phone[1:] if phone.startswith("+") else phone
        )

        if not phone_digits.isdigit():

            messagebox.showwarning(
                "Invalid Phone",
                "Phone number must contain digits only. "
                "An optional leading + is allowed."
            )
            return

        # Validate license number

        if " " in license_no:

            messagebox.showwarning(
                "Invalid License Number",
                "License number must not contain spaces."
            )
            return

        # Update database

        controller = ProfileController()

        result = controller.update_profile(
            self.user["user_id"],
            name,
            email,
            phone,
            license_no
        )

        if result == "success":

            # Update current user information

            self.user["name"] = name
            self.user["email"] = email
            self.user["phone"] = phone
            self.user["license_no"] = license_no

            # Update dashboard welcome message

            if hasattr(self, "welcome_label"):
                self.welcome_label.config(
                    text=f"Welcome, {name}!"
                )

            messagebox.showinfo(
                "Profile Updated",
                "Your driver profile has been updated successfully!"
            )

            self.show_profile()

        elif result == "email_or_license_exists":

            messagebox.showerror(
                "Duplicate Information",
                "This email address or license number is already registered. "
                "Please use different information."
            )

        elif result == "driver_not_found":

            messagebox.showerror(
                "Driver Not Found",
                "Your driver record could not be found in the database."
            )

        else:

            messagebox.showerror(
                "Update Failed",
                "Could not update your profile. Please try again."
            )

    # ==============================
    # AVAILABILITY PAGE
    # ==============================

    def show_availability(self):

        if hasattr(self, "page_frame"):
            self.page_frame.destroy()

        self.dashboard_frame.pack_forget()

        self.page_frame = tk.Frame(
            self.root,
            bg="#f1f5f9"
        )
        self.page_frame.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Header

        header = tk.Frame(
            self.page_frame,
            bg="white",
            height=85
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Driver Availability",
            font=("Arial", 21, "bold"),
            bg="white",
            fg="#1e293b"
        ).pack(side="left", padx=30, pady=25)

        # Description

        tk.Label(
            self.page_frame,
            text="Manage your availability to receive passenger bookings.",
            font=("Arial", 11),
            bg="#f1f5f9",
            fg="#64748b"
        ).pack(anchor="w", padx=30, pady=(25, 15))

        # Availability card

        card = tk.Frame(
            self.page_frame,
            bg="white",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )
        card.pack(
            fill="x",
            padx=30,
            pady=15
        )

        tk.Label(
            card,
            text="YOUR CURRENT STATUS",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#64748b"
        ).pack(pady=(30, 10))

        self.status_label = tk.Label(
            card,
            text="Loading...",
            font=("Arial", 27, "bold"),
            bg="white",
            fg="#64748b"
        )
        self.status_label.pack(pady=10)

        self.availability_description = tk.Label(
            card,
            text="",
            font=("Arial", 10),
            bg="white",
            fg="#64748b",
            wraplength=650,
            justify="center"
        )
        self.availability_description.pack(pady=10)

        # Buttons

        button_frame = tk.Frame(
            card,
            bg="white"
        )
        button_frame.pack(pady=(20, 30))

        self.available_button = tk.Button(
            button_frame,
            text="GO AVAILABLE",
            font=("Arial", 10, "bold"),
            bg="#16a34a",
            fg="white",
            activebackground="#15803d",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=lambda: self.change_availability(True),
            padx=20,
            pady=12
        )
        self.available_button.pack(side="left", padx=10)

        self.unavailable_button = tk.Button(
            button_frame,
            text="GO UNAVAILABLE",
            font=("Arial", 10, "bold"),
            bg="#dc2626",
            fg="white",
            activebackground="#b91c1c",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=lambda: self.change_availability(False),
            padx=20,
            pady=12
        )
        self.unavailable_button.pack(side="left", padx=10)

        # Refresh button

        tk.Button(
            card,
            text="REFRESH STATUS",
            font=("Arial", 9, "bold"),
            bg="#e2e8f0",
            fg="#1e293b",
            relief="flat",
            cursor="hand2",
            command=self.refresh_availability_page
        ).pack(pady=(0, 25), ipadx=15, ipady=7)

        self.refresh_availability_page()

    # ==============================
    # REFRESH AVAILABILITY PAGE
    # ==============================

    def refresh_availability_page(self):

        if not hasattr(self, "status_label"):
            return

        controller = DriverController()
        driver_id = self.user["user_id"]

        availability = controller.get_driver_availability(driver_id)
        active_trip = controller.has_active_trip(driver_id)

        if availability is None or active_trip is None:

            self.status_label.config(
                text="STATUS UNKNOWN",
                fg="#64748b"
            )

            self.availability_description.config(
                text="Unable to retrieve your availability. Please try again."
            )

            self.available_button.config(state="disabled")
            self.unavailable_button.config(state="disabled")
            return

        if active_trip:

            self.status_label.config(
                text="BUSY",
                fg="#d97706"
            )

            self.availability_description.config(
                text="You currently have an active passenger trip. "
                     "Complete the trip before becoming available again."
            )

            self.available_button.config(state="disabled")
            self.unavailable_button.config(state="disabled")

        elif availability:

            self.status_label.config(
                text="AVAILABLE",
                fg="#16a34a"
            )

            self.availability_description.config(
                text="You are available to accept new passenger bookings."
            )

            self.available_button.config(state="disabled")
            self.unavailable_button.config(state="normal")

        else:

            self.status_label.config(
                text="UNAVAILABLE",
                fg="#dc2626"
            )

            self.availability_description.config(
                text="You are currently unavailable for new passenger bookings. "
                     "Click the button below when you are ready to work."
            )

            self.available_button.config(state="normal")
            self.unavailable_button.config(state="disabled")

        self.refresh_dashboard_availability()

    # ==============================
    # CHANGE AVAILABILITY
    # ==============================

    def change_availability(self, new_status):

        if new_status:

            message = "Do you want to become available for new bookings?"

        else:

            message = "Do you want to become unavailable for new bookings?"

        answer = messagebox.askyesno(
            "Change Availability",
            message
        )

        if not answer:
            return

        controller = DriverController()

        result = controller.update_driver_availability(
            self.user["user_id"],
            new_status
        )

        if result == "success":

            messagebox.showinfo(
                "Availability Updated",
                "Your availability has been updated successfully."
            )

            self.refresh_availability_page()

        elif result == "active_trip":

            messagebox.showwarning(
                "Active Trip",
                "You cannot become available while you have an active trip."
            )

            self.refresh_availability_page()

        elif result == "driver_not_found":

            messagebox.showerror(
                "Driver Not Found",
                "Your driver account was not found."
            )

        else:

            messagebox.showerror(
                "Update Failed",
                "Unable to update your availability. Please try again."
            )

    # ==============================
    # ASSIGNED TRIPS
    # ==============================

    def show_assigned_trips(self):

        if hasattr(self, "page_frame"):
            self.page_frame.destroy()

        self.dashboard_frame.pack_forget()

        self.page_frame = tk.Frame(
            self.root,
            bg="#f1f5f9"
        )
        self.page_frame.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.driver_controller = DriverController()

        header = tk.Frame(
            self.page_frame,
            bg="white",
            height=85
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Assigned Trips",
            font=("Arial", 21, "bold"),
            bg="white",
            fg="#1e293b"
        ).pack(side="left", padx=30, pady=25)

        tk.Label(
            self.page_frame,
            text="Review passenger bookings and accept a trip.",
            font=("Arial", 11),
            bg="#f1f5f9",
            fg="#64748b"
        ).pack(anchor="w", padx=30, pady=(20, 10))

        trips = self.driver_controller.get_assigned_trips()

        tk.Label(
            self.page_frame,
            text=f"Available Bookings: {len(trips)}",
            font=("Arial", 14, "bold"),
            bg="#f1f5f9",
            fg="#2563eb"
        ).pack(anchor="w", padx=30, pady=10)

        container = tk.Frame(
            self.page_frame,
            bg="#f1f5f9"
        )
        container.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(5, 15)
        )

        canvas = tk.Canvas(
            container,
            bg="#f1f5f9",
            highlightthickness=0
        )

        scrollbar = ttk.Scrollbar(
            container,
            orient="vertical",
            command=canvas.yview
        )

        canvas.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        list_frame = tk.Frame(
            canvas,
            bg="#f1f5f9"
        )

        window_id = canvas.create_window(
            (0, 0),
            window=list_frame,
            anchor="nw"
        )

        list_frame.bind(
            "<Configure>",
            lambda event: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.bind(
            "<Configure>",
            lambda event: canvas.itemconfigure(
                window_id,
                width=event.width
            )
        )

        if not trips:

            tk.Label(
                list_frame,
                text="No pending bookings available.",
                font=("Arial", 14, "bold"),
                bg="white",
                fg="#64748b",
                padx=25,
                pady=30
            ).pack(fill="x", pady=10)

            return

        for trip in trips:

            card = tk.Frame(
                list_frame,
                bg="white",
                highlightbackground="#e2e8f0",
                highlightthickness=1
            )
            card.pack(fill="x", pady=8)

            tk.Label(
                card,
                text=f"BOOKING #{trip['booking_id']}",
                font=("Arial", 14, "bold"),
                bg="white",
                fg="#1e293b"
            ).pack(anchor="w", padx=20, pady=(15, 8))

            tk.Label(
                card,
                text=f"Passenger: {trip['passenger_name']}",
                font=("Arial", 10),
                bg="white",
                fg="#475569"
            ).pack(anchor="w", padx=20, pady=3)

            tk.Label(
                card,
                text=f"Phone: {trip['passenger_phone']}",
                font=("Arial", 10),
                bg="white",
                fg="#475569"
            ).pack(anchor="w", padx=20, pady=3)

            tk.Label(
                card,
                text=f"Pickup: {trip['pickup_address']}",
                font=("Arial", 10),
                bg="white",
                fg="#475569",
                wraplength=650,
                justify="left"
            ).pack(anchor="w", padx=20, pady=3)

            tk.Label(
                card,
                text=f"Drop-off: {trip['dropoff_address']}",
                font=("Arial", 10),
                bg="white",
                fg="#475569",
                wraplength=650,
                justify="left"
            ).pack(anchor="w", padx=20, pady=3)

            tk.Label(
                card,
                text=f"Status: {trip['status']}",
                font=("Arial", 10, "bold"),
                bg="white",
                fg="#d97706"
            ).pack(anchor="w", padx=20, pady=5)

            tk.Button(
                card,
                text="ACCEPT TRIP",
                font=("Arial", 10, "bold"),
                bg="#16a34a",
                fg="white",
                activebackground="#15803d",
                activeforeground="white",
                relief="flat",
                cursor="hand2",
                command=lambda booking_id=trip["booking_id"]:
                    self.choose_taxi_and_accept(booking_id)
            ).pack(
                anchor="w",
                padx=20,
                pady=(8, 15),
                ipadx=15,
                ipady=5
            )

    # ==============================
    # CHOOSE TAXI AND ACCEPT
    # ==============================

    def choose_taxi_and_accept(self, booking_id):

        taxis = self.driver_controller.get_available_taxis()

        if not taxis:

            messagebox.showwarning(
                "No Available Taxi",
                "There are currently no available taxis."
            )
            return

        dialog = tk.Toplevel(self.root)
        dialog.title("Select Taxi")
        dialog.geometry("400x250")
        dialog.resizable(False, False)
        dialog.configure(bg="white")
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(
            dialog,
            text="Choose Your Taxi",
            font=("Arial", 17, "bold"),
            bg="white",
            fg="#1e293b"
        ).pack(pady=(25, 10))

        tk.Label(
            dialog,
            text="Select an available taxi for this booking.",
            font=("Arial", 10),
            bg="white",
            fg="#64748b"
        ).pack(pady=5)

        taxi_options = [
            f"{taxi['plate_number']} - {taxi['model'] or 'Model not specified'}"
            for taxi in taxis
        ]

        taxi_var = tk.StringVar()

        taxi_dropdown = ttk.Combobox(
            dialog,
            textvariable=taxi_var,
            values=taxi_options,
            state="readonly",
            width=35
        )
        taxi_dropdown.pack(pady=15)

        taxi_dropdown.current(0)

        def confirm_accept():

            selected_index = taxi_dropdown.current()

            if selected_index < 0:
                messagebox.showwarning(
                    "Select Taxi",
                    "Please select a taxi."
                )
                return

            selected_taxi = taxis[selected_index]

            answer = messagebox.askyesno(
                "Confirm Trip",
                "Are you sure you want to accept this booking?"
            )

            if not answer:
                return

            result = self.driver_controller.accept_trip(
                booking_id,
                self.user["user_id"],
                selected_taxi["taxi_id"]
            )

            if result == "success":

                dialog.destroy()

                messagebox.showinfo(
                    "Trip Accepted",
                    "You have successfully accepted the passenger's booking!"
                )

                self.show_assigned_trips()

            elif result == "already_accepted":

                dialog.destroy()

                messagebox.showwarning(
                    "Booking Unavailable",
                    "Another driver may have already accepted this booking."
                )

                self.show_assigned_trips()

            elif result == "driver_not_found":

                dialog.destroy()

                messagebox.showerror(
                    "Driver Account Not Found",
                    "Your driver record was not found in the database. "
                    "Please contact the administrator."
                )

            elif result == "driver_unavailable":

                dialog.destroy()

                messagebox.showwarning(
                    "Driver Unavailable",
                    "You are currently unavailable for new trips."
                )

            elif result == "taxi_not_found" or result == "taxi_unavailable":

                dialog.destroy()

                messagebox.showwarning(
                    "Taxi Unavailable",
                    "This taxi is no longer available. "
                    "Please refresh and try again."
                )

                self.show_assigned_trips()

            elif result == "not_found":

                dialog.destroy()

                messagebox.showerror(
                    "Booking Not Found",
                    "This booking could not be found."
                )

                self.show_assigned_trips()

            elif result == "connection_error":

                messagebox.showerror(
                    "Database Connection Error",
                    "Could not connect to the database. "
                    "Please try again."
                )

            else:

                messagebox.showerror(
                    "Error",
                    "Unable to accept the booking. "
                    "Please check the terminal for details."
                )

        tk.Button(
            dialog,
            text="CONFIRM ACCEPT",
            command=confirm_accept,
            font=("Arial", 10, "bold"),
            bg="#16a34a",
            fg="white",
            relief="flat",
            cursor="hand2"
        ).pack(pady=10, ipadx=15, ipady=6)

    # ==============================
    # RETURN TO DASHBOARD
    # ==============================

    def show_dashboard(self):

        if hasattr(self, "page_frame"):
            self.page_frame.destroy()

        controller = DriverController()
        driver_id = self.user["user_id"]

        my_trips = controller.get_my_trips(driver_id)
        available_bookings = controller.get_assigned_trips()

        active_trips = [
            trip for trip in my_trips
            if trip["status"] == "Accepted"
        ]

        completed_trips = [
            trip for trip in my_trips
            if trip["status"] == "Completed"
        ]

        values = [
            len(available_bookings),
            len(active_trips),
            len(completed_trips),
            len(my_trips)
        ]

        for label, value in zip(self.stat_value_labels, values):
            label.config(text=str(value))

        self.populate_recent_activity(my_trips)
        self.refresh_dashboard_availability()

        self.dashboard_frame.pack(
            side="left",
            fill="both",
            expand=True
        )

    # ==============================
    # MY TRIPS
    # ==============================

    def show_my_trips(self):

        if hasattr(self, "page_frame"):
            self.page_frame.destroy()

        self.dashboard_frame.pack_forget()

        self.page_frame = tk.Frame(
            self.root,
            bg="#f1f5f9"
        )
        self.page_frame.pack(
            side="left",
            fill="both",
            expand=True
        )

        controller = DriverController()

        header = tk.Frame(
            self.page_frame,
            bg="white",
            height=85
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="My Trips",
            font=("Arial", 21, "bold"),
            bg="white",
            fg="#1e293b"
        ).pack(side="left", padx=30, pady=25)

        tk.Label(
            self.page_frame,
            text="View all passenger trips assigned to you.",
            font=("Arial", 11),
            bg="#f1f5f9",
            fg="#64748b"
        ).pack(anchor="w", padx=30, pady=(20, 10))

        driver_id = self.user["user_id"]
        trips = controller.get_my_trips(driver_id)

        tk.Label(
            self.page_frame,
            text=f"My Total Trips: {len(trips)}",
            font=("Arial", 14, "bold"),
            bg="#f1f5f9",
            fg="#2563eb"
        ).pack(anchor="w", padx=30, pady=10)

        container = tk.Frame(
            self.page_frame,
            bg="#f1f5f9"
        )
        container.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        canvas = tk.Canvas(
            container,
            bg="#f1f5f9",
            highlightthickness=0
        )

        scrollbar = ttk.Scrollbar(
            container,
            orient="vertical",
            command=canvas.yview
        )

        canvas.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        list_frame = tk.Frame(
            canvas,
            bg="#f1f5f9"
        )

        window_id = canvas.create_window(
            (0, 0),
            window=list_frame,
            anchor="nw"
        )

        list_frame.bind(
            "<Configure>",
            lambda event: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.bind(
            "<Configure>",
            lambda event: canvas.itemconfigure(
                window_id,
                width=event.width
            )
        )

        if not trips:

            tk.Label(
                list_frame,
                text="You haven't accepted any trips yet.",
                font=("Arial", 14, "bold"),
                bg="white",
                fg="#64748b",
                padx=25,
                pady=35
            ).pack(fill="x", pady=10)

            return

        for trip in trips:

            card = tk.Frame(
                list_frame,
                bg="white",
                highlightbackground="#e2e8f0",
                highlightthickness=1
            )
            card.pack(fill="x", pady=8)

            tk.Label(
                card,
                text=f"TRIP #{trip['booking_id']}",
                font=("Arial", 14, "bold"),
                bg="white",
                fg="#1e293b"
            ).pack(anchor="w", padx=20, pady=(15, 8))

            details = [
                ("Passenger", trip["passenger_name"]),
                ("Phone", trip["passenger_phone"]),
                ("Pickup", trip["pickup_address"]),
                ("Drop-off", trip["dropoff_address"]),
                ("Taxi Number", trip["plate_number"] or "Not assigned"),
                ("Taxi Model", trip["model"] or "Not specified"),
                ("Booking Status", trip["status"])
            ]

            for label, value in details:

                row = tk.Frame(card, bg="white")
                row.pack(fill="x", padx=20, pady=4)

                tk.Label(
                    row,
                    text=f"{label}:",
                    font=("Arial", 10, "bold"),
                    bg="white",
                    fg="#475569",
                    width=15,
                    anchor="w"
                ).pack(side="left")

                tk.Label(
                    row,
                    text=str(value),
                    font=("Arial", 10),
                    bg="white",
                    fg="#16a34a" if label == "Booking Status" else "#475569",
                    wraplength=500,
                    justify="left"
                ).pack(side="left", fill="x", expand=True)

            if trip["status"] == "Accepted":

                tk.Button(
                    card,
                    text="COMPLETE TRIP",
                    font=("Arial", 10, "bold"),
                    bg="#16a34a",
                    fg="white",
                    activebackground="#15803d",
                    activeforeground="white",
                    relief="flat",
                    cursor="hand2",
                    padx=15,
                    pady=8,
                    command=lambda bid=trip["booking_id"]:
                        self.complete_trip(bid)
                ).pack(anchor="w", padx=20, pady=(10, 15))

            tk.Frame(
                card,
                bg="white",
                height=10
            ).pack()

    # ==============================
    # COMPLETE TRIP
    # ==============================

    def complete_trip(self, booking_id):

        answer = messagebox.askyesno(
            "Complete Trip",
            f"Are you sure you want to complete Booking #{booking_id}?"
        )

        if not answer:
            return

        driver_id = self.user["user_id"]
        controller = DriverController()

        result = controller.complete_trip(booking_id, driver_id)

        if result == "success":

            messagebox.showinfo(
                "Trip Completed",
                "Trip completed successfully! The taxi and your driver account "
                "are now available for another trip."
            )

            self.show_my_trips()

        elif result == "not_found":

            messagebox.showerror(
                "Trip Not Found",
                "This trip was not found or does not belong to your account."
            )

        elif result == "invalid_status":

            messagebox.showwarning(
                "Cannot Complete Trip",
                "Only trips with Accepted status can be completed."
            )

            self.show_my_trips()

        else:

            messagebox.showerror(
                "Error",
                "Unable to complete the trip. Please check the terminal for details."
            )
