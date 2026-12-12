import tkinter as tk
from tkinter import messagebox

from controllers.booking_controller import BookingController


class BookTaxiView:

    def __init__(self, root, user, back_callback):
        self.root = root
        self.user = user
        self.back_callback = back_callback

        self.booking_controller = BookingController()

        self.root.title("Taxi Booking System - Book a Taxi")
        self.root.geometry("1100x700")
        self.root.resizable(False, False)
        self.root.configure(bg="#f1f5f9")

        self.create_widgets()