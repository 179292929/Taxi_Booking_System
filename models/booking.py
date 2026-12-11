
class Booking:

    def __init__(self, booking_id, passenger, pickup_location,
                 dropoff_location, booking_time):

        self.__booking_id = booking_id
        self.__passenger = passenger
        self.__pickup_location = pickup_location
        self.__dropoff_location = dropoff_location
        self.__booking_time = booking_time
        self.__status = "Pending"
        self.__driver = None
        self.__taxi = None

    # Get booking ID
    def get_booking_id(self):
        return self.__booking_id

    # Get booking status
    def get_status(self):
        return self.__status

    # Update booking status
    def set_status(self, status):
        valid_statuses = [
            "Pending", "Accepted", "Cancelled",
            "Completed"
        ]

        if status in valid_statuses:
            self.__status = status
            print("Booking status updated successfully!")
        else:
            print("Invalid booking status.")

    # Assign a driver
    def assign_driver(self, driver):
        self.__driver = driver
        print("Driver assigned successfully!")

    # Assign a taxi
    def assign_taxi(self, taxi):
        self.__taxi = taxi
        print("Taxi assigned successfully!")

    # Display booking information
    def display_info(self):
        print("\n===== BOOKING INFORMATION =====")
        print("Booking ID:", self.__booking_id)
        print("Passenger:", self.__passenger.get_name())
        print("Pickup:", self.__pickup_location.get_address())
        print("Drop-off:", self.__dropoff_location.get_address())
        print("Booking Time:", self.__booking_time)
        print("Status:", self.__status)

        if self.__driver:
            print("Driver:", self.__driver.get_name())

        if self.__taxi:
            print("Taxi:", self.__taxi.get_plate_number())
