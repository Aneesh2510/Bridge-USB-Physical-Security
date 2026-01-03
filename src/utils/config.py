import os
import json

import sys

class Config:
    if getattr(sys, 'frozen', False):
        # If the application is run as a bundle, the PyInstaller bootloader
        # extends the sys module by a flag frozen=True and sets the app 
        # path into variable _MEIPASS'.
        # However, for persistent data (config, db, logs), we want the folder containing the exe.
        BASE_DIR = os.path.dirname(sys.executable)
    else:
        BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    DATA_DIR = os.path.join(BASE_DIR, 'data')
    LOG_DIR = os.path.join(BASE_DIR, 'logs')
    QUARANTINE_DIR = os.path.join(BASE_DIR, 'quarantine')
    
    DB_PATH = os.path.join(DATA_DIR, 'bridge_security.db')
    CONFIG_FILE = os.path.join(BASE_DIR, 'config.json')

    # Default Config Structure
    DEFAULT_CONFIG = {
        "smtp_email": "your_email@gmail.com",
        "smtp_password": "your_app_password",
        "admin_email": "aneeshprabu2510@gmail.com",
        "risk_threshold": 75,
        "auto_quarantine": True
    }

    @staticmethod
    def ensure_directories():
        dirs = [Config.DATA_DIR, Config.LOG_DIR, Config.QUARANTINE_DIR]
        for d in dirs:
            os.makedirs(d, exist_ok=True)

    @staticmethod
    def load_config():
        if not os.path.exists(Config.CONFIG_FILE):
             with open(Config.CONFIG_FILE, 'w') as f:
                json.dump(Config.DEFAULT_CONFIG, f, indent=4)
        
        with open(Config.CONFIG_FILE, 'r') as f:
            return json.load(f)

Config.ensure_directories()
