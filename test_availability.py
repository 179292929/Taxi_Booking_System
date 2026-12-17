
from controllers.driver_controller import DriverController

controller = DriverController()

# Replace  YOUR_DRIVER_ID with an actual driver user_id
driver_id = 9

availability = controller.get_driver_availability(driver_id)

print("Current availability:", availability)

active_trip = controller.has_active_trip(driver_id)

print("Has active trip:", active_trip)
