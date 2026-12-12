
import tkinter as tk

from views.login_view import LoginView
from controllers.auth_controller import AuthController


def main():

    root = tk.Tk()

    auth_controller = AuthController()

    LoginView(root, auth_controller)

    root.mainloop()


if __name__ == "__main__":
    main()
