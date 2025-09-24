import tkinter as tk
from tkinter import ttk
import sqlite3

from pages.InventoryOptions.add_item_page import AddItemPage

class InventoryManagementPage:

    def __init__(self, parent, theme):
        self.theme = theme
        self.top = tk.Toplevel(parent)
        self.top.title("Inventory Management")
        main_width = parent.winfo_width()
        main_height = parent.winfo_height()
        x = parent.winfo_x()
        y = parent.winfo_y()
        self.top.geometry(f"{main_width}x{main_height}+{x}+{y}")
        self.top.configure(bg=theme["bg"])

        # Grid Frame for buttons and treeview
        grid_frame = tk.Frame(self.top, bg=theme["bg"])
        grid_frame.pack(expand=True, fill="both", padx=20, pady=20)

        # Title label
        title_label = tk.Label(grid_frame, text="Inventory Management Page", font=("Arial", 18, "bold"), bg=theme["bg"], fg=theme["fg"])
        title_label.grid(row=0, column=0, columnspan=2, pady=(20, 10))

        # Button Grid
        self.create_button(grid_frame, "Add Item", self.on_add_item_click, 1, 0, theme)
        self.create_button(grid_frame, "Edit Item", self.on_edit_item_click, 1, 1, theme)
        self.create_button(grid_frame, "Delete Item", self.on_delete_item_click, 2, 0, theme)
        self.create_button(grid_frame, "View All Items", self.on_view_all_click, 2, 1, theme)

        # Search Entry and Search Button
        search_label = tk.Label(grid_frame, text="Search:", bg=theme["bg"], fg=theme["fg"])
        search_label.grid(row=3, column=0, pady=(10, 0))

        self.search_entry = tk.Entry(grid_frame, bg=theme["entry_bg"], fg=theme["entry_fg"], width=75)
        self.search_entry.grid(row=3, column=1, pady=(10, 0))
        self.search_entry.bind('<Return>', self.on_search_enter)  # Bind Enter key press event

        search_button = tk.Button(grid_frame, text="Search", font=("Arial", 12), command=self.on_search_click, bg=theme["button"], fg=theme["text"], activebackground=theme["button_active"])
        search_button.grid(row=3, column=2, pady=(10, 0))

        # Inventory Table (Treeview widget)
        self.inventory_table = ttk.Treeview(grid_frame, columns=(
        "SerialNumber", "Description", "Type", "Condition", "Notes", "Quantity"), show="headings")
        self.inventory_table.heading("#1", text="Serial Number")
        self.inventory_table.heading("#2", text="Description")
        self.inventory_table.heading("#3", text="Type")
        self.inventory_table.heading("#4", text="Condition")
        self.inventory_table.heading("#6", text="Notes")
        self.inventory_table.heading("#5", text="Quantity")

        self.inventory_table.grid(row=4, column=0, columnspan=3, pady=10, sticky="nsew")

        # Set alternating row colors (gray-white-gray-white) by binding to a virtual event
        self.inventory_table.bind("<<TreeviewOpen>>", self.set_alternating_row_colors)

        # Separate Frame for Back Button
        back_frame = tk.Frame(self.top, bg=theme["bg"])
        back_frame.pack(side="bottom", fill="x")

        back_button = tk.Button(back_frame, text="Back", font=("Arial", 14), command=self.top.destroy, bg=theme["button"], fg=theme["text"], activebackground=theme["button_active"])
        back_button.pack(pady=20, fill="x")

    def create_button(self, parent, text, command, row, col, theme):
        button = tk.Button(parent, text=text, font=("Arial", 14), command=command, bg=theme["button"], fg=theme["text"], activebackground=theme["button_active"])
        button.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
        parent.grid_rowconfigure(row, weight=1)
        parent.grid_columnconfigure(col, weight=1)

    def on_add_item_click(self):
        # Open the add_item_page.py script
        add_item_page = AddItemPage(self.top, self.theme)  # Pass only the parent window and theme

    def on_edit_item_click(self):
        # Implement code to edit a selected item from the inventory
        pass

    def on_delete_item_click(self):
        # Implement code to delete selected items from the inventory
        pass

    def on_view_all_click(self):
        # Implement code to view all items in the inventory
        pass

    def on_search_click(self):
        search_query = self.search_entry.get().lower()
        all_data = self.fetch_inventory_data()

        # Filter data based on search query in any field
        filtered_data = [item for item in all_data if search_query in str(item.values()).lower()]

        # Repopulate the treeview with filtered data
        self.populate_treeview(filtered_data)

    def on_search_enter(self, event):
        self.on_search_click()  # Trigger search when Enter key is pressed

    def set_alternating_row_colors(self, event):
        for i, item in enumerate(self.inventory_table.get_children(), start=1):
            if i % 2 == 0:
                self.inventory_table.item(item, tags=("grayrow",))
            else:
                self.inventory_table.item(item, tags=("whiterow",))

    def fetch_inventory_data(self):
        data = []
        try:
            # Connect to your database
            conn = sqlite3.connect('refurbishment.db')
            cursor = conn.cursor()

            # Execute a query to fetch data
            cursor.execute("SELECT SerialNumber, Description, Type, Condition, Notes, Quantity FROM Inventory")
            rows = cursor.fetchall()

            # Convert rows to dictionaries
            for row in rows:
                item = {
                    "SerialNumber": row[0],
                    "Description": row[1],
                    "Type": row[2],
                    "Condition": row[3],
                    "Notes": row[5],
                    "Quantity": row[4]
                }
                data.append(item)

            conn.close()
        except Exception as e:
            print(f"Error connecting to database: {e}")

        return data

    def populate_treeview(self, data):
        # Clear existing data in the treeview
        for item in self.inventory_table.get_children():
            self.inventory_table.delete(item)

        # Add new data
        for item in data:
            self.inventory_table.insert("", "end", values=(
                item["SerialNumber"],
                item["Description"],
                item["Type"],
                item["Condition"],
                item["Notes"],
                item["Quantity"]
            ), iid=item["SerialNumber"])  # Specify the 'iid' as the unique identifier

if __name__ == "__main__":
    root = tk.Tk()
    theme = {"bg": "#1C1C1E", "fg": "#F2F2F7", "button": "#2C2C2E", "button_active": "#3A3A3C", "text": "#F2F2F7", "entry_bg": "#2C2C2E", "entry_fg": "#F2F2F7"}
    app = InventoryManagementPage(root, theme)
    root.mainloop()
