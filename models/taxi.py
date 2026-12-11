
class Taxi:

    def __init__(self, taxi_id, plate_number, model):
        self.__taxi_id = taxi_id
        self.__plate_number = plate_number
        self.__model = model
        self.__status = "Available"

    # Get taxi ID
    def get_taxi_id(self):
        return self.__taxi_id

    # Get taxi plate number
    def get_plate_number(self):
        return self.__plate_number

    # Get taxi model
    def get_model(self):
        return self.__model

    # Get taxi status
    def get_status(self):
        return self.__status

    # Update taxi status
    def set_status(self, status):
        if status in ["Available", "Booked", "On Trip", "Maintenance"]:
            self.__status = status
            print("Taxi status updated successfully!")
        else:
            print("Invalid taxi status.")

    # Display taxi information
    def display_info(self):
        print("\n===== TAXI INFORMATION =====")
        print("Taxi ID:", self.__taxi_id)
        print("Plate Number:", self.__plate_number)
        print("Model:", self.__model)
        print("Status:", self.__status)
