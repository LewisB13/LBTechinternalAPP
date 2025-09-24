import tkinter as tk
from tkinter import messagebox
import sqlite3

class EditStaffPage:
    def __init__(self, parent, theme):
        self.top = tk.Toplevel(parent)
        self.top.title("Edit Staff")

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

        self.label_select_staff = tk.Label(input_frame, text="Select Staff:", font=("Arial", 12), anchor="w")

        self.staff_details = self.get_staff_details()  # Get the list of staff details (ID, username, and email)
        self.selected_staff = tk.StringVar()
        self.staff_dropdown = tk.OptionMenu(input_frame, self.selected_staff, *self.staff_details,
                                            command=self.load_staff_details)  # Added command
        self.staff_dropdown.config(font=("Arial", 12))  # Set font size for dropdown
        self.staff_dropdown.grid(row=0, column=1, padx=10, pady=5, sticky="ew")

        self.label_username = tk.Label(input_frame, text="Username:", font=("Arial", 12), anchor="w")
        self.label_role = tk.Label(input_frame, text="Role:", font=("Arial", 12), anchor="w")
        self.label_email = tk.Label(input_frame, text="Email:", font=("Arial", 12), anchor="w")
        self.label_password = tk.Label(input_frame, text="Password:", font=("Arial", 12), anchor="w")
        self.label_confirm_password = tk.Label(input_frame, text="Confirm Password:", font=("Arial", 12), anchor="w")

        self.entry_username = tk.Entry(input_frame, font=("Arial", 12))
        self.entry_role = tk.Entry(input_frame, font=("Arial", 12))
        self.entry_email = tk.Entry(input_frame, font=("Arial", 12))
        self.entry_password = tk.Entry(input_frame, show="*", font=("Arial", 12))
        self.entry_confirm_password = tk.Entry(input_frame, show="*", font=("Arial", 12))

        self.save_button = tk.Button(
            input_frame, text="Update", font=("Arial", 12),
            command=self.save_staff, bg=theme["button"], fg=theme["text"],
            activebackground=theme["button_active"]
        )
        self.cancel_button = tk.Button(
            input_frame, text="Cancel", font=("Arial", 12),
            command=self.top.destroy, bg=theme["button"], fg=theme["text"],
            activebackground=theme["button_active"]
        )

        # Grid layout to arrange widgets with spacing and padding
        self.label_select_staff.grid(row=0, column=0, padx=(10, 0), pady=5, sticky="w")
        self.label_username.grid(row=1, column=0, padx=(10, 0), pady=5, sticky="w")
        self.label_role.grid(row=2, column=0, padx=(10, 0), pady=5, sticky="w")
        self.label_email.grid(row=3, column=0, padx=(10, 0), pady=5, sticky="w")
        self.label_password.grid(row=4, column=0, padx=(10, 0), pady=5, sticky="w")
        self.label_confirm_password.grid(row=5, column=0, padx=(10, 0), pady=5, sticky="w")

        self.entry_username.grid(row=1, column=1, padx=10, pady=5, sticky="ew")
        self.entry_role.grid(row=2, column=1, padx=10, pady=5, sticky="ew")
        self.entry_email.grid(row=3, column=1, padx=10, pady=5, sticky="ew")
        self.entry_password.grid(row=4, column=1, padx=10, pady=5, sticky="ew")
        self.entry_confirm_password.grid(row=5, column=1, padx=10, pady=5, sticky="ew")

        self.save_button.grid(row=6, column=0, columnspan=2, pady=10, sticky="ew")
        self.cancel_button.grid(row=7, column=0, columnspan=2, pady=5, sticky="ew")

        # Configure column weights to center the input fields and expand the remaining space
        input_frame.columnconfigure(0, weight=1)
        input_frame.columnconfigure(1, weight=3)

    def get_staff_details(self):
        try:
            with sqlite3.connect('refurbishment.db') as connection:
                cursor = connection.cursor()
                cursor.execute("SELECT UserID, Username, Email FROM Users;")
                staff_details = cursor.fetchall()
                return [f"UserID: {detail[0]} - Username: {detail[1]} - Email: {detail[2]}" for detail in staff_details]
        except sqlite3.Error as error:
            print("Error while connecting to SQLite:", error)
            return []

    def load_staff_details(self, selected_staff):
        if not selected_staff:
            return

        staff_id = selected_staff.split("UserID: ")[1].split(" - ")[0]

        try:
            with sqlite3.connect('refurbishment.db') as connection:
                cursor = connection.cursor()
                cursor.execute("SELECT Username, Role, Email FROM Users WHERE UserID = ?;", (staff_id,))
                staff_details = cursor.fetchone()
                if staff_details:
                    self.entry_username.delete(0, tk.END)
                    self.entry_username.insert(0, staff_details[0])
                    self.entry_role.delete(0, tk.END)
                    self.entry_role.insert(0, staff_details[1])
                    self.entry_email.delete(0, tk.END)
                    self.entry_email.insert(0, staff_details[2])
        except sqlite3.Error as error:
            print("Error while connecting to SQLite:", error)

    def save_staff(self):
        selected_staff = self.selected_staff.get()
        staff_id = selected_staff.split("UserID: ")[1].split(" - ")[0]

        username = self.entry_username.get()
        role = self.entry_role.get()
        email = self.entry_email.get()
        password = self.entry_password.get()
        confirm_password = self.entry_confirm_password.get()

        if not username or not role or not email:
            messagebox.showerror("Error", "Please fill in all required fields.")
            return

        if password != confirm_password:
            messagebox.showerror("Error", "Password and Confirm Password do not match.")
            return

        confirm = messagebox.askyesno("Confirmation", "Save changes for this staff member?")
        if confirm:
            try:
                with sqlite3.connect('refurbishment.db') as connection:
                    cursor = connection.cursor()
                    cursor.execute("UPDATE Users SET Username = ?, Role = ?, Email = ?, Password = ? WHERE UserID = ?;",
                                   (username, role, email, password, staff_id))
                    connection.commit()
                    self.top.destroy()
                    messagebox.showinfo("Success", "Staff member details updated successfully!")

            except sqlite3.Error as error:
                print("Error while connecting to SQLite:", error)

if __name__ == "__main__":
    root = tk.Tk()
    theme = {"bg": "white", "text": "black", "button": "blue", "button_active": "lightblue"}

    app = EditStaffPage(root, theme)
    root.mainloop()
