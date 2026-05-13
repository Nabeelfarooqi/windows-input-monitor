# ============================================================
# Keylogger Detector - Educational Cybersecurity Project
# Scans running processes and startup registry for suspicious
# keylogging activity. Auto-kills detected processes and
# deletes the keylog file.
# For educational purposes only. Run only on your own machine.
# ============================================================

import psutil        # Process inspection
import os            # File operations
import time          # Scan interval delay
import winreg        # Windows registry access
from datetime import datetime  # For timestamps

# --- Config ---
SUSPICIOUS_SCRIPTS = ["keylogger.py", "keylogger.exe"]         # Known malicious script/exe names
SUSPICIOUS_KEYWORDS = ["pynput", "keylog", "keyboard listener"] # Keywords found in keylogger commands
DETECTION_LOG = "detections.txt"                               # File to save detections
LOG_TO_DELETE = r"C:\Users\nabee\keylogger-project\keylog.txt" # Keylog file to delete on detection
SCAN_INTERVAL = 10                                             # Seconds between scans

def write_detection(message):
    """Logs a detection event to the detections file with a timestamp."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(DETECTION_LOG, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")

def kill_process(pid, name):
    """Forcefully kills a process by PID, then deletes the keylog file."""
    try:
        proc = psutil.Process(pid)
        proc.kill()
        msg = f"[✓] Killed process: {name} (PID {pid})"
        print(msg)
        write_detection(msg)

        # Delete the keylog file if it exists
        if os.path.exists(LOG_TO_DELETE):
            os.remove(LOG_TO_DELETE)
            print(f"[✓] Deleted {LOG_TO_DELETE}")
            write_detection(f"Deleted {LOG_TO_DELETE}")
        else:
            print(f"[i] No keylog file found to delete.")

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
            # Join command line args into a single searchable string
            cmdline = " ".join(proc.info['cmdline'] or []).lower()

            for keyword in SUSPICIOUS_SCRIPTS + SUSPICIOUS_KEYWORDS:
                if keyword.lower() in cmdline:
                    # Log and display the suspicious process
                    msg = f"SUSPICIOUS PROCESS DETECTED | PID: {proc.info['pid']} | Name: {proc.info['name']} | Command: {cmdline}"
                    print(f"[!] SUSPICIOUS PROCESS DETECTED")
                    print(f"    PID:     {proc.info['pid']}")
                    print(f"    Name:    {proc.info['name']}")
                    print(f"    Command: {cmdline}")
                    write_detection(msg)

                    # Auto-kill without prompting
                    kill_process(proc.info['pid'], proc.info['name'])

                    print()
                    found = True
                    break  # Move to next process after first keyword match

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass  # Process ended or access denied — skip it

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
                break  # No more registry entries to read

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