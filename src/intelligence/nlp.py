from collections import Counter
from src.core.database import db

class NLPAnalyzer:
    @staticmethod
    def generate_insight():
        """
        Analyzes recent logs and generates a natural language summary.
        """
        conn = db.get_connection()
        cursor = conn.cursor()
        # Get last 50 logs
        cursor.execute("SELECT level, category, message FROM logs ORDER BY id DESC LIMIT 50")
        logs = cursor.fetchall()
        conn.close()

        if not logs:
            return "No recent activity to analyze. System is quiet."

        # Analysis
        levels = [l[0] for l in logs]
        categories = [l[1] for l in logs]
        
        crit_count = levels.count("CRITICAL")
        warn_count = levels.count("WARNING")
        usb_count = categories.count("USB")
        
        # Generation
        summary = []
        if crit_count > 0:
            summary.append(f"ALERT: {crit_count} critical security events detected recently.")
        else:
            summary.append("System is stable with no critical threats.")

        if usb_count > 0:
            summary.append(f"High volume of USB activity ({usb_count} events) observed.")
            
        if "malware" in str(logs).lower():
            summary.append("Potential malware signatures were identified and should be reviewed immediately.")

        return " ".join(summary)
