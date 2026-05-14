# ============================================================
# Keylogger Detector - Educational Cybersecurity Project
# Scans running processes and startup registry for suspicious
# keylogging activity. Auto-kills detected processes and
# deletes all keylog files.
# For educational purposes only. Run only on your own machine.
# ============================================================

import psutil        # Process inspection
import os            # File operations
import time          # Scan interval delay
import winreg        # Windows registry access
from datetime import datetime  # For timestamps

# --- Config ---
SUSPICIOUS_SCRIPTS = ["keylogger.py", "keylogger.exe"]
SUSPICIOUS_KEYWORDS = ["pynput", "keylog", "keyboard listener"]
DETECTION_LOG = "detections.txt"
SCAN_INTERVAL = 10

# All possible locations where keylog.txt could be saved
LOGS_TO_DELETE = [
    r"C:\Users\nabee\keylogger-project\keylog.txt",
    r"C:\Users\nabee\keylogger-project\dist\keylog.txt"
]

def write_detection(message):
    """Logs a detection event to the detections file with a timestamp."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(DETECTION_LOG, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")

def kill_process(pid, name):
    """Forcefully kills a process by PID, then deletes all keylog files."""
    try:
        proc = psutil.Process(pid)
        proc.kill()
        msg = f"[✓] Killed process: {name} (PID {pid})"
        print(msg)
        write_detection(msg)

        for log_path in LOGS_TO_DELETE:
            if os.path.exists(log_path):
                os.remove(log_path)
                print(f"[✓] Deleted {log_path}")
                write_detection(f"Deleted {log_path}")

    except Exception as e:
        print(f"[x] Could not kill {name}: {e}")

def scan_processes():
    """
    Iterates all running processes and checks their command lines
    for suspicious keywords. Auto-kills any matches found.
    """
    print("\n--- Scanning running processes ---\n")
    found = False

    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            cmdline = " ".join(proc.info['cmdline'] or []).lower()

            for keyword in SUSPICIOUS_SCRIPTS + SUSPICIOUS_KEYWORDS:
                if keyword.lower() in cmdline:
                    msg = f"SUSPICIOUS PROCESS DETECTED | PID: {proc.info['pid']} | Name: {proc.info['name']} | Command: {cmdline}"
                    print(f"[!] SUSPICIOUS PROCESS DETECTED")
                    print(f"    PID:     {proc.info['pid']}")
                    print(f"    Name:    {proc.info['name']}")
                    print(f"    Command: {cmdline}")
                    write_detection(msg)
                    kill_process(proc.info['pid'], proc.info['name'])
                    print()
                    found = True
                    break

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    if not found:
        print("[✓] No suspicious processes found.")

def scan_registry():
    """
    Checks the Windows startup registry key for suspicious entries.
    Anything set to run on boot is flagged if it matches known keywords.
    """
    print("\n--- Scanning startup registry ---\n")
    found = False
    reg_path = r"Software\Microsoft\Windows\CurrentVersion\Run"

    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, reg_path)
        i = 0
        while True:
            try:
                name, value, _ = winreg.EnumValue(key, i)
                value_lower = value.lower()

                for keyword in SUSPICIOUS_SCRIPTS + SUSPICIOUS_KEYWORDS:
                    if keyword.lower() in value_lower:
                        msg = f"SUSPICIOUS REGISTRY ENTRY | Name: {name} | Value: {value}"
                        print(f"[!] SUSPICIOUS REGISTRY ENTRY")
                        print(f"    Name:  {name}")
                        print(f"    Value: {value}")
                        write_detection(msg)
                        found = True
                i += 1
            except OSError:
                break

        winreg.CloseKey(key)

    except Exception as e:
        print(f"[x] Could not read registry: {e}")

    if not found:
        print("[✓] No suspicious registry entries found.")

def run_continuous():
    """
    Main loop. Runs process and registry scans every SCAN_INTERVAL seconds.
    Press Ctrl+C to stop.
    """
    print("Detector running — scanning every 10 seconds. Press Ctrl+C to stop.\n")
    try:
        while True:
            scan_processes()
            scan_registry()
            print(f"\n--- Next scan in {SCAN_INTERVAL} seconds ---\n")
            time.sleep(SCAN_INTERVAL)
    except KeyboardInterrupt:
        print("\nDetector stopped.")

# --- Entry Point ---
if __name__ == "__main__":
    run_continuous()