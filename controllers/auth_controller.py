
from database import Database
from models.user import User


class AuthController:

    def __init__(self):
        self.db = Database()

    def login_user(self, email, password):

        # Call the existing User login method
        user = User.login(
            self.db,
            email,
            password
        )

        return user
