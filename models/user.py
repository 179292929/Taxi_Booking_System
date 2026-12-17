
import hashlib
import secrets
import hmac


class User:

    def __init__(self, user_id, name, email, phone, password, role=None):

        self.__user_id = user_id
        self.__name = name
        self.__email = email
        self.__phone = phone
        self.__password = password
        self.__role = role

    # Get user ID
    def get_user_id(self):
        return self.__user_id

    # Get name
    def get_name(self):
        return self.__name

    # Get email
    def get_email(self):
        return self.__email

    # Get phone
    def get_phone(self):
        return self.__phone

    # Get role
    def get_role(self):
        return self.__role

    # Update name
    def set_name(self, name):
        self.__name = name

    # Hash password securely
    @staticmethod
    def hash_password(password):

        salt = secrets.token_bytes(16)

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            260000
        )

        return (
            "pbkdf2_sha256$260000$"
            + salt.hex()
            + "$"
            + password_hash.hex()
        )

    # Verify password
    @staticmethod
    def verify_password(password, stored_hash):

        try:
            algorithm, iterations, salt, original_hash = stored_hash.split("$")

            if algorithm != "pbkdf2_sha256":
                return False

            new_hash = hashlib.pbkdf2_hmac(
                "sha256",
                password.encode("utf-8"),
                bytes.fromhex(salt),
                int(iterations)
            )

            return hmac.compare_digest(
                new_hash.hex(),
                original_hash
            )

        except (ValueError, TypeError):
            return False

    # Register user in MySQL
    def register(self, db, role="Passenger", license_no=None):

        valid_roles = ["Passenger", "Driver", "Administrator"]

        if role not in valid_roles:
            print("Invalid user role.")
            return False

        # Validate driver's license
        if role == "Driver" and not license_no:
            print("Driver license number is required.")
            return False

        connection = db.connect()

        if connection is None:
            return False

        cursor = None

        try:
            cursor = connection.cursor()

            hashed_password = self.hash_password(self.__password)

            # Step 1: Insert into users table
            sql = """
                INSERT INTO users
                (name, email, phone, password, role)
                VALUES (%s, %s, %s, %s, %s)
            """

            cursor.execute(
                sql,
                (
                    self.__name,
                    self.__email,
                    self.__phone,
                    hashed_password,
                    role
                )
            )

            # Get automatically generated user ID
            new_user_id = cursor.lastrowid

            # Step 2: If Driver, insert into drivers table
            if role == "Driver":

                driver_sql = """
                    INSERT INTO drivers
                    (user_id, license_no, is_available)
                    VALUES (%s, %s, %s)
                """

                cursor.execute(
                    driver_sql,
                    (new_user_id, license_no.strip(), True)
                )

            # Commit both operations together
            connection.commit()

            self.__user_id = new_user_id
            self.__role = role
            self.__password = None

            print("User registered successfully!")
            print("User ID:", self.__user_id)

            if role == "Driver":
                print("Driver record created successfully!")

            return True

        except Exception as e:

            connection.rollback()

            print("Registration Error:", e)

            return False

        finally:

            if cursor:
                cursor.close()

            db.close()

    # Login user from MySQL
    @staticmethod
    def login(db, email, password):

        connection = db.connect()

        if connection is None:
            return None

        cursor = None

        try:
            cursor = connection.cursor()

            sql = """
                SELECT user_id, name, email, phone, password, role
                FROM users
                WHERE email = %s
            """

            cursor.execute(sql, (email,))
            user = cursor.fetchone()

            if user is None:
                print("User not found.")
                return None

            if User.verify_password(password, user["password"]):

                print("Login successful!")

                del user["password"]

                return user

            else:
                print("Incorrect password.")
                return None

        except Exception as e:

            print("Login Error:", e)
            return None

        finally:

            if cursor:
                cursor.close()

            db.close()

    # Display user information
    def display_info(self):

        print("User ID:", self.__user_id)
        print("Name:", self.__name)
        print("Email:", self.__email)
        print("Phone:", self.__phone)
        print("Role:", self.__role)
