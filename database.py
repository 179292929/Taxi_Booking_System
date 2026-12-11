
import pymysql


class Database:

    def __init__(self):
        self.connection = None

    # Connect Python with MySQL
    def connect(self):
        try:
            self.connection = pymysql.connect(
                host="localhost",
                port=3306,
                user="root",
                password="prasana@2007",
                database="taxi_booking_system",
                cursorclass=pymysql.cursors.DictCursor
            )

            print("Database connected successfully!")

            return self.connection

        except pymysql.MySQLError as e:
            print("Connection Error:", e)
            return None

    # Close database connection
    def close(self):
        if self.connection and self.connection.open:
            self.connection.close()
            print("Database connection closed.")
