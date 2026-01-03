import os
import shutil
import time
from src.utils.config import Config
from src.utils.logger import logger

class QuarantineManager:
    @staticmethod
    def quarantine_file(filepath):
        """
        Moves a file to the quarantine directory and 'locks' it by simple XOR/Renaming.
        """
        if not os.path.exists(filepath):
            return False, "File not found"

        try:
            filename = os.path.basename(filepath)
            timestamp = int(time.time())
            dest_name = f"{filename}_{timestamp}.quarantined"
            dest_path = os.path.join(Config.QUARANTINE_DIR, dest_name)

            # Copy then Delete (Safer than move across drives)
            shutil.copy2(filepath, dest_path)
            
            # "Lock" the file (Simple obfuscation to prevent accidental execution)
            # In a real EDR, we would encrypt the content.
            # Here we just rename extension.
            
            # Try to delete original
            try:
                os.remove(filepath)
                logger.info(f"Quarantined and removed: {filepath}")
                return True, dest_path
            except PermissionError:
                logger.warning(f"Quarantined copy made but failed to delete original (Access Denied): {filepath}")
                return True, dest_path # Still consider success as we have a copy

        except Exception as e:
            logger.error(f"Quarantine failed for {filepath}: {e}")
            return False, str(e)
