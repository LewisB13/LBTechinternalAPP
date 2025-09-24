import tkinter as tk
from tkinter import messagebox
import sqlite3

class DeleteStaffPage:
    def __init__(self, parent,theme):
        self.parent = parent


        self.top = tk.Toplevel(self.parent)
        self.top.title("Delete Staff")

        # Calculate the coordinates for centering the window on top of the parent
        parent_x = self.parent.winfo_x()
        parent_y = self.parent.winfo_y()
        parent_width = self.parent.winfo_width()
        parent_height = self.parent.winfo_height()
        x = parent_x + (parent_width - 800) // 2
        y = parent_y + (parent_height - 400) // 2

        self.top.geometry(f"800x400+{x}+{y}")  # Specify size and position
        self.theme = theme  # Use the theme

        self.staff_listbox = tk.Listbox(self.top, selectmode=tk.MULTIPLE)
        self.staff_listbox.pack(expand=True, fill='both', padx=10, pady=10)

        # Populate the listbox with staff members from the database
        self.populate_staff_listbox()

        self.delete_button = tk.Button(
            self.top, text="Delete", font=("Arial", 14),
            command=self.confirm_delete, bg=self.theme["button"], fg=self.theme["text"],
            activebackground=self.theme["button_active"]
        )
        self.delete_button.pack(pady=10)
        # Add a Back button
        self.add_back_button()

    def populate_staff_listbox(self):
        # Connect to the SQLite database
        try:
            with sqlite3.connect('refurbishment.db') as connection:
                cursor = connection.cursor()
                # Query to fetch staff members
                cursor.execute("SELECT UserID, Username FROM users;")
                staff_members = cursor.fetchall()
                # Populate the listbox with staff members
                for staff in staff_members:
                    self.staff_listbox.insert(tk.END, f"{staff[0]} - {staff[1]}")
        except sqlite3.Error as error:
            print("Error while connecting to SQLite:", error)

    def confirm_delete(self):
        selected_items = self.staff_listbox.curselection()
        if not selected_items:
            messagebox.showinfo("No Selection", "No staff members selected for deletion.")
            return

        # Confirm deletion with a messagebox
        confirmation = messagebox.askyesno("Confirm Deletion", "Are you sure you want to delete selected staff members?")
        if confirmation:
            # Delete selected staff members from the database
            self.delete_selected_staff(selected_items)
            messagebox.showinfo("Deletion Complete", "Selected staff members have been deleted.")
            # Refresh the listbox
            self.staff_listbox.delete(0, tk.END)
            self.populate_staff_listbox()

    def delete_selected_staff(self, selected_items):
        try:
            with sqlite3.connect('refurbishment.db') as connection:
                cursor = connection.cursor()
                for index in selected_items:
                    staff_id = self.staff_listbox.get(index).split(" - ")[0]
                    cursor.execute("DELETE FROM users WHERE UserID = ?", (staff_id,))
                connection.commit()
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

    app = DeleteStaffPage(root, theme)
    root.mainloop()
