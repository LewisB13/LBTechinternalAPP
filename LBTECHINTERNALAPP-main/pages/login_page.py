import tkinter as tk
from tkinter import messagebox
import sqlite3
from pages.main_menu_page import MainMenuPage  # Import the MainMenuPage class

class LoginPage:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")

        # Calculate the screen width and height
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        # Calculate the x and y coordinates for the center of the screen
        x = (screen_width - 400) // 2  # 400 is the width of the login window
        y = (screen_height - 300) // 2  # 300 is the height of the login window

        # Set the login window's position
        self.root.geometry(f"400x300+{x}+{y}")

        # Dark theme settings
        self.DARK_THEME = {
            "bg": "#1C1C1E",
            "fg": "#F2F2F7",
            "button": "#2C2C2E",
            "button_active": "#3A3A3C",
            "text": "#F2F2F7",
            "entry_bg": "#2C2C2E",
            "entry_fg": "#F2F2F7",
            "highlight": "#5E5CE6"
        }

        # Create a frame for better organization
        self.frame = tk.Frame(self.root, bg=self.DARK_THEME["bg"])
        self.frame.pack(expand=True, fill="both", padx=0, pady=0)

        # Title label
        self.title_label = tk.Label(
            self.frame, text="Login", font=("Arial", 18, "bold"),
            bg=self.DARK_THEME["bg"], fg=self.DARK_THEME["fg"]
        )
        self.title_label.grid(row=0, column=0, columnspan=4, pady=(20, 10))

        # Username label and entry
        self.username_label = tk.Label(
            self.frame, text="Username:", font=("Arial", 14),
            bg=self.DARK_THEME["bg"], fg=self.DARK_THEME["fg"]
        )
        self.username_label.grid(row=1, column=0, pady=5, sticky="e")
        self.username_entry = tk.Entry(
            self.frame, font=("Arial", 14),
            bg=self.DARK_THEME["entry_bg"], fg=self.DARK_THEME["entry_fg"],
            insertbackground=self.DARK_THEME["text"],
            borderwidth=0, highlightthickness=0  # Remove borders
        )
        self.username_entry.grid(row=1, column=1, pady=5, sticky="ew", columnspan=3)

        # Password label and entry
        self.password_label = tk.Label(
            self.frame, text="Password:", font=("Arial", 14),
            bg=self.DARK_THEME["bg"], fg=self.DARK_THEME["fg"]
        )
        self.password_label.grid(row=2, column=0, pady=5, sticky="e")
        self.password_entry = tk.Entry(
            self.frame, font=("Arial", 14), show="*",
            bg=self.DARK_THEME["entry_bg"], fg=self.DARK_THEME["entry_fg"],
            insertbackground=self.DARK_THEME["text"],
            borderwidth=0, highlightthickness=0  # Remove borders
        )
        self.password_entry.grid(row=2, column=1, pady=5, sticky="ew", columnspan=3)

        # Login button
        self.login_button = tk.Button(
            self.frame, text="Login", font=("Arial", 14), command=self.attempt_login,
            bg=self.DARK_THEME["button"], fg=self.DARK_THEME["text"],
            activebackground=self.DARK_THEME["button_active"]
        )
        self.login_button.grid(row=3, column=0, columnspan=4, pady=10, sticky="nsew")

        # Bind the enter key to attempt login
        self.root.bind("<Return>", self.attempt_login)

        # Configure grid rows and columns to expand with window resizing
        for i in range(4):
            self.frame.rowconfigure(i, weight=1)
        for i in range(4):
            self.frame.columnconfigure(i, weight=1)

    def connect_to_db(self):
        return sqlite3.connect('refurbishment.db')

    def attempt_login(self, event=None):
        username = self.username_entry.get()
        password = self.password_entry.get()
        if self.check_login(username, password):
            self.launch_main_menu(username)
            self.root.withdraw()  # Hide the login window
        else:
            messagebox.showerror("Invalid Info", "Invalid username or password.")

    def check_login(self, username, password):
        conn = self.connect_to_db()
        c = conn.cursor()
        c.execute("SELECT * FROM Users WHERE Username = ? AND Password = ?", (username, password))
        user = c.fetchone()
        conn.close()
        return user is not None

    def launch_main_menu(self, username):
        # Open the main menu centered and maximized
        main_menu_root = tk.Toplevel(self.root)
        main_menu_root.title("Main Menu")

        # Calculate the screen width and height
        screen_width = main_menu_root.winfo_screenwidth()
        screen_height = main_menu_root.winfo_screenheight()

        # Set the main menu window's size and position (adjust width and height as needed)
        width = 800  # Adjust the width as needed
        height = 600  # Adjust the height as needed
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2

        # Set the main menu window's position and size
        main_menu_root.geometry(f"{width}x{height}+{x}+{y}")

        main_menu_app = MainMenuPage(main_menu_root, username)


if __name__ == "__main__":
    root = tk.Tk()
    app = LoginPage(root)
    root.mainloop()
