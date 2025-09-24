import tkinter as tk
from tkinter import ttk
import sqlite3

class ViewAllStaffPage:
    def __init__(self, parent):
        self.top = tk.Toplevel(parent)
        self.top.title("View All Staff")
        self.top.geometry("800x400")  # Adjust size as needed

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

        # Fetch and display data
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
                print("Successfully connected to database and data loaded")

        except sqlite3.Error as error:
            print("Error while connecting to sqlite:", error)