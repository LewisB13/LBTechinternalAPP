import tkinter as tk
from tkinter import messagebox
import sqlite3

class AddStaffPage:
    def __init__(self, parent, theme):
        self.top = tk.Toplevel(parent)
        self.top.title("Add Staff")

        # Calculate the coordinates for centering the window on top of the parent
        parent_x = parent.winfo_x()
        parent_y = parent.winfo_y()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()
        x = parent_x + (parent_width - 800) // 2
        y = parent_y + (parent_height - 400) // 2

        self.top.geometry(f"800x400+{x}+{y}")  # Specify size and position
        self.theme = theme  # Use the theme

        # Create a frame to hold the input fields and buttons
        input_frame = tk.Frame(self.top, bg=theme["bg"])
        input_frame.pack(expand=True, fill="both", padx=0, pady=0)

        self.label_username = tk.Label(input_frame, text="Username:", font=("Arial", 14), anchor="w")
        self.label_password = tk.Label(input_frame, text="Password:", font=("Arial", 14), anchor="w")
        self.label_confirm_password = tk.Label(input_frame, text="Confirm Password:", font=("Arial", 14), anchor="w")
        self.label_role = tk.Label(input_frame, text="Role:", font=("Arial", 14), anchor="w")
        self.label_email = tk.Label(input_frame, text="Email:", font=("Arial", 14), anchor="w")

        self.entry_username = tk.Entry(input_frame, font=("Arial", 14))
        self.entry_password = tk.Entry(input_frame, show="*", font=("Arial", 14))
        self.entry_confirm_password = tk.Entry(input_frame, show="*", font=("Arial", 14))
        self.entry_role = tk.Entry(input_frame, font=("Arial", 14))
        self.entry_email = tk.Entry(input_frame, font=("Arial", 14))

        self.add_button = tk.Button(
            input_frame, text="Add", font=("Arial", 14),
            command=self.add_staff, bg=theme["button"], fg=theme["text"],
            activebackground=theme["button_active"]
        )
        self.cancel_button = tk.Button(
            input_frame, text="Cancel", font=("Arial", 14),
            command=self.top.destroy, bg=theme["button"], fg=theme["text"],
            activebackground=theme["button_active"]
        )

        # Grid layout to arrange widgets with spacing and padding
        self.label_username.grid(row=0, column=0, padx=(10, 0), pady=10, sticky="w")
        self.label_password.grid(row=1, column=0, padx=(10, 0), pady=10, sticky="w")
        self.label_confirm_password.grid(row=2, column=0, padx=(10, 0), pady=10, sticky="w")
        self.label_role.grid(row=3, column=0, padx=(10, 0), pady=10, sticky="w")
        self.label_email.grid(row=4, column=0, padx=(10, 0), pady=10, sticky="w")

        self.entry_username.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        self.entry_password.grid(row=1, column=1, padx=10, pady=10, sticky="ew")
        self.entry_confirm_password.grid(row=2, column=1, padx=10, pady=10, sticky="ew")
        self.entry_role.grid(row=3, column=1, padx=10, pady=10, sticky="ew")
        self.entry_email.grid(row=4, column=1, padx=10, pady=10, sticky="ew")

        self.add_button.grid(row=5, column=0, columnspan=2, pady=20, sticky="ew")
        self.cancel_button.grid(row=6, column=0, columnspan=2, pady=10, sticky="ew")

        # Configure column weights to center the input fields and expand the remaining space
        input_frame.columnconfigure(0, weight=1)
        input_frame.columnconfigure(1, weight=3)

    def add_staff(self):
        username = self.entry_username.get()
        password = self.entry_password.get()
        confirm_password = self.entry_confirm_password.get()
        role = self.entry_role.get()
        email = self.entry_email.get()

        if not username or not password or not role or not email:
            messagebox.showerror("Error", "Please fill in all fields.")
            return

        if password != confirm_password:
            messagebox.showerror("Error", "Password and Confirm Password do not match.")
            return

        confirm = messagebox.askyesno("Confirmation", "Add this staff member?")
        if confirm:
            try:
                with sqlite3.connect('refurbishment.db') as connection:
                    cursor = connection.cursor()
                    cursor.execute("INSERT INTO Users (Username, Password, Role, Email) VALUES (?, ?, ?, ?);",
                                   (username, password, role, email))
                    connection.commit()
                    self.top.destroy()
                    messagebox.showinfo("Success", "Staff member added successfully!")

            except sqlite3.Error as error:
                print("Error while connecting to SQLite:", error)

if __name__ == "__main__":
    root = tk.Tk()
    theme = {"bg": "white", "text": "black", "button": "blue", "button_active": "lightblue"}

    app = AddStaffPage(root, theme)
    root.mainloop()
