import tkinter as tk
from Utils.dropbox_utils import upload_to_dropbox
from Utils.DropBoxAPI import DROPBOX_ACCESS_TOKEN
from pages.StaffOptions.staffManagementPage import StaffManagementPage
from pages.InventoryOptions.inventoryManagementPage import InventoryManagementPage  # Import InventoryManagementPage

class MainMenuPage:
    def __init__(self, root, username):
        self.root = root
        self.username = username
        self.frame = tk.Frame(self.root)
        self.staff_management_frame = None  # Initialize as None
        self.root.title("Main Menu")
        self.frame.pack(expand=True, fill="both", padx=20, pady=20)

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

        self.current_theme = self.DARK_THEME

        self.title_label = tk.Label(
            self.frame, text=f"Welcome, {username}!", font=("Arial", 18, "bold"),
            bg=self.DARK_THEME["bg"], fg=self.DARK_THEME["fg"]
        )
        self.title_label.grid(row=0, column=0, columnspan=2, pady=(20, 10))

        self.manage_staff_button = tk.Button(
            self.frame, text="Manage Staff", font=("Arial", 14),
            command=self.on_manage_staff_button_click,
            bg=self.DARK_THEME["button"], fg=self.DARK_THEME["text"],
            activebackground=self.DARK_THEME["button_active"]
        )
        self.manage_staff_button.grid(row=1, column=0, columnspan=2, pady=10, sticky="nsew")

        # Additional menu buttons
        self.inventory_management_button = tk.Button(
            self.frame, text="Inventory Management", font=("Arial", 14),
            command=self.on_inventory_management_button_click,
            bg=self.DARK_THEME["button"], fg=self.DARK_THEME["text"],
            activebackground=self.DARK_THEME["button_active"]
        )
        self.inventory_management_button.grid(row=2, column=0, columnspan=2, pady=10, sticky="nsew")

        self.manage_orders_button = tk.Button(
            self.frame, text="Manage Customer Orders", font=("Arial", 14),
            command=self.on_manage_orders_button_click,
            bg=self.DARK_THEME["button"], fg=self.DARK_THEME["text"],
            activebackground=self.DARK_THEME["button_active"]
        )
        self.manage_orders_button.grid(row=3, column=0, columnspan=2, pady=10, sticky="nsew")

        self.manage_refurbishments_button = tk.Button(
            self.frame, text="Manage Refurbishments", font=("Arial", 14),
            command=self.on_manage_refurbishments_button_click,
            bg=self.DARK_THEME["button"], fg=self.DARK_THEME["text"],
            activebackground=self.DARK_THEME["button_active"]
        )
        self.manage_refurbishments_button.grid(row=4, column=0, columnspan=2, pady=10, sticky="nsew")

        self.manage_costs_button = tk.Button(
            self.frame, text="Manage Costs and Expenses", font=("Arial", 14),
            command=self.on_manage_costs_button_click,
            bg=self.DARK_THEME["button"], fg=self.DARK_THEME["text"],
            activebackground=self.DARK_THEME["button_active"]
        )
        self.manage_costs_button.grid(row=5, column=0, columnspan=2, pady=10, sticky="nsew")

        # Create a "Close App" button at the bottom
        self.create_close_button()

        # Create an "Upload Database to Dropbox" button above the "Close App" button
        self.upload_to_dropbox_button = tk.Button(
            self.frame, text="Upload Database to Dropbox", font=("Arial", 14),
            command=self.on_upload_to_dropbox_button_click,
            bg=self.DARK_THEME["button"], fg=self.DARK_THEME["text"],
            activebackground=self.DARK_THEME["button_active"]
        )
        self.upload_to_dropbox_button.grid(row=7, column=0, columnspan=2, pady=10, sticky="nsew")

        for i in range(7):
            self.frame.rowconfigure(i, weight=1)
        for i in range(2):
            self.frame.columnconfigure(i, weight=1)

        self.update_theme()

    def create_close_button(self):
        close_button = tk.Button(
            self.frame, text="Close App", font=("Arial", 14),
            command=self.root.quit,
            bg=self.DARK_THEME["button"], fg=self.DARK_THEME["text"],
            activebackground=self.DARK_THEME["button_active"]
        )
        close_button.grid(row=8, column=0, columnspan=2, pady=10, sticky="nsew")

    def on_manage_staff_button_click(self):
        StaffManagementPage(self.root, self.DARK_THEME)

    def on_inventory_management_button_click(self):
        InventoryManagementPage(self.root, self.DARK_THEME)  # Open the Inventory Management page

    def on_manage_orders_button_click(self):
        # Implement code to handle "Manage Customer Orders" button click
        pass

    def on_manage_refurbishments_button_click(self):
        # Implement code to handle "Manage Refurbishments" button click
        pass

    def on_manage_costs_button_click(self):
        # Implement code to handle "Manage Costs and Expenses" button click
        pass

    def on_upload_to_dropbox_button_click(self):
        db_path = "refurbishment.db"  # Adjust as needed
        dropbox_path = "/refurbishment.db"  # Desired path in Dropbox
        upload_to_dropbox(DROPBOX_ACCESS_TOKEN, db_path, dropbox_path)
        print("Database uploaded to Dropbox.")

    def update_theme(self):
        for widget in self.frame.winfo_children():
            widget.config(bg=self.DARK_THEME["bg"], fg=self.DARK_THEME["fg"])
        self.frame.config(bg=self.DARK_THEME["bg"])
        self.root.config(bg=self.DARK_THEME["bg"])

if __name__ == "__main__":
    root = tk.Tk()
    app = MainMenuPage(root, "Username")
    app.update_theme()
    root.mainloop()
