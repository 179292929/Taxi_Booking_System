
from models.user import User


class Driver(User):
    def __init__(self, user_id, name, email, phone, password, license_no):
        # Call the parent User constructor
        super().__init__(user_id, name, email, phone, password, "Driver")

        self.__license_no = license_no
        self.__is_available = True
        self.trips = []

    # Return driver's license number
    def get_license_no(self):
        return self.__license_no

    # Check driver availability
    def is_available(self):
        return self.__is_available

    # Change driver availability
    def set_availability(self, status):
        self.__is_available = status

    # Accept a trip
    def accept_trip(self, trip):
        if self.__is_available:
            self.trips.append(trip)
            self.__is_available = False
            print("Trip accepted successfully!")
        else:
            print("Driver is currently unavailable.")

    # Complete a trip
    def complete_trip(self, trip):
        if trip in self.trips:
            self.trips.remove(trip)
            self.__is_available = True
            print("Trip completed successfully!")
        else:
            print("Trip not found.")

    # Display driver information
    def display_info(self):
        super().display_info()
        print("License Number:", self.__license_no)
        print("Available:", self.__is_available)
