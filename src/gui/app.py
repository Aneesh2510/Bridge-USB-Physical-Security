import customtkinter as ctk
from src.gui.login import LoginApp
# Dashboard import will be added later

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue") # We will override specific colors for Red theme

class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Bridge USB Physical Security - Expert Edition")
        self.geometry("1000x700")
        self.resizable(False, False)
        
        # Configure Grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Start with Login
        self.show_login()

    def show_login(self):
        for widget in self.winfo_children():
            widget.destroy()
        self.login_frame = LoginApp(self, self.on_login_success)

    def on_login_success(self, role):
        print(f"Logged in as {role}")
        self.show_dashboard(role)

    def show_dashboard(self, role):
        for widget in self.winfo_children():
            widget.destroy()
        
        from src.gui.dashboard import Dashboard
        # In a real app we'd pass the actual email from auth, passing placeholder if unknown
        email = getattr(self.login_frame, 'user_email', 'unknown@example.com')
        self.dashboard = Dashboard(self, role, email)

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()
