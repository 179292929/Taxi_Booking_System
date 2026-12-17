
import tkinter as tk
from tkinter import ttk

from controllers.booking_controller import BookingController


class CancelledBookingsView:

    def __init__(self, root, user, back_callback):

        self.root = root
        self.user = user
        self.back_callback = back_callback

        self.booking_controller = BookingController()

        self.root.title("Cancelled Bookings")
        self.root.geometry("1100x700")
        self.root.configure(bg="#f1f5f9")

        self.create_widgets()
        self.load_cancelled_bookings()

    def create_widgets(self):

        # Header
        header = tk.Frame(
            self.root,
            bg="#101827",
            height=110
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="✖  CANCELLED BOOKINGS",
            font=("Arial", 22, "bold"),
            bg="#101827",
            fg="white"
        ).pack(side="left", padx=30, pady=35)

        tk.Button(
            header,
            text="← Dashboard",
            font=("Arial", 10, "bold"),
            bg="#334155",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.back_callback
        ).pack(side="right", padx=30, pady=35)

        # Main content
        content = tk.Frame(
            self.root,
            bg="#f1f5f9"
        )
        content.pack(fill="both", expand=True, padx=30, pady=30)

        tk.Label(
            content,
            text="Your Cancellation History",
            font=("Arial", 20, "bold"),
            bg="#f1f5f9",
            fg="#101827"
        ).pack(anchor="w")

        tk.Label(
            content,
            text="Here you can view all the taxi bookings you have cancelled.",
            font=("Arial", 10),
            bg="#f1f5f9",
            fg="#64748b"
        ).pack(anchor="w", pady=(5, 20))

        # Table container
        table_frame = tk.Frame(
            content,
            bg="white",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )
        table_frame.pack(fill="both", expand=True)

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Cancelled.Treeview",
            background="white",
            foreground="#334155",
            rowheight=42,
            fieldbackground="white",
            font=("Arial", 10)
        )

        style.configure(
            "Cancelled.Treeview.Heading",
            background="#eaf0f7",
            foreground="#334155",
            font=("Arial", 10, "bold"),
            padding=10
        )

        columns = (
            "booking_id",
            "pickup",
            "dropoff",
            "booking_time",
            "status"
        )

        self.booking_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            style="Cancelled.Treeview"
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

        self.booking_table.column("booking_id", width=100, anchor="center")
        self.booking_table.column("pickup", width=220)
        self.booking_table.column("dropoff", width=220)
        self.booking_table.column("booking_time", width=180, anchor="center")
        self.booking_table.column("status", width=130, anchor="center")

        self.booking_table.tag_configure(
            "cancelled",
            foreground="#dc2626"
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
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
            padx=15,
            pady=15
        )

        scrollbar.pack(
            side="right",
            fill="y",
            pady=15,
            padx=(0, 10)
        )

        self.empty_label = tk.Label(
            table_frame,
            text="✓  No cancelled bookings found.",
            font=("Arial", 13),
            bg="white",
            fg="#64748b"
        )

    def load_cancelled_bookings(self):

        for item in self.booking_table.get_children():
            self.booking_table.delete(item)

        passenger_id = self.user.get("user_id")

        bookings = self.booking_controller.get_cancelled_bookings(
            passenger_id
        )

        if not bookings:
            self.empty_label.pack(pady=40)
            return

        self.empty_label.pack_forget()

        for booking in bookings:

            self.booking_table.insert(
                "",
                "end",
                values=(
                    booking["booking_id"],
                    booking["pickup_address"],
                    booking["dropoff_address"],
                    booking["booking_time"],
                    booking["status"]
                ),
                tags=("cancelled",)
            )
