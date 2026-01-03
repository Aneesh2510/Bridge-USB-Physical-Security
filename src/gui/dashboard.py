import customtkinter as ctk
import threading
from tkinter import messagebox
from src.system.control import USBController
from src.core.database import db
from src.system.monitor import RobustUSBMonitor
from src.intelligence.risk_engine import RiskEngine
from src.intelligence.nlp import NLPAnalyzer

class Dashboard(ctk.CTkFrame):
    def __init__(self, master, role, user_email):
        super().__init__(master)
        self.master = master
        self.role = role
        self.user_email = user_email
        self.pack(fill="both", expand=True)
        
        # Start Monitor
        self.monitor = RobustUSBMonitor(
            callback_insert=self.on_usb_insert,
            callback_remove=self.on_usb_remove
        )
        self.monitor.start()

        self.setup_ui()
        self.refresh_logs()

    def setup_ui(self):
        # Grid Layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # 1. Sidebar
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0, fg_color="#1a1a1a")
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        
        ctk.CTkLabel(self.sidebar, text="BRIDGE\nSECURITY", font=("Roboto Medium", 20), text_color="#E53935").pack(pady=30)
        
        ctk.CTkButton(self.sidebar, text="OVERVIEW", fg_color="transparent", border_width=1, text_color="white").pack(pady=10, padx=20, fill="x")
        ctk.CTkButton(self.sidebar, text="LOGS", fg_color="transparent", border_width=1, text_color="gray").pack(pady=10, padx=20, fill="x")
        ctk.CTkButton(self.sidebar, text="AI REPORT", fg_color="#E53935", hover_color="#B71C1C", text_color="white", command=self.show_ai_report).pack(pady=10, padx=20, fill="x")
        
        ctk.CTkLabel(self.sidebar, text=f"Role: {self.role}", text_color="gray", font=("Roboto", 12)).pack(side="bottom", pady=20)

        # 2. Main Content
        self.main_area = ctk.CTkFrame(self, fg_color="#101010")
        self.main_area.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        # Top Bar
        self.top_bar = ctk.CTkFrame(self.main_area, height=100, fg_color="#202020")
        self.top_bar.pack(fill="x", padx=10, pady=10)
        
        self.lbl_status = ctk.CTkLabel(self.top_bar, text="SYSTEM SECURE", font=("Roboto Medium", 24), text_color="#00C853")
        self.lbl_status.pack(side="left", padx=20, pady=20)

        # Controls (Admin Only)
        if self.role == "Admin":
            self.usb_switch = ctk.CTkSwitch(self.top_bar, text="USB PORTS", command=self.toggle_usb, progress_color="#E53935")
            self.usb_switch.pack(side="right", padx=20)
            
            # Init Switch State
            current = USBController.get_usb_status()
            if current == "Enabled":
                self.usb_switch.select()
            else:
                self.usb_switch.deselect()

        # Dashboard Grid
        self.dash_grid = ctk.CTkFrame(self.main_area, fg_color="transparent")
        self.dash_grid.pack(fill="both", expand=True, padx=10)
        
        # Recent Logs / Alerts
        ctk.CTkLabel(self.dash_grid, text="RECENT ACTIVITY", font=("Roboto", 16), text_color="gray").pack(anchor="w", pady=(20, 10))
        self.log_box = ctk.CTkTextbox(self.dash_grid, height=300, fg_color="#1a1a1a", text_color="white")
        self.log_box.pack(fill="x")
        self.log_box.configure(state="disabled")

    def toggle_usb(self):
        new_state = bool(self.usb_switch.get())
        success, msg = USBController.set_usb_status(new_state)
        if not success:
            # Revert UI if failed
            if new_state: self.usb_switch.deselect()
            else: self.usb_switch.select()
            messagebox.showerror("Error", msg)
        else:
            self.log_event("SYSTEM", f"USB Ports set to {new_state}")

    def log_event(self, category, msg):
        # Insert to DB
        db.log_event("INFO", category, msg)
        # Update UI
        self.master.after(0, self.refresh_logs)

    def refresh_logs(self):
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT timestamp, category, message FROM logs ORDER BY id DESC LIMIT 10")
        rows = cursor.fetchall()
        conn.close()

        self.log_box.configure(state="normal")
        self.log_box.delete("1.0", "end")
        for row in rows:
            self.log_box.insert("end", f"[{row[0]}] [{row[1]}] {row[2]}\n")
        self.log_box.configure(state="disabled")

    def on_usb_insert(self, drive_letter, device_obj):
        self.log_event("USB", f"Device Inserted: {drive_letter}")
        
        # Run Assessment in background to not freeze UI
        threading.Thread(target=self._assess_device, args=(drive_letter,)).start()

    def _assess_device(self, drive_letter):
        result = RiskEngine.assess_device(drive_letter)
        
        msg = f"Scan Result: {drive_letter} | Score: {result['score']} | Status: {result['status']}"
        self.log_event("SECURITY", msg)
        
        if result['status'] == "CRITICAL" and self.role == "Admin":
             # Auto-Disable if configured? Or just alert.
             # For now, just alert on UI
             self.master.after(0, lambda: messagebox.showwarning("THREAT DETECTED", f"High Risk Device detected on {drive_letter}!\nSuspicious Files found."))

    def on_usb_remove(self, drive_letter):
        self.log_event("USB", f"Device Removed: {drive_letter}")

    def show_ai_report(self):
        insight = NLPAnalyzer.generate_insight()
        messagebox.showinfo("AI Security Report", insight)

    def cleanup(self):
        if self.monitor:
            self.monitor.stop()
