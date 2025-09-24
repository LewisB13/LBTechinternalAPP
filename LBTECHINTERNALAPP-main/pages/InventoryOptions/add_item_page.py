import tkinter as tk
from tkinter import ttk
from tkcalendar import DateEntry  # Import the date entry widget
import sqlite3
import re  # For regular expression operations

class AddItemPage:
    def __init__(self, parent, theme, database_path='refurbishment.db'):
        self.theme = theme
        self.top = tk.Toplevel(parent)
        self.top.title("Add Item")
        self.top.geometry("400x400")

        # Database path
        self.database_path = database_path

        # Create Combobox for item types and populate it from the database
        self.type_var = tk.StringVar()
        self.type_combobox = ttk.Combobox(self.top, textvariable=self.type_var)
        self.type_combobox.pack(pady=10)

        # Populate the Combobox with item types from the database
        self.populate_item_types()

        # Text Entry Fields
        self.serial_number_entry = self.create_entry("Serial Number:")
        self.description_entry = self.create_entry("Description:")
        self.condition_entry = self.create_entry("Condition:")
        self.purchase_price_entry = self.create_entry("Purchase Price:", "double")
        self.sale_price_entry = self.create_entry("Sale Price:", "double")
        self.quantity_entry = self.create_entry("Quantity:", "int")
        self.purchase_date_entry = self.create_entry("Purchase Date:", "date")
        self.notes_entry = self.create_entry("Notes:")

        # Create "Add Item" button
        add_button = tk.Button(self.top, text="Add Item", command=self.add_item)
        add_button.pack(pady=10)

    def create_entry(self, label_text, entry_type="text"):
        label = tk.Label(self.top, text=label_text)
        label.pack()

        if entry_type == "date":
            entry = DateEntry(self.top, width=12, background='darkblue', foreground='white', borderwidth=2)
        elif entry_type == "int":
            vcmd = (self.top.register(self.validate_int), '%P')
            entry = tk.Entry(self.top, validate="key", validatecommand=vcmd)
        elif entry_type == "double":
            vcmd = (self.top.register(self.validate_double), '%P')
            entry = tk.Entry(self.top, validate="key", validatecommand=vcmd)
        else:
            entry = tk.Entry(self.top)
        entry.pack()
        return entry

    def validate_int(self, P):
        return P.isdigit() or P == ""

    def validate_double(self, P):
        if P in ("", "-", ".", "-."):
            return True
        try:
            float(P)
            return True
        except ValueError:
            return False

    def populate_item_types(self):
        try:
            conn = sqlite3.connect(self.database_path)
            cursor = conn.cursor()

            cursor.execute('SELECT TypeName FROM ItemTypes')
            item_types = [row[0] for row in cursor.fetchall()]

            self.type_combobox['values'] = item_types

            conn.close()
        except sqlite3.Error as e:
            print("SQLite error:", e)

    def add_item(self):
        selected_type = self.type_var.get()

        serial_number = self.serial_number_entry.get()
        description = self.description_entry.get()
        condition = self.condition_entry.get()
        purchase_price = self.purchase_price_entry.get()
        sale_price = self.sale_price_entry.get()
        quantity = self.quantity_entry.get()
        purchase_date = self.purchase_date_entry.get()
        notes = self.notes_entry.get()

        if not self.validate_fields(serial_number, description, purchase_price, sale_price, quantity):
            return

        try:
            conn = sqlite3.connect(self.database_path)
            cursor = conn.cursor()

            cursor.execute('''
                INSERT INTO Inventory (SerialNumber, Description, Type, Condition, PurchasePrice,
                SalePrice, Quantity, PurchaseDate, Notes) 
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                (serial_number, description, selected_type, condition, purchase_price,
                sale_price, quantity, purchase_date, notes))

            conn.commit()
            conn.close()
            self.top.destroy()
        except sqlite3.Error as e:
            print("SQLite error:", e)

    def validate_fields(self, serial_number, description, purchase_price, sale_price, quantity):
        # Add your validation logic here
        return True

if __name__ == "__main__":
    root = tk.Tk()
    app = AddItemPage(root, None)
    root.mainloop()
