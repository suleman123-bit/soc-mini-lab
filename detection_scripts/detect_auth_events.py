from collections import Counter
from pathlib import Path

LOG_FILE = Path("log_samples/auth_sample.log")

failed_logins = []
sudo_events = []
user_events = []

with LOG_FILE.open() as f:
    for line in f:
        if "Failed password" in line:
            failed_logins.append(line.strip())
        if "sudo:" in line:
            sudo_events.append(line.strip())
        if "useradd" in line or "userdel" in line:
             user_events.append(line.strip())

print("\n=== Mini SOC Detection Report ===\n")

print(f"Failed login attempts: {len(failed_logins)}")
if failed_logins:
    print("Sample failed login:")
    print(failed_logins[0])

print(f"\nSudo events: {len(sudo_events)}")
print(f"User management events: {len(user_events)}")

if user_events:
    print("\nUser management details:")
    for event in user_events:
        print(event)
