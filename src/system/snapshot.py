import os
import subprocess
import datetime
from src.utils.config import Config
from src.utils.logger import logger

class SnapshotManager:
    SNAPSHOT_DIR = os.path.join(Config.DATA_DIR, 'snapshots')

    @staticmethod
    def create_snapshot(name_suffix="manual"):
        if not os.path.exists(SnapshotManager.SNAPSHOT_DIR):
            os.makedirs(SnapshotManager.SNAPSHOT_DIR)
            
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"usb_reg_backup_{timestamp}_{name_suffix}.reg"
        filepath = os.path.join(SnapshotManager.SNAPSHOT_DIR, filename)

        # Export USBSTOR key
        cmd = f'reg export "HKLM\\SYSTEM\\CurrentControlSet\\Services\\USBSTOR" "{filepath}" /y'
        
        try:
            subprocess.run(cmd, shell=True, check=True)
            logger.info(f"Snapshot created: {filepath}")
            return True, filepath
        except subprocess.CalledProcessError as e:
            logger.error(f"Snapshot failed: {e}")
            return False, str(e)

    @staticmethod
    def list_snapshots():
        if not os.path.exists(SnapshotManager.SNAPSHOT_DIR):
            return []
        return sorted(os.listdir(SnapshotManager.SNAPSHOT_DIR), reverse=True)

    @staticmethod
    def restore_snapshot(filename):
        filepath = os.path.join(SnapshotManager.SNAPSHOT_DIR, filename)
        if not os.path.exists(filepath):
            return False, "File not found"

        # Import reg file
        cmd = f'reg import "{filepath}"'
        try:
            subprocess.run(cmd, shell=True, check=True)
            logger.info(f"Snapshot restored: {filepath}")
            return True, "Restored Successfully"
        except subprocess.CalledProcessError as e:
            logger.error(f"Restore failed: {e}")
            return False, str(e)
