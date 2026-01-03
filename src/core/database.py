import sqlite3
import bcrypt
import datetime
from src.utils.config import Config
from src.utils.logger import logger

class DatabaseManager:
    def __init__(self):
        self.db_path = Config.DB_PATH
        self.init_db()

    def get_connection(self):
        return sqlite3.connect(self.db_path)

    def init_db(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Users Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL,
                email TEXT
            )
        ''')

        # Logs Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                level TEXT,
                category TEXT,
                message TEXT,
                details TEXT
            )
        ''')

        # Whitelist Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS whitelist (
                device_id TEXT PRIMARY KEY,
                description TEXT,
                trust_score INTEGER DEFAULT 100,
                added_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Seed Default Admin if not exists
        cursor.execute('SELECT * FROM users WHERE username = ?', ('admin',))
        if not cursor.fetchone():
            # Default password: admin123
            # In production, force change on first login
            hashed = bcrypt.hashpw('admin123'.encode('utf-8'), bcrypt.gensalt())
            cursor.execute('INSERT INTO users (username, password_hash, role, email) VALUES (?, ?, ?, ?)',
                           ('admin', hashed, 'Admin', 'aneeshprabu2510@gmail.com'))
            logger.info("Seeded default admin user.")
            
            # Seed Default User
            hashed_user = bcrypt.hashpw('user123'.encode('utf-8'), bcrypt.gensalt())
            cursor.execute('INSERT INTO users (username, password_hash, role, email) VALUES (?, ?, ?, ?)',
                           ('user', hashed_user, 'User', 'aneeshprabu2510@gmail.com'))
            logger.info("Seeded default standard user.")

        conn.commit()
        conn.close()

    def log_event(self, level, category, message, details=""):
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('INSERT INTO logs (level, category, message, details) VALUES (?, ?, ?, ?)',
                           (level, category, message, str(details)))
            conn.commit()
            conn.close()
        except Exception as e:
            logger.error(f"Failed to log event to DB: {e}")

db = DatabaseManager()
