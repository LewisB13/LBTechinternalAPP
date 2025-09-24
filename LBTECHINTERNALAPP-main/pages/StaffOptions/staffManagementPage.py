# staffManagementPage.py
from pages.StaffOptions.view_all_staff_page import ViewAllStaffPage
from pages.StaffOptions.delete_staff_page import DeleteStaffPage  # Import DeleteStaffPage
from pages.StaffOptions.add_staff_page import AddStaffPage
from pages.StaffOptions.edit_staff_page import EditStaffPage
import tkinter as tk

class StaffManagementPage:
    def __init__(self, parent, theme):
        self.theme = theme  # Assign the theme attribute
        self.top = tk.Toplevel(parent)
        self.top.title("Staff Management")
        main_width = parent.winfo_width()
        main_height = parent.winfo_height()
        x = parent.winfo_x()
        y = parent.winfo_y()
        self.top.geometry(f"{main_width}x{main_height}+{x}+{y}")
        self.top.configure(bg=theme["bg"])

        # Grid Frame for buttons
        grid_frame = tk.Frame(self.top, bg=theme["bg"])
        grid_frame.pack(expand=True, fill="both", padx=20, pady=20)

        # Title label
        title_label = tk.Label(
            grid_frame, text="Staff Management Page", font=("Arial", 18, "bold"),
            bg=theme["bg"], fg=theme["fg"]
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(20, 10))

        # Button Grid
        self.create_button(grid_frame, "Add Staff", self.on_add_click, 1, 0, theme)
        self.create_button(grid_frame, "Edit Staff", self.on_edit_click, 1, 1, theme)
        self.create_button(grid_frame, "Delete Staff", self.on_delete_click, 2, 0, theme)
        self.create_button(grid_frame, "View All Staff", self.on_view_all_click, 2, 1, theme)

        # Separate Frame for Back Button
        back_frame = tk.Frame(self.top, bg=theme["bg"])
        back_frame.pack(side="bottom", fill="x")

        back_button = tk.Button(
            back_frame, text="Back", font=("Arial", 14),
            command=self.top.destroy, bg=theme["button"], fg=theme["text"],
            activebackground=theme["button_active"]
        )
        back_button.pack(pady=20, fill="x")

    def create_button(self, parent, text, command, row, col, theme):
        button = tk.Button(
            parent, text=text, font=("Arial", 14), command=command,
            bg=theme["button"], fg=theme["text"],
            activebackground=theme["button_active"]
        )
        button.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
        parent.grid_rowconfigure(row, weight=1)
        parent.grid_columnconfigure(col, weight=1)

    # Placeholder methods for button actions
    def on_add_click(self):
        add_staff_page = AddStaffPage(self.top, self.theme)  # Pass only the parent window, no need to pass the theme

    def on_edit_click(self):
        edit_staff_page = EditStaffPage(self.top, self.theme)

    def on_delete_click(self):
        delete_staff_page = DeleteStaffPage(self.top, self.theme)  # Open the DeleteStaffPage

    def on_view_all_click(self):
        view_all_staff_page = ViewAllStaffPage(self.top, self.theme)  # Pass the theme
