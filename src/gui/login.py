import customtkinter as ctk
from tkinter import messagebox
from src.core.auth import AuthManager
from src.core.otp import OTPManager
from src.core.database import db

class LoginApp(ctk.CTkFrame):
    def __init__(self, master, on_login_success):
        super().__init__(master)
        self.master = master
        self.on_login_success = on_login_success
        self.pack(fill="both", expand=True)
        
        # State
        self.current_user_role = None
        self.generated_otp = None
        self.user_email = None

        # UI Setup
        self.setup_ui()

    def setup_ui(self):
        # Clear existing
        for widget in self.winfo_children():
            widget.destroy()

        # Header
        self.lbl_title = ctk.CTkLabel(self, text="BRIDGE SECURITY", font=("Roboto Medium", 24), text_color="#E53935")
        self.lbl_title.pack(pady=(40, 10))
        
        self.lbl_subtitle = ctk.CTkLabel(self, text="Authenticate to Access System", font=("Roboto", 14), text_color="gray")
        self.lbl_subtitle.pack(pady=(0, 30))

        # Inputs
        self.entry_user = ctk.CTkEntry(self, placeholder_text="Username", width=300)
        self.entry_user.pack(pady=10)
        
        self.entry_pass = ctk.CTkEntry(self, placeholder_text="Password", show="*", width=300)
        self.entry_pass.pack(pady=10)

        # Login Button
        self.btn_login = ctk.CTkButton(self, text="SECURE LOGIN", command=self.handle_login, fg_color="#E53935", hover_color="#B71C1C", width=300)
        self.btn_login.pack(pady=20)
        
        # Status
        self.lbl_status = ctk.CTkLabel(self, text="", text_color="red")
        self.lbl_status.pack(pady=5)

    def handle_login(self):
        user = self.entry_user.get()
        pwd = self.entry_pass.get()

        if not user or not pwd:
            self.lbl_status.configure(text="Credentials required", text_color="red")
            return

        auth_result = AuthManager.login(user, pwd)
        
        if auth_result["status"] == "success":
            self.current_user_role = auth_result["role"]
            self.user_email = auth_result["email"]
            
            if self.current_user_role == "Admin":
                self.show_otp_screen()
            else:
                self.on_login_success(self.current_user_role)
        else:
            self.lbl_status.configure(text="Access Denied: Invalid Credentials", text_color="red")

    def show_otp_screen(self):
        # Generate and Send OTP
        self.generated_otp = OTPManager.generate_otp()
        success = OTPManager.send_otp(self.user_email, self.generated_otp)
        
        if not success:
            messagebox.showerror("Error", "Failed to send OTP. Check logs/console.")
        
        # Clear UI for OTP
        for widget in self.winfo_children():
            widget.destroy()

        ctk.CTkLabel(self, text="TWO-FACTOR AUTHENTICATION", font=("Roboto Medium", 20), text_color="#E53935").pack(pady=(40, 10))
        ctk.CTkLabel(self, text=f"OTP sent to {self.user_email}", text_color="gray").pack(pady=(0, 20))

        self.entry_otp = ctk.CTkEntry(self, placeholder_text="Enter 6-digit Code", width=300)
        self.entry_otp.pack(pady=10)

        ctk.CTkButton(self, text="VERIFY", command=self.verify_otp, fg_color="#E53935", hover_color="#B71C1C", width=300).pack(pady=20)
        
        self.lbl_otp_status = ctk.CTkLabel(self, text="", text_color="red")
        self.lbl_otp_status.pack(pady=5)

    def verify_otp(self):
        entered_otp = self.entry_otp.get()
        if entered_otp == self.generated_otp:
            self.on_login_success(self.current_user_role)
        else:
            self.lbl_otp_status.configure(text="Invalid OTP", text_color="red")
