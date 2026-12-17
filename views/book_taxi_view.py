
import tkinter as tk
from tkinter import messagebox

import os
import sys
import json
import uuid
import tempfile
import subprocess

from controllers.booking_controller import BookingController


class BookTaxiView:

    def __init__(self, root, user, back_callback):

        self.root = root
        self.user = user
        self.back_callback = back_callback

        self.booking_controller = BookingController()

        # Store selected locations
        self.pickup_location = None
        self.dropoff_location = None

        # Store map process
        self.map_process = None
        self.output_path = None

        self.view_active = True

        self.root.title("Taxi Booking System - Book a Taxi")
        self.root.geometry("1100x700")
        self.root.resizable(False, False)
        self.root.configure(bg="#f1f5f9")

        self.create_widgets()

    # ==========================================
    # CREATE BOOKING SCREEN
    # ==========================================

    def create_widgets(self):

        main_frame = tk.Frame(
            self.root,
            bg="#f1f5f9"
        )

        main_frame.pack(
            fill="both",
            expand=True,
            padx=60,
            pady=40
        )

        # Back button
        back_button = tk.Button(
            main_frame,
            text="← Back to Dashboard",
            font=("Arial", 11),
            bg="#e2e8f0",
            fg="#1e293b",
            relief="flat",
            cursor="hand2",
            command=self.go_back
        )

        back_button.pack(
            anchor="w",
            pady=(0, 30)
        )

        # Heading
        tk.Label(
            main_frame,
            text="Book Your Taxi",
            font=("Arial", 28, "bold"),
            bg="#f1f5f9",
            fg="#0f172a"
        ).pack(pady=10)

        tk.Label(
            main_frame,
            text="Choose your pickup and destination using Google Maps.",
            font=("Arial", 12),
            bg="#f1f5f9",
            fg="#64748b"
        ).pack(pady=(0, 30))

        # Booking form
        form = tk.Frame(
            main_frame,
            bg="white",
            padx=40,
            pady=35
        )

        form.pack(
            fill="x",
            padx=120
        )

        # Map selection button
        self.map_button = tk.Button(
            form,
            text="📍 CHOOSE LOCATIONS ON MAP",
            font=("Arial", 13, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.open_map
        )

        self.map_button.pack(
            fill="x",
            ipady=12,
            pady=(0, 25)
        )

        # Pickup location
        tk.Label(
            form,
            text="Pickup Location",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#334155"
        ).pack(anchor="w")

        self.pickup_label = tk.Label(
            form,
            text="Not selected",
            font=("Arial", 11),
            bg="white",
            fg="#64748b",
            wraplength=650,
            justify="left"
        )

        self.pickup_label.pack(
            anchor="w",
            pady=(8, 20)
        )

        # Drop-off location
        tk.Label(
            form,
            text="Drop-off Location",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#334155"
        ).pack(anchor="w")

        self.dropoff_label = tk.Label(
            form,
            text="Not selected",
            font=("Arial", 11),
            bg="white",
            fg="#64748b",
            wraplength=650,
            justify="left"
        )

        self.dropoff_label.pack(
            anchor="w",
            pady=(8, 25)
        )

        # Booking button
        self.book_button = tk.Button(
            form,
            text="BOOK TAXI",
            font=("Arial", 13, "bold"),
            bg="#16a34a",
            fg="white",
            activebackground="#15803d",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.book_taxi,
            state="disabled"
        )

        self.book_button.pack(
            fill="x",
            ipady=12
        )

        # Status
        self.status_label = tk.Label(
            form,
            text="Please select your locations first.",
            font=("Arial", 10),
            bg="white",
            fg="#64748b"
        )

        self.status_label.pack(pady=(15, 0))

    # ==========================================
    # OPEN GOOGLE MAPS WINDOW
    # ==========================================

    def open_map(self):

        # Prevent opening multiple map windows
        if self.map_process and self.map_process.poll() is None:

            messagebox.showinfo(
                "Map Already Open",
                "The Google Maps window is already running."
            )

            return

        # Find project directory
        project_dir = os.path.abspath(
            os.path.join(
                os.path.dirname(__file__),
                ".."
            )
        )

        # Find test_map.py
        map_script = os.path.join(
            project_dir,
            "test_map.py"
        )

        if not os.path.exists(map_script):

            messagebox.showerror(
                "Map Error",
                "Could not find test_map.py in your project folder."
            )

            return

        # Create a unique temporary output filename
        self.output_path = os.path.join(
            tempfile.gettempdir(),
            f"taxigo_locations_{uuid.uuid4().hex}.json"
        )

        try:

            # Start PySide6 map in a separate process
            self.map_process = subprocess.Popen(
                [
                    sys.executable,
                    map_script,
                    self.output_path
                ],
                cwd=project_dir
            )

            self.map_button.config(
                state="disabled",
                text="GOOGLE MAPS IS OPEN..."
            )

            self.status_label.config(
                text="Select and confirm both locations on Google Maps."
            )

            # Start checking for returned locations
            self.root.after(
                500,
                self.check_map_result
            )

        except Exception as error:

            messagebox.showerror(
                "Map Error",
                f"Could not open Google Maps:\n{error}"
            )

            self.map_button.config(
                state="normal",
                text="📍 CHOOSE LOCATIONS ON MAP"
            )

    # ==========================================
    # RECEIVE LOCATIONS FROM GOOGLE MAPS
    # ==========================================

    def check_map_result(self):

        if not self.view_active:
            return

        if not self.output_path:
            return

        # Check whether the JSON file exists
        if os.path.exists(self.output_path):

            try:

                with open(
                    self.output_path,
                    "r",
                    encoding="utf-8"
                ) as file:

                    data = json.load(file)

                # Validate received information
                pickup = data.get("pickup")
                dropoff = data.get("dropoff")

                if not isinstance(pickup, dict) or not isinstance(dropoff, dict):
                    raise ValueError("Invalid location data received.")

                for location in (pickup, dropoff):

                    if not location.get("address"):
                        raise ValueError("A location address is missing.")

                    float(location["latitude"])
                    float(location["longitude"])

                # Store locations
                self.pickup_location = pickup
                self.dropoff_location = dropoff

                # Update Tkinter labels
                self.pickup_label.config(
                    text=self.pickup_location["address"],
                    fg="#16a34a"
                )

                self.dropoff_label.config(
                    text=self.dropoff_location["address"],
                    fg="#16a34a"
                )

                self.book_button.config(
                    state="normal"
                )

                self.status_label.config(
                    text="Both locations selected successfully!",
                    fg="#16a34a"
                )

                messagebox.showinfo(
                    "Locations Selected",
                    "Pickup and drop-off locations received successfully!"
                )

            except Exception as error:

                messagebox.showerror(
                    "Location Error",
                    f"Could not read selected locations:\n{error}"
                )

            finally:

                # Remove temporary JSON file
                try:
                    os.remove(self.output_path)
                except OSError:
                    pass

                self.output_path = None

                self.map_button.config(
                    state="normal",
                    text="📍 CHOOSE LOCATIONS ON MAP"
                )

            return

        # Check whether the map window was closed
        if self.map_process and self.map_process.poll() is not None:

            self.map_process = None

            self.map_button.config(
                state="normal",
                text="📍 CHOOSE LOCATIONS ON MAP"
            )

            self.status_label.config(
                text="Map closed. You can choose locations again.",
                fg="#64748b"
            )

            return

        # Continue checking every 500 milliseconds
        self.root.after(
            500,
            self.check_map_result
        )

    # ==========================================
    # GET PASSENGER ID
    # ==========================================

    def get_passenger_id(self):

        if isinstance(self.user, dict):

            return self.user.get("user_id")

        elif hasattr(self.user, "get_user_id"):

            return self.user.get_user_id()

        return None

    # ==========================================
    # CREATE TAXI BOOKING
    # ==========================================

    def book_taxi(self):

        if not self.pickup_location or not self.dropoff_location:

            messagebox.showwarning(
                "Missing Locations",
                "Please select both pickup and drop-off locations."
            )

            return

        # Get passenger ID
        passenger_id = self.get_passenger_id()

        if passenger_id is None:

            messagebox.showerror(
                "Booking Error",
                "Could not identify your passenger account."
            )

            return

        # Disable button while booking
        self.book_button.config(
            state="disabled",
            text="CREATING BOOKING..."
        )

        # Save booking using BookingController
        booking_id = self.booking_controller.create_booking(
            passenger_id,
            self.pickup_location,
            self.dropoff_location
        )

        if booking_id:

            messagebox.showinfo(
                "Booking Successful",
                f"Your taxi booking has been created successfully!\n\n"
                f"Booking ID: {booking_id}\n"
                f"Status: Pending"
            )

            # Reset selected locations
            self.pickup_location = None
            self.dropoff_location = None

            self.pickup_label.config(
                text="Not selected",
                fg="#64748b"
            )

            self.dropoff_label.config(
                text="Not selected",
                fg="#64748b"
            )

            self.status_label.config(
                text="Please select your locations for another booking.",
                fg="#64748b"
            )

            self.book_button.config(
                state="disabled",
                text="BOOK TAXI"
            )

        else:

            messagebox.showerror(
                "Booking Failed",
                "Could not create your booking. Please try again."
            )

            self.book_button.config(
                state="normal",
                text="BOOK TAXI"
            )

    # ==========================================
    # BACK TO DASHBOARD
    # ==========================================

    def go_back(self):

        self.view_active = False

        # Close map process if it is still running
        if self.map_process and self.map_process.poll() is None:

            self.map_process.terminate()

        # Remove any temporary output file
        if self.output_path and os.path.exists(self.output_path):

            try:
                os.remove(self.output_path)
            except OSError:
                pass

        self.back_callback()
