
from database import Database
from models.user import User


class AuthController:

    def __init__(self):
        self.db = Database()

    # Login existing user
    def login_user(self, email, password):

        user = User.login(
            self.db,
            email,
            password
        )

        return user

    # Register new user
    def register_user(self, name, email, phone, password, role):

        user = User(
            None,
            name,
            email,
            phone,
            password,
            role
        )

        success = user.register(
            self.db,
            role
        )

        return success
