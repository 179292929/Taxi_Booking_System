
from database import Database
import pymysql


class ProfileController:

    # Get driver's license number
    def get_driver_license(self, user_id):

        db = Database()
        connection = db.connect()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT license_no
                FROM drivers
                WHERE user_id = %s
                """,
                (user_id,)
            )

            driver = cursor.fetchone()

            if driver:
                return driver["license_no"]

            return None

        except Exception as e:
            print("License retrieval error:", e)
            return None

        finally:
            if cursor:
                cursor.close()

            db.close()

    # Update driver profile
    def update_profile(self, user_id, name, email, phone, license_no=None):

        db = Database()
        connection = db.connect()

        if connection is None:
            return "error"

        cursor = None

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE users
                SET name = %s,
                    email = %s,
                    phone = %s
                WHERE user_id = %s
                """,
                (name, email, phone, user_id)
            )

            if license_no is not None:

                cursor.execute(
                    """
                    SELECT user_id
                    FROM drivers
                    WHERE user_id = %s
                    """,
                    (user_id,)
                )

                driver = cursor.fetchone()

                if not driver:
                    connection.rollback()
                    return "driver_not_found"

                cursor.execute(
                    """
                    UPDATE drivers
                    SET license_no = %s
                    WHERE user_id = %s
                    """,
                    (license_no, user_id)
                )

            connection.commit()
            return "success"

        except pymysql.err.IntegrityError:
            connection.rollback()
            return "email_or_license_exists"

        except Exception as e:
            print("Profile update error:", e)
            connection.rollback()
            return "error"

        finally:
            if cursor:
                cursor.close()

            db.close()
