from datetime import datetime
class Trip:

    def __init__(self, trip_id, booking):
        self.__trip_id = trip_id
        self.__booking = booking
        self.__start_time = None
        self.__end_time = None
        self.__status = "Not Started"

    # Get trip ID
    def get_trip_id(self):
        return self.__trip_id

    # Get trip status
    def get_status(self):
        return self.__status

    # Start the trip
    def start_trip(self):
        if self.__status == "Not Started":
            self.__start_time = datetime.now()
            self.__status = "Started"
            print("Trip started successfully!")
        else:
            print("Trip cannot be started.")

    # Complete the trip
    def complete_trip(self):
        if self.__status == "Started":
            self.__end_time = datetime.now()
            self.__status = "Completed"
            print("Trip completed successfully!")
        else:
            print("Trip has not started yet.")

    # Display trip information
    def display_info(self):
        print("\n===== TRIP INFORMATION =====")
        print("Trip ID:", self.__trip_id)
        print("Booking ID:", self.__booking.get_booking_id())
        print("Status:", self.__status)
        print("Start Time:", self.__start_time)
        print("End Time:", self.__end_time)
