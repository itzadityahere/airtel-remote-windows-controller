import hid
import time
import json
from pathlib import Path

VID = 0x06E7
PID = 0x8126

device_info = next(
    (d for d in hid.enumerate(VID, PID)
     if d.get("usage_page") == 0x0C),
    None
)

if not device_info:
    print("Remote not found.")
    raise SystemExit

remote = hid.device()
remote.open_path(device_info["path"])
remote.set_nonblocking(True)

mappings = {}

print("\nAIRTEL REMOTE CALIBRATION")
print("------------------------")
print("Enter a button name, then press that button.")
print("Type 'done' when finished.\n")

try:
    while True:
        name = input("Button name: ").strip()

        if name.lower() == "done":
            break

        if not name:
            continue

        print(f"Press {name}...")

        while True:
            report = remote.read(64)

            if report and len(report) > 1 and report[1] != 0:
                code = report[1]
                break

            time.sleep(0.01)

        mappings[name] = f"0x{code:02X}"
        print(f"Captured {name}: 0x{code:02X}")

        # Wait for button release
        while True:
            report = remote.read(64)
            if report and len(report) > 1 and report[1] == 0:
                break
            time.sleep(0.01)

        print()

finally:
    remote.close()

Path("button_mappings.json").write_text(
    json.dumps(mappings, indent=4),
    encoding="utf-8"
)

print("\nSaved mappings:")
print(json.dumps(mappings, indent=4))
