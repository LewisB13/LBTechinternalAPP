import tkinter as tk
from pages.login_page import LoginPage

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginPage(root)
    root.mainloop()
