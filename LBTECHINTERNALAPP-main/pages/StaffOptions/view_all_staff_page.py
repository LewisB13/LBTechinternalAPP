import tkinter as tk
from tkinter import ttk
import sqlite3

class ViewAllStaffPage:
    def __init__(self, parent, theme):
        self.top = tk.Toplevel(parent)
        self.top.title("View All Staff")

        # Calculate the coordinates for centering the window on top of the parent
        parent_x = parent.winfo_x()
        parent_y = parent.winfo_y()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()
        x = parent_x + (parent_width - 800) // 2
        y = parent_y + (parent_height - 400) // 2

        self.top.geometry(f"800x400+{x}+{y}")  # Specify size and position
        self.theme = theme  # Pass the theme to the ViewAllStaffPage

        self.tree = ttk.Treeview(self.top, columns=('UserID', 'Username', 'Role', 'Email'), show='headings')
        self.tree.pack(expand=True, fill='both')

        # Define columns
        self.tree.column('UserID', anchor=tk.CENTER, width=80)
        self.tree.column('Username', anchor=tk.CENTER, width=120)
        self.tree.column('Role', anchor=tk.CENTER, width=100)
        self.tree.column('Email', anchor=tk.CENTER, width=200)

        # Define headings
        self.tree.heading('UserID', text='UserID', anchor=tk.CENTER)
        self.tree.heading('Username', text='Username', anchor=tk.CENTER)
        self.tree.heading('Role', text='Role', anchor=tk.CENTER)
        self.tree.heading('Email', text='Email', anchor=tk.CENTER)

        # Add a Back button
        self.add_back_button()

        self.display_data()

    def display_data(self):
        try:
            # Connect to the SQLite database
            with sqlite3.connect('refurbishment.db') as connection:
                cursor = connection.cursor()

                # Query to fetch data from the users table
                cursor.execute("SELECT UserID, Username, Role, Email FROM users;")
                rows = cursor.fetchall()

                # Clear existing data in the treeview
                for i in self.tree.get_children():
                    self.tree.delete(i)

                # Insert new data
                for row in rows:
                    self.tree.insert('', tk.END, values=row)

                # Print success message only after successful data retrieval
                print("Successfully connected to the database and loaded data")

        except sqlite3.Error as error:
            print("Error while connecting to SQLite:", error)

    def add_back_button(self):
        back_button = tk.Button(
            self.top, text="Back", font=("Arial", 14),
            command=self.top.destroy, bg=self.theme["button"], fg=self.theme["text"],
            activebackground=self.theme["button_active"]
        )
        back_button.pack(side="bottom", pady=20, fill="x")

if __name__ == "__main__":
    root = tk.Tk()
    theme = {"bg": "white", "text": "black", "button": "blue", "button_active": "lightblue"}  # Define your theme
    ViewAllStaffPage(root, theme)
    root.mainloop()