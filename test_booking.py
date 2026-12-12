
from controllers.booking_controller import BookingController

# Create controller object
booking_controller = BookingController()

# Test booking
success = booking_controller.create_booking(
    passenger_id=1,
    pickup_address="Patan Durbar Square",
    dropoff_address="Tribhuvan International Airport"
)

if success:
    print("TEST PASSED: Booking saved successfully!")
else:
    print("TEST FAILED: Booking was not saved.")
