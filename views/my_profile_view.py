
import tkinter as tk
from tkinter import messagebox

from controllers.profile_controller import ProfileController


class MyProfileView:

    def __init__(self, root, user, back_callback):

        self.root = root
        self.user = user
        self.back_callback = back_callback

        self.controller = ProfileController()

        # Make window adjustable
        self.root.title("Taxi Booking System - My Profile")
        self.root.geometry("1100x700")
        self.root.minsize(850, 600)
        self.root.resizable(True, True)
        self.root.configure(bg="#f1f5f9")

        # Header
        header = tk.Frame(
            root,
            bg="#101827",
            height=85
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="MY PROFILE",
            font=("Arial", 21, "bold"),
            bg="#101827",
            fg="white"
        ).pack(side="left", padx=30, pady=25)

        tk.Button(
            header,
            text="← Dashboard",
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.back_callback
        ).pack(side="right", padx=30, pady=22)

        # Content area
        self.content = tk.Frame(
            root,
            bg="#f1f5f9"
        )
        self.content.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=25
        )

        self.show_profile()

    # Clear previous content
    def clear_content(self):

        for widget in self.content.winfo_children():
            widget.destroy()

    # PROFILE OVERVIEW
    def show_profile(self):

        self.clear_content()

        tk.Label(
            self.content,
            text="Account Overview",
            font=("Arial", 20, "bold"),
            bg="#f1f5f9",
            fg="#101827"
        ).pack(anchor="w", pady=(0, 15))

        card = tk.Frame(
            self.content,
            bg="white",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )
        card.pack(fill="both", expand=True)

        # Left panel
        left = tk.Frame(
            card,
            bg="#101827",
            width=280
        )
        left.pack(side="left", fill="y")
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
            text=self.user.get("name", "User"),
            font=("Arial", 17, "bold"),
            bg="#101827",
            fg="white",
            wraplength=240
        ).pack(pady=8)

        tk.Label(
            left,
            text=self.user.get("role", "Passenger"),
            font=("Arial", 11, "bold"),
            bg="#101827",
            fg="#60a5fa"
        ).pack()

        tk.Label(
            left,
            text=f"Member ID: {self.user.get('user_id', 'N/A')}",
            font=("Arial", 10),
            bg="#101827",
            fg="#cbd5e1"
        ).pack(pady=25)

        # Right panel
        right = tk.Frame(card, bg="white")
        right.pack(
            side="left",
            fill="both",
            expand=True,
            padx=35,
            pady=30
        )

        tk.Label(
            right,
            text="Personal Information",
            font=("Arial", 18, "bold"),
            bg="white",
            fg="#101827"
        ).pack(anchor="w", pady=(5, 20))

        self.create_detail(right, "USER ID", self.user.get("user_id"))
        self.create_detail(right, "FULL NAME", self.user.get("name"))
        self.create_detail(right, "EMAIL ADDRESS", self.user.get("email"))
        self.create_detail(right, "PHONE NUMBER", self.user.get("phone"))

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
            command=self.show_edit_form
        ).pack(anchor="w", pady=20, ipadx=15, ipady=9)

    # INFORMATION ROW
    def create_detail(self, parent, label, value):

        frame = tk.Frame(
            parent,
            bg="#f8fafc",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )
        frame.pack(fill="x", pady=6)

        tk.Label(
            frame,
            text=label,
            font=("Arial", 9, "bold"),
            bg="#f8fafc",
            fg="#64748b"
        ).pack(anchor="w", padx=15, pady=(8, 2))

        tk.Label(
            frame,
            text=str(value if value not in (None, "") else "Not available"),
            font=("Arial", 11, "bold"),
            bg="#f8fafc",
            fg="#101827"
        ).pack(anchor="w", padx=15, pady=(2, 8))

    # EDIT PROFILE FORM
    def show_edit_form(self):

        self.clear_content()

        tk.Label(
            self.content,
            text="Edit Your Profile",
            font=("Arial", 20, "bold"),
            bg="#f1f5f9",
            fg="#101827"
        ).pack(anchor="w", pady=(0, 15))

        form = tk.Frame(
            self.content,
            bg="white",
            highlightbackground="#e2e8f0",
            highlightthickness=1
        )
        form.pack(fill="both", expand=True, padx=30, pady=10)

        tk.Label(
            form,
            text="Update your personal information",
            font=("Arial", 11),
            bg="white",
            fg="#64748b"
        ).pack(anchor="w", padx=35, pady=(25, 15))

        self.name_entry = self.create_input(
            form, "Full Name", self.user.get("name", "")
        )

        self.email_entry = self.create_input(
            form, "Email Address", self.user.get("email", "")
        )

        self.phone_entry = self.create_input(
            form, "Phone Number", self.user.get("phone", "")
        )

        buttons = tk.Frame(form, bg="white")
        buttons.pack(anchor="w", padx=35, pady=25)

        tk.Button(
            buttons,
            text="SAVE CHANGES",
            font=("Arial", 10, "bold"),
            bg="#16a34a",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.save_profile
        ).pack(side="left", ipadx=15, ipady=9, padx=(0, 12))

        tk.Button(
            buttons,
            text="CANCEL",
            font=("Arial", 10, "bold"),
            bg="#64748b",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.show_profile
        ).pack(side="left", ipadx=15, ipady=9)

    # CREATE INPUT FIELD
    def create_input(self, parent, label, value):

        frame = tk.Frame(parent, bg="white")
        frame.pack(fill="x", padx=35, pady=8)

        tk.Label(
            frame,
            text=label,
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#334155"
        ).pack(anchor="w", pady=(0, 5))

        entry = tk.Entry(
            frame,
            font=("Arial", 12),
            relief="solid",
            bd=1
        )
        entry.pack(fill="x", ipady=8)

        entry.insert(0, value)

        return entry

    # SAVE UPDATED INFORMATION
    def save_profile(self):

        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()

        # Validation
        if not name or not email or not phone:
            messagebox.showwarning(
                "Missing Information",
                "Please fill in all fields."
            )
            return

        if not all(char.isalpha() or char.isspace() for char in name):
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

        phone_digits = phone[1:] if phone.startswith("+") else phone

        if not phone_digits.isdigit():
            messagebox.showwarning(
                "Invalid Phone",
                "Phone number must contain digits only (an optional leading + is allowed)."
            )
            return

        result = self.controller.update_profile(
            self.user["user_id"],
            name,
            email,
            phone
        )

        if result == "success":

            # Update the current user's information
            self.user["name"] = name
            self.user["email"] = email
            self.user["phone"] = phone

            messagebox.showinfo(
                "Success",
                "Your profile has been updated successfully!"
            )

            self.show_profile()

        elif result == "email_exists":

            messagebox.showerror(
                "Email Already Exists",
                "This email address is already registered."
            )

        else:

            messagebox.showerror(
                "Update Failed",
                "Could not update your profile. Please try again."
            )
