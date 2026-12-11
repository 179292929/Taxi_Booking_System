
from datetime import datetime


class Notification:

    def __init__(self, notification_id, user, message):
        self.__notification_id = notification_id
        self.__user = user
        self.__message = message
        self.__sent_at = datetime.now()
        self.__is_read = False

    # Get notification ID
    def get_notification_id(self):
        return self.__notification_id

    # Get notification message
    def get_message(self):
        return self.__message

    # Get notification time
    def get_sent_at(self):
        return self.__sent_at

    # Mark notification as read
    def mark_as_read(self):
        self.__is_read = True
        print("Notification marked as read.")

    # Check notification status
    def is_read(self):
        return self.__is_read

    # Display notification
    def display_notification(self):
        print("\n===== NOTIFICATION =====")
        print("Notification ID:", self.__notification_id)
        print("User:", self.__user.get_name())
        print("Message:", self.__message)
        print("Sent At:", self.__sent_at)
        print("Read:", self.__is_read)