from src.intelligence.scanner import MalwareScanner
from src.utils.logger import logger
import shutil

class RiskEngine:
    @staticmethod
    def assess_device(drive_letter, whitelist=[]):
        risk_score = 0
        reasons = []

        # 1. Drive Analysis
        try:
            total, used, free = shutil.disk_usage(f"{drive_letter}\\")
            total_mb = total / (1024 * 1024)
            
            # Heuristic: Extremely small drives (often HID/Rubber Ducky masquerades)
            if total_mb < 50:
                risk_score += 30
                reasons.append("suspiciously_small_storage")
        except:
             pass

        # 2. Content Scan
        suspicious_list = MalwareScanner.scan_drive(drive_letter)
        if suspicious_list:
            count = len(suspicious_list)
            risk_score += (count * 20) # 20 points per suspicious file
            reasons.append(f"found_{count}_suspicious_files")

        # Cap score
        risk_score = min(risk_score, 100)

        # 3. Decision
        status = "SAFE"
        if risk_score > 75:
            status = "CRITICAL"
            # Auto Quarantine High Risk Files
            from src.utils.config import Config
            from src.system.quarantine import QuarantineManager
            
            if Config.load_config().get("auto_quarantine", True):
                for sus_file in suspicious_list:
                    success, path = QuarantineManager.quarantine_file(sus_file["path"])
                    if success:
                        reasons.append(f"quarantined_{os.path.basename(path)}")

        elif risk_score > 40:
            status = "WARNING"
        
        return {
            "score": risk_score,
            "status": status,
            "reasons": reasons,
            "suspicious_files": suspicious_list
        }
