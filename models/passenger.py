
from models.user import User


class Passenger(User):

    def __init__(self, user_id, name, email, phone, password):
        
        # Call the parent class constructor
        super().__init__(user_id, name, email, phone, password, "Passenger")
        self.bookings = []

    # Book a taxi
    def book_taxi(self, booking):
        self.bookings.append(booking)
        print("Taxi booking created successfully!")

    # View passenger bookings
    def view_bookings(self):
        if not self.bookings:
            print("No bookings found.")
        else:
            for booking in self.bookings:
                print(booking)

    # Cancel a booking
    def cancel_booking(self, booking):
        if booking in self.bookings:
            self.bookings.remove(booking)
            print("Booking cancelled successfully!")
        else:
            print("Booking not found.")
