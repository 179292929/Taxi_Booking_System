
import tkinter as tk

from views.login_view import LoginView
from controllers.auth_controller import AuthController


def main():

    # Create Tkinter window
    root = tk.Tk()

    # Create authentication controller
    auth_controller = AuthController()

    # Create login page
    LoginView(root, auth_controller)

    # Run application
    root.mainloop()


if __name__ == "__main__":
    main()
