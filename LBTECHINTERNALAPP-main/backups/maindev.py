import tkinter as tk
from tkinter import messagebox
import sqlite3

class LoginFormApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")

        # Define Light and Dark themes
        self.LIGHT_THEME = {
            "bg": "#F0F0F0",
            "fg": "#000000",
            "button": "#CCCCCC",
            "button_active": "#AAAAAA",
            "text": "#000000",
            "entry_fg": "#000000",
            "entry_bg": "white",
            "highlight": "#64B5F6"
        }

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

        self.current_theme = self.LIGHT_THEME

        # Create a frame for better organization
        self.frame = tk.Frame(self.root)
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

        # Title label
        self.title_label = tk.Label(self.frame, text="Login", font=("Arial", 18, "bold"))
        self.title_label.grid(row=0, column=0, columnspan=4, pady=(20, 10))

        # Username label and entry (spanning two columns)
        self.username_label = tk.Label(self.frame, text="Username:", font=("Arial", 14))
        self.username_label.grid(row=1, column=0, pady=5, sticky="e")
        self.username_entry = self.create_text_entry(self.frame, font=("Arial", 14))
        self.username_entry.grid(row=1, column=1, pady=5, sticky="ew", columnspan=3)

        # Password label and entry (spanning two columns)
        self.password_label = tk.Label(self.frame, text="Password:", font=("Arial", 14))
        self.password_label.grid(row=2, column=0, pady=5, sticky="e")
        self.password_entry = self.create_text_entry(self.frame, font=("Arial", 14), show="*")
        self.password_entry.grid(row=2, column=1, pady=5, sticky="ew", columnspan=3)

        # Login button
        self.login_button = tk.Button(self.frame, text="Login", font=("Arial", 14), command=self.attempt_login)
        self.login_button.grid(row=3, column=0, columnspan=4, pady=10, sticky="nsew")

        # Dark mode toggle button
        self.dark_mode_button = tk.Button(self.frame, text="Toggle Dark Mode", font=("Arial", 14), command=self.toggle_dark_mode)
        self.dark_mode_button.grid(row=4, column=0, columnspan=4, pady=10, sticky="nsew")

        # Bind the enter key to attempt login
        self.root.bind("<Return>", self.attempt_login)

        # Configure grid rows and columns to expand with window resizing
        for i in range(5):
            self.frame.rowconfigure(i, weight=1)
        for i in range(4):
            self.frame.columnconfigure(i, weight=1)

        # Autoscale text
        self.autosize_text()

    def create_text_entry(self, parent, **options):
        entry = tk.Entry(parent, **options)
        entry.config(
            borderwidth=0,
            highlightthickness=1,
            highlightcolor="gray",
            font=options["font"]
        )
        return entry

    def connect_to_db(self):
        return sqlite3.connect('../refurbishment.db')

    def attempt_login(self, event=None):
        username = self.username_entry.get()
        password = self.password_entry.get()
        if self.check_login(username, password):
            self.launch_entry_manager(username)
            print(f"User {username} has logged in.")
        else:
            messagebox.showerror("Invalid Info", "Invalid username or password.")

    def check_login(self, username, password):
        conn = self.connect_to_db()
        c = conn.cursor()
        c.execute("SELECT * FROM Users WHERE Username = ? AND Password = ?", (username, password))
        user = c.fetchone()
        conn.close()
        return user is not None

    def launch_entry_manager(self, username):
        # Here you can call or launch your EntryManagerApp
        print(f"Logged in as {username}")

    def toggle_dark_mode(self):
        # Toggle between light and dark themes
        self.current_theme = self.DARK_THEME if self.current_theme == self.LIGHT_THEME else self.LIGHT_THEME
        self.update_theme()

    def update_theme(self):
        # Update the theme of all widgets
        for widget in self.frame.winfo_children():
            widget_class = widget.winfo_class()
            if widget_class == "Button":
                self.apply_rounded_button_style(widget)
            elif widget_class == "Label":
                widget.config(bg=self.current_theme["bg"], fg=self.current_theme["fg"])
            elif widget_class == "Entry":
                widget.config(bg=self.current_theme["entry_bg"], fg=self.current_theme["text"], insertbackground=self.current_theme["text"])
            else:
                widget.config(bg=self.current_theme["bg"], fg=self.current_theme["fg"])
        self.frame.config(bg=self.current_theme["bg"])
        self.title_label.config(bg=self.current_theme["bg"], fg=self.current_theme["fg"])
        self.root.config(bg=self.current_theme["bg"])

    def apply_rounded_button_style(self, button):
        # Apply rounded button style
        button.config(
            bg=self.current_theme["button"],
            fg=self.current_theme["text"],
            activebackground=self.current_theme["button_active"],
            borderwidth=0,
            highlightthickness=0,
            font=("Arial", 10)
        )

    def autosize_text(self, event=None):
        # Dynamically adjust font size based on window width
        window_width = self.root.winfo_width()
        font_size = max(int(window_width / 30), 10)
        label_font = ("Arial", font_size)
        button_font = ("Arial", font_size - 2)

        # Update font for labels
        self.username_label.config(font=label_font)
        self.password_label.config(font=label_font)

        # Update font for buttons
        self.login_button.config(font=button_font)
        self.dark_mode_button.config(font=button_font)

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginFormApp(root)
    root.mainloop()
