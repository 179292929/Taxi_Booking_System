
import tkinter as tk
from tkinter import messagebox


class RegisterView:

    def __init__(self, root, auth_controller, back_callback):

        self.root = root
        self.auth_controller = auth_controller
        self.back_callback = back_callback

        # Window settings
        self.root.title("Taxi Booking System - Create Account")
        self.root.geometry("600x850")
        self.root.resizable(False, False)
        self.root.configure(bg="#0b1220")

        # Main container
        main_frame = tk.Frame(root, bg="#0b1220")
        main_frame.pack(fill="both", expand=True)

        # Back button
        back_button = tk.Button(
            main_frame,
            text="← Back to Login",
            font=("Arial", 10, "bold"),
            bg="#0b1220",
            fg="#60a5fa",
            activebackground="#1e293b",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.back_callback
        )

        back_button.place(x=20, y=15)

        # Heading
        tk.Label(
            main_frame,
            text="🚕",
            font=("Segoe UI Emoji", 36),
            bg="#0b1220",
            fg="white"
        ).pack(pady=(15, 0))

        tk.Label(
            main_frame,
            text="JOIN TAXIGO",
            font=("Arial", 23, "bold"),
            bg="#0b1220",
            fg="white"
        ).pack(pady=(5, 2))

        tk.Label(
            main_frame,
            text="Create your account and enjoy a smarter journey.",
            font=("Arial", 10),
            bg="#0b1220",
            fg="#94a3b8"
        ).pack(pady=(0, 12))

        # Registration card
        card = tk.Frame(
            main_frame,
            bg="#ffffff",
            padx=35,
            pady=20,
            highlightbackground="#263b5b",
            highlightthickness=1
        )

        card.pack(padx=65, fill="x")

        tk.Label(
            card,
            text="Create Account",
            font=("Arial", 19, "bold"),
            bg="white",
            fg="#101827"
        ).pack(anchor="w")

        tk.Label(
            card,
            text="Please enter your details below.",
            font=("Arial", 9),
            bg="white",
            fg="#64748b"
        ).pack(anchor="w", pady=(3, 10))

        # Name
        self.create_field(card, "FULL NAME")
        self.name_entry = self.create_entry(card)

        # Email
        self.create_field(card, "EMAIL ADDRESS")
        self.email_entry = self.create_entry(card)

        # Phone
        self.create_field(card, "PHONE NUMBER")
        self.phone_entry = self.create_entry(card)

        # Role
        self.create_field(card, "REGISTER AS")

        self.role_var = tk.StringVar(value="Passenger")

        role_frame = tk.Frame(card, bg="#f1f5f9")
        role_frame.pack(fill="x", pady=(0, 7))

        self.role_dropdown = tk.OptionMenu(
            role_frame,
            self.role_var,
            "Passenger",
            "Driver"
        )

        self.role_dropdown.config(
            font=("Arial", 10),
            bg="#f1f5f9",
            fg="#172554",
            activebackground="#dbeafe",
            activeforeground="#172554",
            relief="flat",
            bd=0,
            highlightthickness=0,
            anchor="w",
            width=39,
            cursor="hand2"
        )

        self.role_dropdown["menu"].config(
            font=("Arial", 10),
            bg="white",
            fg="#172554",
            activebackground="#dbeafe"
        )

        self.role_dropdown.pack(fill="x", ipady=5)

        # Driver license field
        self.license_frame = tk.Frame(card, bg="white")

        tk.Label(
            self.license_frame,
            text="DRIVER LICENSE NUMBER",
            font=("Arial", 9, "bold"),
            bg="white",
            fg="#334155"
        ).pack(anchor="w", pady=(6, 3))

        self.license_entry = self.create_entry(self.license_frame)

        # Initially hidden for Passenger
        self.license_frame.pack_forget()

        # Password
        self.password_label = self.create_field(card, "PASSWORD")
        self.password_entry = self.create_entry(card, show="*")

        # Confirm password
        self.create_field(card, "CONFIRM PASSWORD")
        self.confirm_password_entry = self.create_entry(card, show="*")

        # Register button
        self.register_button = tk.Button(
            card,
            text="CREATE ACCOUNT  →",
            font=("Arial", 11, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            bd=0,
            cursor="hand2",
            command=self.register
        )

        self.register_button.pack(
            fill="x",
            ipady=11,
            pady=(15, 8)
        )

        self.register_button.bind(
            "<Enter>",
            lambda event: self.register_button.config(bg="#1d4ed8")
        )

        self.register_button.bind(
            "<Leave>",
            lambda event: self.register_button.config(bg="#2563eb")
        )

        # Show or hide license field when role changes
        self.role_var.trace_add(
            "write",
            self.toggle_license_field
        )

        # Footer
        tk.Label(
            main_frame,
            text="© 2026 TaxiGo | Safe • Simple • Reliable",
            font=("Arial", 9),
            bg="#0b1220",
            fg="#64748b"
        ).pack(pady=12)

    # Field label
    def create_field(self, parent, text):

        label = tk.Label(
            parent,
            text=text,
            font=("Arial", 9, "bold"),
            bg="white",
            fg="#334155"
        )

        label.pack(anchor="w", pady=(6, 3))

        return label

    # Input box
    def create_entry(self, parent, show=None):

        entry = tk.Entry(
            parent,
            font=("Arial", 11),
            bg="#f1f5f9",
            fg="#172554",
            insertbackground="#2563eb",
            relief="flat",
            bd=0,
            show=show,
            highlightthickness=1,
            highlightbackground="#e2e8f0",
            highlightcolor="#2563eb"
        )

        entry.pack(fill="x", ipady=8, pady=(0, 3))

        return entry

    # Show or hide driver's license field
    def toggle_license_field(self, *args):

        if self.role_var.get() == "Driver":

            self.license_frame.pack(
                fill="x",
                pady=(0, 7),
                before=self.password_label
            )

        else:

            self.license_frame.pack_forget()
            self.license_entry.delete(0, tk.END)

    # Registration method
    def register(self):

        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()
        role = self.role_var.get()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()

        license_no = self.license_entry.get().strip()

        # Empty field validation
        if not all([name, email, phone, password, confirm_password]):

            messagebox.showerror(
                "Registration Error",
                "Please fill in all fields."
            )
            return

        # Driver license validation
        if role == "Driver" and not license_no:

            messagebox.showerror(
                "Registration Error",
                "Please enter your driver license number."
            )
            return

        # Full name validation
        if not all(part.isalpha() for part in name.split()):

            messagebox.showerror(
                "Registration Error",
                "Full name must contain only letters and spaces. "
                "Numbers and special characters are not allowed."
            )
            return

        # Email validation
        if "@" not in email or "." not in email.split("@")[-1]:

            messagebox.showerror(
                "Registration Error",
                "Please enter a valid email address."
            )
            return

        # Email whitespace validation
        if any(char.isspace() for char in email):

            messagebox.showerror(
                "Registration Error",
                "Email address must not contain spaces."
            )
            return

        # Password validation
        if len(password) < 8:

            messagebox.showerror(
                "Registration Error",
                "Password must contain at least 8 characters."
            )
            return

        # Phone validation
        if not phone.isdigit() or len(phone) != 10:

            messagebox.showerror(
                "Registration Error",
                "Please enter a valid 10-digit phone number."
            )
            return

        # Confirm password
        if password != confirm_password:

            messagebox.showerror(
                "Registration Error",
                "Passwords do not match."
            )
            return

        # Register through controller
        try:

            success = self.auth_controller.register_user(
                name,
                email,
                phone,
                password,
                role,
                license_no if role == "Driver" else None
            )

            if success:

                messagebox.showinfo(
                    "Registration Successful",
                    f"Your {role} account has been created successfully!"
                )

                self.back_callback()

            else:

                messagebox.showerror(
                    "Registration Failed",
                    "Unable to create account. "
                    "The email or license number may already be registered."
                )

        except Exception as error:

            print("Registration error:", error)

            messagebox.showerror(
                "Registration Error",
                "Something went wrong while creating your account."
            )
