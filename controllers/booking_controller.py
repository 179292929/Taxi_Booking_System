
from database import Database


class BookingController:

    def __init__(self):
        self.db = Database()

    # Create a new taxi booking
    def create_booking(self, passenger_id, pickup_address, dropoff_address):

        connection = self.db.connect()

        if connection is None:
            return False

        cursor = None

        try:
            cursor = connection.cursor()

            # Save pickup location
            cursor.execute(
                "INSERT INTO locations (address) VALUES (%s)",
                (pickup_address,)
            )

            pickup_id = cursor.lastrowid

            # Save drop-off location
            cursor.execute(
                "INSERT INTO locations (address) VALUES (%s)",
                (dropoff_address,)
            )

            dropoff_id = cursor.lastrowid

            # Create booking
            cursor.execute("""
                INSERT INTO bookings
                (passenger_id, pickup_location_id, dropoff_location_id, status)
                VALUES (%s, %s, %s, %s)
            """, (passenger_id, pickup_id, dropoff_id, "Pending"))

            connection.commit()

            print("Booking created successfully!")
            return True

        except Exception as e:
            connection.rollback()
            print("Booking Error:", e)
            return False

        finally:
            if cursor:
                cursor.close()

            self.db.close()
