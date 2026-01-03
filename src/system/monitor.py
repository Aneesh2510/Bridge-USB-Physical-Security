import wmi
import pythoncom
import threading
import time
from src.utils.logger import logger

class USBMonitor:
    def __init__(self, callback_insert=None, callback_remove=None):
        self.callback_insert = callback_insert
        self.callback_remove = callback_remove
        self.running = False
        self.thread = None

    def start(self):
        if self.running:
            return
        self.running = True
        self.thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.thread.start()
        logger.info("USB Monitor started.")

    def stop(self):
        self.running = False
        logger.info("USB Monitor stopped.")

    def _monitor_loop(self):
        pythoncom.CoInitialize() # Required for WMI in thread
        c = wmi.WMI()
        watcher = c.Win32_Volume.watch_for("operation")
        
        while self.running:
            try:
                # Timed wait to allow checking self.running
                event = watcher(timeout_ms=500)
                
                if event.DriveType == 2: # Removable
                    # operation: 2 = Insert (Creation of instance), 3 = Remove (Deletion)
                    # Note: wmi watcher returns specific event types.
                    # We might need to refine the event class.
                    # Let's use a polling fallback or simpler event check if this is flaky.
                    
                    # For stability, let's use the watcher's property
                    pass

            except wmi.x_wmi_timed_out:
                continue
            except Exception as e:
                logger.error(f"USB Monitor Error: {e}")
                time.sleep(1)

        # Better approach for Robustness: __InstanceCreationEvent
        # Re-implementing with robust query loop below
        pass

class RobustUSBMonitor(USBMonitor):
    def _monitor_loop(self):
        pythoncom.CoInitialize()
        c = wmi.WMI()
        
        # Subscribe to creation events
        creation_watcher = c.Win32_LogicalDisk.watch_for(
            notification_type="Creation",
            DriveType=2
        )
        
        # Subscribe to deletion events
        deletion_watcher = c.Win32_LogicalDisk.watch_for(
            notification_type="Deletion",
            DriveType=2
        )

        logger.info("Listening for USB events...")
        
        while self.running:
            try:
                # Check Insertion
                try:
                    new_disk = creation_watcher(timeout_ms=500)
                    drive_letter = new_disk.DeviceID
                    logger.info(f"USB Inserted: {drive_letter}")
                    if self.callback_insert:
                        self.callback_insert(drive_letter, new_disk)
                except wmi.x_wmi_timed_out:
                    pass

                # Check Removal
                try:
                    removed_disk = deletion_watcher(timeout_ms=500)
                    drive_letter = removed_disk.DeviceID
                    logger.info(f"USB Removed: {drive_letter}")
                    if self.callback_remove:
                        self.callback_remove(drive_letter)
                except wmi.x_wmi_timed_out:
                    pass
                    
            except Exception as e:
                logger.error(f"Error in monitor loop: {e}")
                time.sleep(1)
