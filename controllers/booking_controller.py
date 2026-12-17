
from database import Database


class BookingController:

    def __init__(self):
        self.db = Database()

    # Create a new taxi booking using Google Maps locations
    def create_booking(self, passenger_id, pickup_location, dropoff_location):

        # Validate location information
        if not pickup_location or not dropoff_location:
            print("Booking Error: Missing location information.")
            return None

        try:
            pickup_address = pickup_location["address"]
            pickup_latitude = float(pickup_location["latitude"])
            pickup_longitude = float(pickup_location["longitude"])

            dropoff_address = dropoff_location["address"]
            dropoff_latitude = float(dropoff_location["latitude"])
            dropoff_longitude = float(dropoff_location["longitude"])

            if not pickup_address.strip() or not dropoff_address.strip():
                print("Booking Error: Address cannot be empty.")
                return None

            if (
                pickup_latitude == dropoff_latitude
                and pickup_longitude == dropoff_longitude
            ):
                print("Booking Error: Pickup and drop-off cannot be the same.")
                return None

        except (KeyError, TypeError, ValueError) as e:
            print("Booking Error: Invalid location information.", e)
            return None

        # Connect to database
        connection = self.db.connect()

        if connection is None:
            print("Booking Error: Database connection failed.")
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            # Save pickup location with GPS coordinates
            cursor.execute(
                """
                INSERT INTO locations
                (address, latitude, longitude)
                VALUES (%s, %s, %s)
                """,
                (
                    pickup_address,
                    pickup_latitude,
                    pickup_longitude
                )
            )

            pickup_id = cursor.lastrowid

            # Save drop-off location with GPS coordinates
            cursor.execute(
                """
                INSERT INTO locations
                (address, latitude, longitude)
                VALUES (%s, %s, %s)
                """,
                (
                    dropoff_address,
                    dropoff_latitude,
                    dropoff_longitude
                )
            )

            dropoff_id = cursor.lastrowid

            # Create booking
            cursor.execute(
                """
                INSERT INTO bookings
                (passenger_id, pickup_location_id,
                 dropoff_location_id, status)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    passenger_id,
                    pickup_id,
                    dropoff_id,
                    "Pending"
                )
            )

            # Get newly created booking ID
            booking_id = cursor.lastrowid

            # Save all changes
            connection.commit()

            print("Booking created successfully!")
            print("Booking ID:", booking_id)

            return booking_id

        except Exception as e:

            connection.rollback()

            print("Booking Error:", e)

            return None

        finally:

            if cursor:
                cursor.close()

            self.db.close()

    # Retrieve all bookings belonging to a passenger
    def get_passenger_bookings(self, passenger_id):

        connection = self.db.connect()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    b.booking_id,
                    b.booking_time,
                    b.status,
                    pickup.address AS pickup_address,
                    dropoff.address AS dropoff_address,
                    pickup.latitude AS pickup_latitude,
                    pickup.longitude AS pickup_longitude,
                    dropoff.latitude AS dropoff_latitude,
                    dropoff.longitude AS dropoff_longitude

                FROM bookings b

                JOIN locations pickup
                    ON b.pickup_location_id = pickup.location_id

                JOIN locations dropoff
                    ON b.dropoff_location_id = dropoff.location_id

                WHERE b.passenger_id = %s

                ORDER BY b.booking_time DESC
            """, (passenger_id,))

            bookings = cursor.fetchall()

            return bookings

        except Exception as e:
            print("Error retrieving bookings:", e)
            return None

        finally:
            if cursor:
                cursor.close()

            self.db.close()

    def cancel_booking(self, passenger_id, booking_id):

        connection = self.db.connect()

        if connection is None:
            return "error"

        cursor = None

        try:
            cursor = connection.cursor()

            # Check whether this booking belongs to the passenger
            cursor.execute("""
                SELECT status
                FROM bookings
                WHERE booking_id = %s
                AND passenger_id = %s
            """, (booking_id, passenger_id))

            booking = cursor.fetchone()

            if booking is None:
                return "not_found"

            # Only Pending bookings can be cancelled
            if booking["status"].lower() != "pending":
                return "not_pending"

            # Update booking status
            cursor.execute("""
                UPDATE bookings
                SET status = 'Cancelled'
                WHERE booking_id = %s
                AND passenger_id = %s
                AND status = 'Pending'
            """, (booking_id, passenger_id))

            if cursor.rowcount == 1:
                connection.commit()
                return "success"

            connection.rollback()
            return "not_pending"

        except Exception as e:
            connection.rollback()
            print("Cancellation Error:", e)
            return "error"

        finally:
            if cursor:
                cursor.close()

            self.db.close()


    def get_cancelled_bookings(self, passenger_id):

        connection = self.db.connect()

        if connection is None:
            return []

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    b.booking_id,
                    b.booking_time,
                    b.status,
                    pickup.address AS pickup_address,
                    dropoff.address AS dropoff_address

                FROM bookings b

                JOIN locations pickup
                    ON b.pickup_location_id = pickup.location_id

                JOIN locations dropoff
                    ON b.dropoff_location_id = dropoff.location_id

                WHERE b.passenger_id = %s
                AND b.status = 'Cancelled'

                ORDER BY b.booking_time DESC
            """, (passenger_id,))

            return cursor.fetchall()

        except Exception as e:
            print("Cancelled Bookings Error:", e)
            return []

        finally:
            if cursor:
                cursor.close()

            self.db.close()
