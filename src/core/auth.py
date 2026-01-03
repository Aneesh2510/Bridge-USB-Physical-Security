import bcrypt
from src.core.database import db

class AuthManager:
    @staticmethod
    def login(username, password):
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT password_hash, role, email FROM users WHERE username = ?', (username,))
        result = cursor.fetchone()
        conn.close()

        if result:
            stored_hash = result[0]
            role = result[1]
            email = result[2]
            
            if isinstance(stored_hash, str):
                stored_hash = stored_hash.encode('utf-8')
            
            if bcrypt.checkpw(password.encode('utf-8'), stored_hash):
                return {"status": "success", "role": role, "email": email}
        
        return {"status": "failed", "message": "Invalid credentials"}

    @staticmethod
    def verify_otp(input_otp, valid_otp):
        # In a real scenario, this would check against a stored OTP with expiry
        return input_otp == valid_otp
