
from database import Database


class AdminController:

    def __init__(self):
        self.db = Database()

    # ---------------- DASHBOARD STATISTICS ----------------

    def get_dashboard_statistics(self):

        connection = self.db.connect()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("SELECT COUNT(*) AS total_users FROM users")
            total_users = cursor.fetchone()["total_users"]

            cursor.execute("SELECT COUNT(*) AS total_drivers FROM drivers")
            total_drivers = cursor.fetchone()["total_drivers"]

            cursor.execute("""
                SELECT COUNT(*) AS total_passengers
                FROM users
                WHERE role = 'Passenger'
            """)
            total_passengers = cursor.fetchone()["total_passengers"]

            cursor.execute("SELECT COUNT(*) AS total_taxis FROM taxis")
            total_taxis = cursor.fetchone()["total_taxis"]

            cursor.execute("SELECT COUNT(*) AS total_bookings FROM bookings")
            total_bookings = cursor.fetchone()["total_bookings"]

            cursor.execute("""
                SELECT COUNT(*) AS pending_bookings
                FROM bookings
                WHERE status = 'Pending'
            """)
            pending_bookings = cursor.fetchone()["pending_bookings"]

            return {
                "total_users": total_users,
                "total_drivers": total_drivers,
                "total_passengers": total_passengers,
                "total_taxis": total_taxis,
                "total_bookings": total_bookings,
                "pending_bookings": pending_bookings
            }

        except Exception as e:
            print("Admin Dashboard Error:", e)
            return None

        finally:
            if cursor:
                cursor.close()
            self.db.close()

    # ---------------- GET ALL USERS ----------------

    def get_all_users(self):

        connection = self.db.connect()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    user_id,
                    name,
                    email,
                    phone,
                    role
                FROM users
                ORDER BY user_id DESC
            """)

            return cursor.fetchall()

        except Exception as e:
            print("Get Users Error:", e)
            return None

        finally:
            if cursor:
                cursor.close()
            self.db.close()

    # ---------------- DELETE USER ----------------

    def delete_user(self, user_id, current_admin_id):

        connection = self.db.connect()

        if connection is None:
            return "connection_error"

        cursor = None

        try:
            cursor = connection.cursor()

            # Find the selected user
            cursor.execute("""
                SELECT user_id, role
                FROM users
                WHERE user_id = %s
            """, (user_id,))

            user = cursor.fetchone()

            if not user:
                return "not_found"

            # Prevent administrator from deleting their own account
            if int(user_id) == int(current_admin_id):
                return "cannot_delete_self"

            # Check whether this user has any booking history
            cursor.execute("""
                SELECT COUNT(*) AS booking_count
                FROM bookings
                WHERE passenger_id = %s
                   OR driver_id = %s
            """, (user_id, user_id))

            booking_count = cursor.fetchone()["booking_count"]

            if booking_count > 0:
                return "has_bookings"

            # Protect the last administrator account
            if user["role"] == "Administrator":

                cursor.execute("""
                    SELECT COUNT(*) AS admin_count
                    FROM users
                    WHERE role = 'Administrator'
                """)

                admin_count = cursor.fetchone()["admin_count"]

                if admin_count <= 1:
                    return "last_admin"

            # Remove driver record first if it exists
            cursor.execute("""
                DELETE FROM drivers
                WHERE user_id = %s
            """, (user_id,))

            # Delete user record
            cursor.execute("""
                DELETE FROM users
                WHERE user_id = %s
            """, (user_id,))

            connection.commit()

            return "success"

        except Exception as e:
            connection.rollback()
            print("Delete User Error:", e)
            return "error"

        finally:
            if cursor:
                cursor.close()
            self.db.close()


    # ---------------- GET ALL DRIVERS ----------------

    def get_all_drivers(self):

        connection = self.db.connect()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    u.user_id,
                    u.name,
                    u.email,
                    u.phone,
                    d.license_no,
                    d.is_available
                FROM users u
                INNER JOIN drivers d
                    ON u.user_id = d.user_id
                WHERE u.role = 'Driver'
                ORDER BY u.user_id DESC
            """)

            return cursor.fetchall()

        except Exception as e:
            print("Get Drivers Error:", e)
            return None

        finally:
            if cursor:
                cursor.close()

            self.db.close()

    # ---------------- DELETE DRIVER ----------------

    def delete_driver(self, driver_id):

        connection = self.db.connect()

        if connection is None:
            return "connection_error"

        cursor = None

        try:
            cursor = connection.cursor()

            # Check whether the driver exists
            cursor.execute("""
                SELECT user_id
                FROM drivers
                WHERE user_id = %s
            """, (driver_id,))

            driver = cursor.fetchone()

            if not driver:
                return "not_found"

            # Check whether the driver has booking history
            cursor.execute("""
                SELECT COUNT(*) AS booking_count
                FROM bookings
                WHERE driver_id = %s
                   OR passenger_id = %s
            """, (driver_id, driver_id))

            booking_count = cursor.fetchone()["booking_count"]

            if booking_count > 0:
                return "has_bookings"

            # Delete driver record first
            cursor.execute("""
                DELETE FROM drivers
                WHERE user_id = %s
            """, (driver_id,))

            # Delete the associated user account
            cursor.execute("""
                DELETE FROM users
                WHERE user_id = %s
                  AND role = 'Driver'
            """, (driver_id,))

            if cursor.rowcount == 0:
                connection.rollback()
                return "error"

            connection.commit()

            return "success"

        except Exception as e:
            connection.rollback()
            print("Delete Driver Error:", e)
            return "error"

        finally:
            if cursor:
                cursor.close()

            self.db.close()



    # ---------------- GET ALL TAXIS ----------------

    def get_all_taxis(self):

        connection = self.db.connect()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT taxi_id, plate_number, model, status
                FROM taxis
                ORDER BY taxi_id DESC
            """)

            return cursor.fetchall()

        except Exception as e:
            print("Get Taxis Error:", e)
            return None

        finally:
            if cursor:
                cursor.close()
            self.db.close()

    # ---------------- ADD TAXI ----------------

    def add_taxi(self, plate_number, model):

        connection = self.db.connect()

        if connection is None:
            return "connection_error"

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO taxis (plate_number, model, status)
                VALUES (%s, %s, 'Available')
            """, (plate_number, model))

            connection.commit()
            return "success"

        except Exception as e:
            connection.rollback()
            print("Add Taxi Error:", e)

            # Duplicate plate number
            if getattr(e, "args", [None])[0] == 1062:
                return "duplicate"

            return "error"

        finally:
            if cursor:
                cursor.close()
            self.db.close()

    # ---------------- UPDATE TAXI ----------------

    def update_taxi(self, taxi_id, plate_number, model, status):

        db = Database()
        connection = db.connect()

        if connection is None:
            return "error"

        cursor = connection.cursor()

        try:
            # First, check whether the taxi exists
            cursor.execute(
                "SELECT taxi_id FROM taxis WHERE taxi_id = %s",
                (taxi_id,)
            )

            if not cursor.fetchone():
                return "not_found"

            # Update the taxi details
            cursor.execute("""
                UPDATE taxis
                SET plate_number = %s,
                    model = %s,
                    status = %s
                WHERE taxi_id = %s
            """, (plate_number, model, status, taxi_id))

            connection.commit()
            return "success"

        except Exception as e:
            connection.rollback()
            print("Update taxi error:", e)
            return "error"

        finally:
            cursor.close()
            db.close()
            
    # ---------------- DELETE TAXI ----------------

    def delete_taxi(self, taxi_id):

        connection = self.db.connect()

        if connection is None:
            return "connection_error"

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT taxi_id
                FROM taxis
                WHERE taxi_id = %s
            """, (taxi_id,))

            taxi = cursor.fetchone()

            if not taxi:
                return "not_found"

            # Preserve booking history
            cursor.execute("""
                SELECT COUNT(*) AS booking_count
                FROM bookings
                WHERE taxi_id = %s
            """, (taxi_id,))

            booking_count = cursor.fetchone()["booking_count"]

            if booking_count > 0:
                return "has_bookings"

            cursor.execute("""
                DELETE FROM taxis
                WHERE taxi_id = %s
            """, (taxi_id,))

            connection.commit()
            return "success"

        except Exception as e:
            connection.rollback()
            print("Delete Taxi Error:", e)
            return "error"

        finally:
            if cursor:
                cursor.close()
            self.db.close()



    # ---------------- GET ALL BOOKINGS ----------------

    def get_all_bookings(self):

        connection = self.db.connect()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    b.booking_id,
                    b.passenger_id,
                    p.name AS passenger_name,
                    b.driver_id,
                    d.name AS driver_name,
                    b.taxi_id,
                    t.plate_number,
                    t.model,
                    pickup.address AS pickup_address,
                    dropoff.address AS dropoff_address,
                    b.booking_time,
                    b.status
                FROM bookings b

                INNER JOIN users p
                    ON b.passenger_id = p.user_id

                LEFT JOIN users d
                    ON b.driver_id = d.user_id

                LEFT JOIN taxis t
                    ON b.taxi_id = t.taxi_id

                INNER JOIN locations pickup
                    ON b.pickup_location_id = pickup.location_id

                INNER JOIN locations dropoff
                    ON b.dropoff_location_id = dropoff.location_id

                ORDER BY b.booking_id DESC
            """)

            return cursor.fetchall()

        except Exception as e:
            print("Get Bookings Error:", e)
            return None

        finally:
            if cursor:
                cursor.close()
            self.db.close()


    # ---------------- GET BOOKING DETAILS ----------------

    def get_booking_details(self, booking_id):

        connection = self.db.connect()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    b.booking_id,
                    b.passenger_id,
                    p.name AS passenger_name,
                    p.phone AS passenger_phone,
                    b.driver_id,
                    d.name AS driver_name,
                    d.phone AS driver_phone,
                    b.taxi_id,
                    t.plate_number,
                    t.model,
                    pickup.address AS pickup_address,
                    dropoff.address AS dropoff_address,
                    b.booking_time,
                    b.status
                FROM bookings b

                INNER JOIN users p
                    ON b.passenger_id = p.user_id

                LEFT JOIN users d
                    ON b.driver_id = d.user_id

                LEFT JOIN taxis t
                    ON b.taxi_id = t.taxi_id

                INNER JOIN locations pickup
                    ON b.pickup_location_id = pickup.location_id

                INNER JOIN locations dropoff
                    ON b.dropoff_location_id = dropoff.location_id

                WHERE b.booking_id = %s
            """, (booking_id,))

            return cursor.fetchone()

        except Exception as e:
            print("Get Booking Details Error:", e)
            return None

        finally:
            if cursor:
                cursor.close()
            self.db.close()


    # ---------------- UPDATE BOOKING STATUS ----------------

    def update_booking_status(self, booking_id, status):

        allowed_statuses = [
            "Pending",
            "Accepted",
            "Completed",
            "Cancelled"
        ]

        if status not in allowed_statuses:
            return "invalid_status"

        connection = self.db.connect()

        if connection is None:
            return "connection_error"

        cursor = None

        try:
            cursor = connection.cursor()

            # Check whether the booking exists
            cursor.execute("""
                SELECT booking_id
                FROM bookings
                WHERE booking_id = %s
            """, (booking_id,))

            if not cursor.fetchone():
                return "not_found"

            cursor.execute("""
                UPDATE bookings
                SET status = %s
                WHERE booking_id = %s
            """, (status, booking_id))

            connection.commit()
            return "success"

        except Exception as e:
            connection.rollback()
            print("Update Booking Status Error:", e)
            return "error"

        finally:
            if cursor:
                cursor.close()
            self.db.close()
