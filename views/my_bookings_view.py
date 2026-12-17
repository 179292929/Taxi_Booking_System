
import tkinter as tk
from tkinter import ttk, messagebox

from controllers.booking_controller import BookingController


class MyBookingsView:

    def __init__(self, root, user, back_callback):

        self.root = root
        self.user = user
        self.back_callback = back_callback

        self.booking_controller = BookingController()

        self.root.title("Taxi Booking System - My Bookings")
        self.root.geometry("1100x700")
        self.root.configure(bg="#f1f5f9")

        self.create_widgets()
        self.load_bookings()

    def get_passenger_id(self):

        if isinstance(self.user, dict):
            return self.user.get("user_id")

        if hasattr(self.user, "get_user_id"):
            return self.user.get_user_id()

        return None

    # ==================================
    # MAIN INTERFACE
    # ==================================

    def create_widgets(self):

        # Header
        header = tk.Frame(
            self.root,
            bg="#101827",
            height=110
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        title_frame = tk.Frame(header, bg="#101827")
        title_frame.pack(side="left", padx=30, pady=20)

        tk.Label(
            title_frame,
            text="🚕  MY BOOKINGS",
            font=("Arial", 23, "bold"),
            bg="#101827",
            fg="white"
        ).pack(anchor="w")

        tk.Label(
            title_frame,
            text="Manage and track all your taxi rides.",
            font=("Arial", 10),
            bg="#101827",
            fg="#94a3b8"
        ).pack(anchor="w", pady=5)

        tk.Button(
            header,
            text="←  Dashboard",
            font=("Arial", 10, "bold"),
            bg="#334155",
            fg="white",
            activebackground="#475569",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.back_callback
        ).pack(side="right", padx=30, pady=35, ipadx=12, ipady=7)

        # Main content
        content = tk.Frame(
            self.root,
            bg="#f1f5f9"
        )
        content.pack(fill="both", expand=True, padx=30, pady=25)

        # Section heading
        tk.Label(
            content,
            text="Booking Overview",
            font=("Arial", 19, "bold"),
            bg="#f1f5f9",
            fg="#101827"
        ).pack(anchor="w")

        tk.Label(
            content,
            text="Here is a summary of your recent activity.",
            font=("Arial", 10),
            bg="#f1f5f9",
            fg="#64748b"
        ).pack(anchor="w", pady=(4, 15))

        # Summary cards
        summary = tk.Frame(content, bg="#f1f5f9")
        summary.pack(fill="x", pady=(0, 22))

        self.total_value = self.create_summary_card(
            summary, "TOTAL BOOKINGS", "#2563eb"
        )

        self.pending_value = self.create_summary_card(
            summary, "PENDING", "#d97706"
        )

        self.completed_value = self.create_summary_card(
            summary, "COMPLETED", "#16a34a"
        )

        # Table section
        table_container = tk.Frame(
            content,
            bg="white",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )
        table_container.pack(fill="both", expand=True)

        table_header = tk.Frame(
            table_container,
            bg="white"
        )
        table_header.pack(fill="x", padx=18, pady=15)

        tk.Label(
            table_header,
            text="Your Booking History",
            font=("Arial", 13, "bold"),
            bg="white",
            fg="#101827"
        ).pack(side="left")


        button_frame = tk.Frame(
            table_header,
            bg="white"
        )
        button_frame.pack(side="right")

        tk.Button(
            button_frame,
            text="✖  Cancel Selected Booking",
            font=("Arial", 9, "bold"),
            bg="#dc2626",
            fg="white",
            activebackground="#b91c1c",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.cancel_selected_booking
        ).pack(side="left", padx=5, ipadx=8, ipady=5)

        tk.Button(
            button_frame,
            text="↻  Refresh",
            font=("Arial", 9, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.load_bookings
        ).pack(side="left", padx=5, ipadx=8, ipady=5)

        # Table style
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Bookings.Treeview",
            background="white",
            foreground="#334155",
            rowheight=38,
            fieldbackground="white",
            font=("Arial", 10),
            borderwidth=0
        )

        style.configure(
            "Bookings.Treeview.Heading",
            background="#eaf0f7",
            foreground="#334155",
            font=("Arial", 10, "bold"),
            relief="flat",
            padding=10
        )

        style.map(
            "Bookings.Treeview",
            background=[("selected", "#bfdbfe")],
            foreground=[("selected", "#101827")]
        )

        columns = (
            "booking_id",
            "pickup",
            "dropoff",
            "booking_time",
            "status"
        )

        self.booking_table = ttk.Treeview(
            table_container,
            columns=columns,
            show="headings",
            style="Bookings.Treeview"
        )

        headings = {
            "booking_id": "BOOKING ID",
            "pickup": "PICKUP LOCATION",
            "dropoff": "DROP-OFF LOCATION",
            "booking_time": "BOOKING DATE",
            "status": "STATUS"
        }

        for column, heading in headings.items():
            self.booking_table.heading(
                column,
                text=heading
            )

        self.booking_table.column(
            "booking_id", width=90, anchor="center"
        )
        self.booking_table.column(
            "pickup", width=220
        )
        self.booking_table.column(
            "dropoff", width=220
        )
        self.booking_table.column(
            "booking_time", width=180, anchor="center"
        )
        self.booking_table.column(
            "status", width=130, anchor="center"
        )

        # Row colours
        self.booking_table.tag_configure(
            "even", background="#ffffff"
        )

        self.booking_table.tag_configure(
            "odd", background="#f8fafc"
        )

        self.booking_table.tag_configure(
            "Pending", foreground="#d97706"
        )

        self.booking_table.tag_configure(
            "Accepted", foreground="#2563eb"
        )

        self.booking_table.tag_configure(
            "In Progress", foreground="#7c3aed"
        )

        self.booking_table.tag_configure(
            "Completed", foreground="#16a34a"
        )

        self.booking_table.tag_configure(
            "Cancelled", foreground="#dc2626"
        )

        # Scrollbar
        scrollbar = ttk.Scrollbar(
            table_container,
            orient="vertical",
            command=self.booking_table.yview
        )

        self.booking_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.booking_table.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(15, 0),
            pady=(0, 15)
        )

        scrollbar.pack(
            side="right",
            fill="y",
            padx=(0, 15),
            pady=(0, 15)
        )

        # Empty booking message
        self.empty_label = tk.Label(
            table_container,
            text="🚕  No bookings yet. Book your first ride!",
            font=("Arial", 12),
            bg="white",
            fg="#64748b"
        )

    # ==================================
    # SUMMARY CARDS
    # ==================================

    def create_summary_card(self, parent, title, colour):

        card = tk.Frame(
            parent,
            bg="white",
            height=85,
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 12)
        )

        card.pack_propagate(False)

        tk.Label(
            card,
            text=title,
            font=("Arial", 9, "bold"),
            bg="white",
            fg="#64748b"
        ).pack(anchor="w", padx=18, pady=(12, 3))

        value = tk.Label(
            card,
            text="0",
            font=("Arial", 22, "bold"),
            bg="white",
            fg=colour
        )
        value.pack(anchor="w", padx=18)

        return value

    # ==================================
    # LOAD BOOKINGS FROM DATABASE
    # ==================================

    def load_bookings(self):

        # Clear previous records
        for item in self.booking_table.get_children():
            self.booking_table.delete(item)

        passenger_id = self.get_passenger_id()

        if passenger_id is None:
            messagebox.showerror(
                "Error",
                "Passenger ID could not be found."
            )
            return

        bookings = self.booking_controller.get_passenger_bookings(
            passenger_id
        )

        if not bookings:
            self.total_value.config(text="0")
            self.pending_value.config(text="0")
            self.completed_value.config(text="0")

            self.empty_label.pack(pady=35)
            return

        self.empty_label.pack_forget()

        total = len(bookings)

        pending = sum(
            1 for b in bookings
            if b["status"].lower() == "pending"
        )

        completed = sum(
            1 for b in bookings
            if b["status"].lower() == "completed"
        )

        self.total_value.config(text=str(total))
        self.pending_value.config(text=str(pending))
        self.completed_value.config(text=str(completed))

        for index, booking in enumerate(bookings):

            status = booking["status"].title()

            row_colour = "even" if index % 2 == 0 else "odd"

            self.booking_table.insert(
                "",
                "end",
                values=(
                    booking["booking_id"],
                    booking["pickup_address"],
                    booking["dropoff_address"],
                    booking["booking_time"],
                    status
                ),
                tags=(row_colour, status)
            )


    def cancel_selected_booking(self):

        # Get selected table row
        selected = self.booking_table.selection()

        if not selected:
            messagebox.showwarning(
                "No Booking Selected",
                "Please select a booking you want to cancel."
            )
            return

        # Get booking details
        booking_values = self.booking_table.item(
            selected[0],
            "values"
        )

        booking_id = booking_values[0]
        status = booking_values[4]

        # Check status before cancellation
        if status.lower() != "pending":
            messagebox.showwarning(
                "Cannot Cancel",
                "Only Pending bookings can be cancelled."
            )
            return

        # Ask for confirmation
        confirm = messagebox.askyesno(
            "Confirm Cancellation",
            f"Are you sure you want to cancel Booking #{booking_id}?"
        )

        if not confirm:
            return

        passenger_id = self.get_passenger_id()

        result = self.booking_controller.cancel_booking(
            passenger_id,
            booking_id
        )

        if result == "success":

            messagebox.showinfo(
                "Booking Cancelled",
                f"Booking #{booking_id} has been cancelled successfully."
            )

            # Refresh booking table and summary
            self.load_bookings()

        elif result == "not_pending":

            messagebox.showwarning(
                "Cannot Cancel",
                "This booking is no longer Pending."
            )

            self.load_bookings()

        elif result == "not_found":

            messagebox.showerror(
                "Booking Not Found",
                "This booking does not belong to your account."
            )

            self.load_bookings()

        else:

            messagebox.showerror(
                "Error",
                "Unable to cancel the booking. Please try again."
            )
