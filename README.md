# file-integrity-monitor
Python File Integrity Monitor (FIM) that watches a folder and triggers an alert if any file is edited, added, or deleted.
# File Tampering Alarm (File Integrity Monitor)

## What This Does
In physical security, you put tamper-evident tape across a locked door—if the tape is broken later, you know someone messed with it. This Python script does the exact same thing for computer files. It creates a unique digital fingerprint for every file in a folder and watches it every 5 seconds. If anyone edits, adds, or deletes a file, an alarm pops up on the screen immediately.

## How It Works
- **Creates a Digital Fingerprint:** Uses SHA-256 to give each file a unique code. If someone changes even one single letter inside a file, that code changes completely.
- **Watches 24/7:** Checks the folder every 5 seconds and compares the current files to the original safe list.
- **Instant Alerts:** Prints a warning on your screen the second a file is changed, deleted, or added.

## How to Run It
1. Download `file_integrity_monitor.py`.
2. Open Terminal on your Mac and run:
   ```bash
   python3 file_integrity_monitor.py
   ```
3. While it is running, try editing or deleting `system_config.txt` inside the `secure_vault` folder to see the live alert pop up. Press `Ctrl + C` to stop it.

## Built By
**Tyler Jamar Sullivan** — Computer Science Student @ Santa Monica College | Security Operations & IT Support Background
