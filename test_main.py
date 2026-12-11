
# Import classes
from database import Database
from models.passenger import Passenger
from models.driver import Driver
from models.administrator import Administrator
from models.taxi import Taxi
from models.location import Location
from models.booking import Booking
from datetime import datetime
from models.trip import Trip
from models.notification import Notification
from models.user import User

def main():

    # =================================
    # TEST DATABASE CONNECTION
    # =================================

    print("===== DATABASE CONNECTION =====")

    db = Database()
    connection = db.connect()

    if connection:
        try:
            cursor = connection.cursor()

            cursor.execute("SELECT DATABASE() AS database_name")
            result = cursor.fetchone()

            print("Connected Database:", result["database_name"])

            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()

            print("\nAvailable Tables:")

            for table in tables:
                print(table)

            cursor.close()

        finally:
            db.close()

    # =================================
    # TEST PASSENGER CLASS
    # =================================

    print("\n===== PASSENGER CLASS TEST =====")

    passenger1 = Passenger(
        1,
        "Ram Sharma",
        "ram@gmail.com",
        "9800000000",
        "password123"
    )

    print("Passenger Name:", passenger1.get_name())

    # Create bookings
    passenger1.book_taxi("Booking 101")
    passenger1.book_taxi("Booking 102")

    # View bookings
    print("\nPassenger Bookings:")
    passenger1.view_bookings()

    # Cancel booking
    print("\nCancelling Booking 101:")
    passenger1.cancel_booking("Booking 101")

    # View remaining bookings
    print("\nRemaining Bookings:")
    passenger1.view_bookings()


# =================================
#TEST DRIVER CLASS
# =================================

def test_driver():

    print("\n===== DRIVER CLASS TEST =====")

    driver1 = Driver(
        2,
        "Hari Sharma",
        "hari@gmail.com",
        "9800000001",
        "password123",
        "DL-12345"
    )

    # Display driver information
    driver1.display_info()

    # Accept a trip
    print("\nAccepting Trip 101:")
    driver1.accept_trip("Trip 101")

    # Check availability
    print("\nDriver Availability:", driver1.is_available())

    # Complete the trip
    print("\nCompleting Trip 101:")
    driver1.complete_trip("Trip 101")

    # Check availability again
    print("\nDriver Availability:", driver1.is_available())

# =================================
# TEST ADMINISTRATOR CLASS
# =================================

def test_administrator():

    print("\n===== ADMINISTRATOR CLASS TEST =====")

    admin = Administrator(
        3,
        "Admin User",
        "admin@gmail.com",
        "9800000002",
        "admin123"
    )

    # Display administrator information
    admin.display_info()

    # Add users
    admin.add_user(Passenger(
        4, "Sita", "sita@gmail.com", "9800000003", "pass123"
    ))

    admin.add_user(Driver(
        5, "Ram", "ram@gmail.com", "9800000004", "pass123", "DL-5678"
    ))

    # View users
    admin.view_users()

    # Remove a user
    print("\nRemoving Sita:")
    admin.remove_user(admin.managed_users[0])

    # View remaining users
    admin.view_users()

    # Test booking management
    admin.add_booking("Booking 101")
    admin.view_bookings()

# =================================
# TEST TAXI CLASS
# =================================
def test_taxi():

    print("\n===== TAXI CLASS TEST =====")

    taxi1 = Taxi(
        1,
        "BA 2 PA 1234",
        "Toyota Corolla"
    )

    # Display taxi information
    taxi1.display_info()

    # Change taxi status
    print("\nChanging taxi status:")
    taxi1.set_status("Booked")

    # Display updated status
    print("Current Status:", taxi1.get_status())

    # Test invalid status
    print("\nTesting invalid status:")
    taxi1.set_status("Flying")

# =================================
# TEST LOCATION CLASS
# =================================
def test_location():

    print("\n===== LOCATION CLASS TEST =====")

    location1 = Location(
        1,
        "Patan Durbar Square, Lalitpur",
        27.6728,
        85.3250
    )

    # Display location information
    location1.display_info()

    # Update location address
    print("\nUpdating location address:")
    location1.set_address("Jawalakhel, Lalitpur")

    # Display updated address
    print("Updated Address:", location1.get_address())

# =================================
# TEST BOOKING CLASS
# =================================
def test_booking():

    print("\n===== BOOKING CLASS TEST =====")

    passenger = Passenger(
        10,
        "Sita Sharma",
        "sita@gmail.com",
        "9800000010",
        "pass123"
    )

    pickup = Location(
        1, "Patan Durbar Square", 27.6728, 85.3250
    )

    dropoff = Location(
        2, "Jawalakhel", 27.6710, 85.3160
    )

    booking = Booking(
        101,
        passenger,
        pickup,
        dropoff,
        datetime.now()
    )

    # Display booking
    booking.display_info()

    # Update booking status
    print("\nUpdating booking status:")
    booking.set_status("Accepted")

    print("Current Status:", booking.get_status())

    # Test invalid status
    print("\nTesting invalid status:")
    booking.set_status("Flying")

# =================================
# TEST TRIP CLASS
# =================================
def test_trip():

    print("\n===== TRIP CLASS TEST =====")

    passenger = Passenger(
        20,
        "Sita Sharma",
        "sita@gmail.com",
        "9800000010",
        "pass123"
    )

    pickup = Location(
        1, "Patan Durbar Square", 27.6728, 85.3250
    )

    dropoff = Location(
        2, "Jawalakhel", 27.6710, 85.3160
    )

    booking = Booking(
        201,
        passenger,
        pickup,
        dropoff,
        datetime.now()
    )

    trip = Trip(301, booking)

    # Display initial trip
    trip.display_info()

    # Start trip
    trip.start_trip()

    # Complete trip
    trip.complete_trip()

    # Display final trip
    trip.display_info()

# =================================
# TEST NOTIFICATION CLASS
# =================================
def test_notification():

    print("\n===== NOTIFICATION CLASS TEST =====")

    passenger = Passenger(
        30,
        "Sita Sharma",
        "sita@gmail.com",
        "9800000010",
        "pass123"
    )

    notification = Notification(
        401,
        passenger,
        "Your taxi booking has been accepted!"
    )

    # Display notification
    notification.display_notification()

    # Mark notification as read
    print("\nMarking notification as read:")
    notification.mark_as_read()

    # Check notification status
    print("Is Read:", notification.is_read())


# =================================
# TEST USER REGISTRATION AND LOGIN
# =================================

def test_user_authentication():

    print("\n===== USER REGISTRATION TEST =====")

    db = Database()

    # Create a new passenger
    passenger = Passenger(
        None,
        "Anna Sharma",
        "Anna.2026@gmail.com",
        "9800000099",
        "myPassword123"
    )

    # Register passenger in MySQL
    registration_success = passenger.register(db)

    if registration_success:

        print("\n===== USER LOGIN TEST =====")

        # Login using registered email and password
        logged_in_user = User.login(
            db,
            "Anna.2026@gmail.com",
            "myPassword123"
        )

        if logged_in_user:
            print("\nLogin Details:")
            print("User ID:", logged_in_user["user_id"])
            print("Name:", logged_in_user["name"])
            print("Email:", logged_in_user["email"])
            print("Role:", logged_in_user["role"])

        # Test incorrect password
        print("\n===== INVALID PASSWORD TEST =====")

        User.login(
            db,
            "Anna.2026@gmail.com",
            "wrongPassword"
        )

# Execute main function
if __name__ == "__main__":
    main()
    test_driver()
    test_administrator()
    test_taxi()
    test_location()
    test_booking()
    test_trip()
    test_notification()
    test_user_authentication()