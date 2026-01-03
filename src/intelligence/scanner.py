import os
import hashlib
from src.utils.logger import logger

class MalwareScanner:
    SUSPICIOUS_EXTENSIONS = ['.exe', '.bat', '.ps1', '.vbs', '.scr', '.dll', '.cmd']
    
    @staticmethod
    def calculate_hash(filepath, algorithm='sha256'):
        try:
            hash_func = hashlib.new(algorithm)
            with open(filepath, 'rb') as f:
                while chunk := f.read(8192):
                    hash_func.update(chunk)
            return hash_func.hexdigest()
        except Exception as e:
            logger.error(f"Hash error for {filepath}: {e}")
            return None

    @staticmethod
    def scan_drive(drive_letter):
        suspicious_files = []
        try:
            path = f"{drive_letter}\\"
            for root, _, files in os.walk(path):
                for file in files:
                    ext = os.path.splitext(file)[1].lower()
                    if ext in MalwareScanner.SUSPICIOUS_EXTENSIONS:
                        full_path = os.path.join(root, file)
                        suspicious_files.append({
                            "path": full_path,
                            "reason": f"Suspicious Extension ({ext})"
                        })
        except Exception as e:
            logger.error(f"Scan failed for {drive_letter}: {e}")
        
        return suspicious_files
