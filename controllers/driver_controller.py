
from database import Database


class DriverController:

    def __init__(self):
        self.db = Database()

    # Get all pending bookings
    def get_assigned_trips(self):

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
                    u.name AS passenger_name,
                    u.phone AS passenger_phone,
                    pickup.address AS pickup_address,
                    dropoff.address AS dropoff_address
                FROM bookings b
                JOIN users u
                    ON b.passenger_id = u.user_id
                JOIN locations pickup
                    ON b.pickup_location_id = pickup.location_id
                JOIN locations dropoff
                    ON b.dropoff_location_id = dropoff.location_id
                WHERE b.status = 'Pending'
                ORDER BY b.booking_time DESC
            """)

            return cursor.fetchall()

        except Exception as e:
            print("Assigned trips error:", e)
            return []

        finally:
            if cursor:
                cursor.close()
            self.db.close()

    # Get taxis available for assignment
    def get_available_taxis(self):

        connection = self.db.connect()

        if connection is None:
            return []

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT taxi_id, plate_number, model
                FROM taxis
                WHERE status = 'Available'
                ORDER BY taxi_id
            """)

            return cursor.fetchall()

        except Exception as e:
            print("Available taxis error:", e)
            return []

        finally:
            if cursor:
                cursor.close()
            self.db.close()

    # Accept a booking and assign a driver and taxi
    def accept_trip(self, booking_id, driver_id, taxi_id):

        connection = self.db.connect()

        if connection is None:
            return "connection_error"

        cursor = None

        try:
            connection.begin()
            cursor = connection.cursor()

            # Check booking status
            cursor.execute("""
                SELECT status
                FROM bookings
                WHERE booking_id = %s
                FOR UPDATE
            """, (booking_id,))

            booking = cursor.fetchone()

            if not booking:
                connection.rollback()
                return "not_found"

            if booking["status"] != "Pending":
                connection.rollback()
                return "already_accepted"

            # Check whether the driver exists
            cursor.execute("""
                SELECT is_available
                FROM drivers
                WHERE user_id = %s
                FOR UPDATE
            """, (driver_id,))

            driver = cursor.fetchone()

            if not driver:
                connection.rollback()
                print(
                    f"Driver record missing: user_id={driver_id} "
                    "does not exist in the drivers table."
                )
                return "driver_not_found"

            if not driver["is_available"]:
                connection.rollback()
                return "driver_unavailable"

            # Check taxi availability
            cursor.execute("""
                SELECT status
                FROM taxis
                WHERE taxi_id = %s
                FOR UPDATE
            """, (taxi_id,))

            taxi = cursor.fetchone()

            if not taxi:
                connection.rollback()
                return "taxi_not_found"

            if taxi["status"] != "Available":
                connection.rollback()
                return "taxi_unavailable"

            # Assign driver and taxi to the booking
            cursor.execute("""
                UPDATE bookings
                SET driver_id = %s,
                    taxi_id = %s,
                    status = 'Accepted'
                WHERE booking_id = %s
                  AND status = 'Pending'
            """, (driver_id, taxi_id, booking_id))

            if cursor.rowcount != 1:
                connection.rollback()
                return "already_accepted"

            # Mark driver unavailable
            cursor.execute("""
                UPDATE drivers
                SET is_available = FALSE
                WHERE user_id = %s
            """, (driver_id,))

            if cursor.rowcount != 1:
                connection.rollback()
                return "driver_not_found"

            # Mark taxi as booked
            cursor.execute("""
                UPDATE taxis
                SET status = 'Booked'
                WHERE taxi_id = %s
            """, (taxi_id,))

            if cursor.rowcount != 1:
                connection.rollback()
                return "taxi_unavailable"

            connection.commit()
            return "success"

        except Exception as e:
            connection.rollback()
            print("Accept trip error:", e)
            return "error"

        finally:
            if cursor:
                cursor.close()
            self.db.close()

    # Get trips accepted by the logged-in driver
    def get_my_trips(self, driver_id):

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
                    u.name AS passenger_name,
                    u.phone AS passenger_phone,
                    pickup.address AS pickup_address,
                    dropoff.address AS dropoff_address,
                    t.plate_number,
                    t.model
                FROM bookings b
                JOIN users u
                    ON b.passenger_id = u.user_id
                JOIN locations pickup
                    ON b.pickup_location_id = pickup.location_id
                JOIN locations dropoff
                    ON b.dropoff_location_id = dropoff.location_id
                LEFT JOIN taxis t
                    ON b.taxi_id = t.taxi_id
                WHERE b.driver_id = %s
                ORDER BY b.booking_time DESC
            """, (driver_id,))

            return cursor.fetchall()

        except Exception as e:
            print("My trips error:", e)
            return []

        finally:
            if cursor:
                cursor.close()
            self.db.close()

    # Complete an accepted trip
    def complete_trip(self, booking_id, driver_id):

        connection = self.db.connect()

        if connection is None:
            return "error"

        cursor = None

        try:
            connection.begin()
            cursor = connection.cursor()

            cursor.execute("""
                SELECT status, taxi_id
                FROM bookings
                WHERE booking_id = %s AND driver_id = %s
                FOR UPDATE
            """, (booking_id, driver_id))

            booking = cursor.fetchone()

            if not booking:
                connection.rollback()
                return "not_found"

            if booking["status"] != "Accepted":
                connection.rollback()
                return "invalid_status"

            taxi_id = booking["taxi_id"]

            cursor.execute("""
                UPDATE bookings
                SET status = 'Completed'
                WHERE booking_id = %s AND driver_id = %s
            """, (booking_id, driver_id))

            if taxi_id is not None:
                cursor.execute("""
                    UPDATE taxis
                    SET status = 'Available'
                    WHERE taxi_id = %s
                """, (taxi_id,))

            cursor.execute("""
                UPDATE drivers
                SET is_available = TRUE
                WHERE user_id = %s
            """, (driver_id,))

            connection.commit()
            return "success"

        except Exception as e:
            connection.rollback()
            print("Complete trip error:", e)
            return "error"

        finally:
            if cursor:
                cursor.close()
            self.db.close()

    # Get driver's current availability
    def get_driver_availability(self, driver_id):

        connection = self.db.connect()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT is_available
                FROM drivers
                WHERE user_id = %s
            """, (driver_id,))

            driver = cursor.fetchone()

            if not driver:
                return None

            return bool(driver["is_available"])

        except Exception as e:
            print("Get driver availability error:", e)
            return None

        finally:
            if cursor:
                cursor.close()
            self.db.close()

    # Check whether the driver has an active trip
    def has_active_trip(self, driver_id):

        connection = self.db.connect()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT booking_id
                FROM bookings
                WHERE driver_id = %s
                  AND status = 'Accepted'
                LIMIT 1
            """, (driver_id,))

            return cursor.fetchone() is not None

        except Exception as e:
            print("Active trip check error:", e)
            return None

        finally:
            if cursor:
                cursor.close()
            self.db.close()

    # Update driver's availability
    def update_driver_availability(self, driver_id, is_available):

        connection = self.db.connect()

        if connection is None:
            return "error"

        cursor = None

        try:
            connection.begin()
            cursor = connection.cursor()

            cursor.execute("""
                SELECT is_available
                FROM drivers
                WHERE user_id = %s
                FOR UPDATE
            """, (driver_id,))

            driver = cursor.fetchone()

            if not driver:
                connection.rollback()
                return "driver_not_found"

            # Do not allow availability during an active trip
            if is_available:

                cursor.execute("""
                    SELECT booking_id
                    FROM bookings
                    WHERE driver_id = %s
                      AND status = 'Accepted'
                    LIMIT 1
                    FOR UPDATE
                """, (driver_id,))

                active_trip = cursor.fetchone()

                if active_trip:
                    connection.rollback()
                    return "active_trip"

            cursor.execute("""
                UPDATE drivers
                SET is_available = %s
                WHERE user_id = %s
            """, (bool(is_available), driver_id))

            connection.commit()
            return "success"

        except Exception as e:
            connection.rollback()
            print("Update driver availability error:", e)
            return "error"

        finally:
            if cursor:
                cursor.close()
            self.db.close()
