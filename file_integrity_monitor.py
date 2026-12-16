import hashlib
import os
import time

def calculate_sha256(filepath):
    sha256_hash = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except FileNotFoundError:
        return None

def monitor_directory(target_folder, check_interval=5):
    print(f"[*] Building initial SHA-256 baseline for: {target_folder}")
    baseline = {}
    for filename in os.listdir(target_folder):
        filepath = os.path.join(target_folder, filename)
        if os.path.isfile(filepath):
            baseline[filepath] = calculate_sha256(filepath)
    print(f"[+] Baseline established for {len(baseline)} file(s). Monitoring started...\n")

    try:
        while True:
            time.sleep(check_interval)
            current_files = set()
            for filename in os.listdir(target_folder):
                filepath = os.path.join(target_folder, filename)
                if os.path.isfile(filepath):
                    current_files.add(filepath)
                    current_hash = calculate_sha256(filepath)
                    if filepath not in baseline:
                        print(f"[ALERT - NEW FILE] Unauthorized file created: {filepath}")
                        baseline[filepath] = current_hash
                    elif baseline[filepath] != current_hash:
                        print(f"[ALERT - MODIFIED] File tampering detected: {filepath}")
                        baseline[filepath] = current_hash
            for filepath in list(baseline.keys()):
                if filepath not in current_files:
                    print(f"[ALERT - DELETED] Critical file removed: {filepath}")
                    del baseline[filepath]
    except KeyboardInterrupt:
        print("\n[*] Monitoring stopped by user.")

if __name__ == "__main__":
    test_dir = "./secure_vault"
    os.makedirs(test_dir, exist_ok=True)
    sample_file = os.path.join(test_dir, "system_config.txt")
    if not os.path.exists(sample_file):
        with open(sample_file, "w") as f:
            f.write("FIREWALL=ENABLED\nADMIN_ACCESS=RESTRICTED\n")
    monitor_directory(test_dir)
