
class Location:

    def __init__(self, location_id, address, latitude, longitude):
        self.__location_id = location_id
        self.__address = address
        self.__latitude = latitude
        self.__longitude = longitude

    # Get location ID
    def get_location_id(self):
        return self.__location_id

    # Get address
    def get_address(self):
        return self.__address

    # Get latitude
    def get_latitude(self):
        return self.__latitude

    # Get longitude
    def get_longitude(self):
        return self.__longitude

    # Update address
    def set_address(self, address):
        self.__address = address

    # Display location information
    def display_info(self):
        print("\n===== LOCATION INFORMATION =====")
        print("Location ID:", self.__location_id)
        print("Address:", self.__address)
        print("Latitude:", self.__latitude)
        print("Longitude:", self.__longitude)
