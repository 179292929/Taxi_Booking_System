
from models.user import User


class Administrator(User):

    def __init__(self, user_id, name, email, phone, password):
        # Call the parent User constructor
        super().__init__(user_id, name, email, phone, password, "Administrator")
        self.managed_users = []
        self.managed_bookings = []

    # Add a user to the system
    def add_user(self, user):
        self.managed_users.append(user)
        print("User added successfully!")

    # Remove a user from the system
    def remove_user(self, user):
        if user in self.managed_users:
            self.managed_users.remove(user)
            print("User removed successfully!")
        else:
            print("User not found.")

    # View all users
    def view_users(self):
        if not self.managed_users:
            print("No users found.")
        else:
            print("\n===== USER LIST =====")
            for user in self.managed_users:
                print(user.get_name())

    # Add a booking
    def add_booking(self, booking):
        self.managed_bookings.append(booking)
        print("Booking added successfully!")

    # View all bookings
    def view_bookings(self):
        if not self.managed_bookings:
            print("No bookings found.")
        else:
            print("\n===== BOOKING LIST =====")
            for booking in self.managed_bookings:
                print(booking)

    # Display administrator information
    def display_info(self):
        super().display_info()