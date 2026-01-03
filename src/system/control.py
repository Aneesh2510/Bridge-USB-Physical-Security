import winreg
from src.utils.logger import logger

class USBController:
    USB_REG_PATH = r"SYSTEM\CurrentControlSet\Services\USBSTOR"
    
    @staticmethod
    def set_usb_status(enable: bool):
        """
        Enable (True) or Disable (False) USB Storage drivers.
        Requires Admin Privileges.
        """
        value = 3 if enable else 4
        try:
            # Open Registry Key
            key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, USBController.USB_REG_PATH, 0, winreg.KEY_WRITE)
            winreg.SetValueEx(key, "Start", 0, winreg.REG_DWORD, value)
            winreg.CloseKey(key)
            
            status = "ENABLED" if enable else "DISABLED"
            logger.info(f"USB Ports {status} successfully.")
            return True, f"USB {status}"
        except PermissionError:
            logger.error("Failed to change USB status: Access Denied. Run as Admin.")
            return False, "Access Denied (Admin Required)"
        except Exception as e:
            logger.error(f"Failed to change USB status: {e}")
            return False, str(e)

    @staticmethod
    def get_usb_status():
        try:
            key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, USBController.USB_REG_PATH, 0, winreg.KEY_READ)
            value, _ = winreg.QueryValueEx(key, "Start")
            winreg.CloseKey(key)
            return "Enabled" if value == 3 else "Disabled"
        except Exception as e:
            logger.error(f"Failed to read USB status: {e}")
            return "Unknown"
