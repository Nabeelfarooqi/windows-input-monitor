# 🔐 Keylogger & Detector — Cybersecurity Project

An educational cybersecurity project demonstrating how keyloggers work and how to detect and neutralize them. Built in Python for Windows — offensive and defensive security in one repo.

⚠️ For educational purposes only. Run only on your own machine. Do not deploy on any device without explicit permission.

---

## 🧠 What This Project Does

Most people know keyloggers exist. Few know how they actually work — or how to stop them.

This project builds both sides from scratch:

- A keylogger that silently captures keystrokes, timestamps, and active window titles
- A detector that hunts it down, kills it, and wipes the evidence

---

## ✨ Features

### 🕵️ Keylogger

- Logs full words with timestamps and active window title
- Tracks which app you're typing in (Chrome, Notepad, Roblox, etc.)
- Voice command control:
  - `"delete log"` — wipes the log file
  - `"show log"` — opens it in Notepad
  - `"stop keylogger"` — kills the program

### 🛡️ Detector

- Scans all running processes every 10 seconds
- Checks Windows startup registry for persistence
- Automatically kills detected keyloggers
- Deletes the keylog file on detection
- Saves findings to `detections.txt`

---

## 📁 Project Structure

```text
windows-input-monitor/
├── keylogger.py
├── detector.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## ⚙️ Requirements

- Windows 10/11
- Python 3.11+

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

Run the keylogger:

```bash
python keylogger.py
```

Run the detector:

```bash
python detector.py
```

---

## 🔨 Building Executables

Build standalone Windows executables with PyInstaller:

```bash
pyinstaller --onefile --noconsole keylogger.py
pyinstaller --onefile detector.py
```

---

## 🧪 What I Learned

- Capturing OS-level keyboard input using `pynput`
- Detecting suspicious processes with `psutil`
- Windows registry persistence detection
- Multithreading for background voice command listening
- Packaging Python applications with PyInstaller
- Dependency management and troubleshooting in real-world environments