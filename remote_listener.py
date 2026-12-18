import hid
import time

VID = 0x06E7
PID = 0x8126

BUTTONS = {
    65: "OK",
    66: "UP",
    67: "DOWN",
    68: "LEFT",
    69: "RIGHT"
}

device_info = next(
    (d for d in hid.enumerate(VID, PID)
     if d.get("usage_page") == 0x0C),
    None
)

if not device_info:
    print("Remote not found!")
    raise SystemExit

remote = hid.device()
remote.open_path(device_info["path"])
remote.set_nonblocking(True)

print("AIRTEL REMOTE LISTENER")
print("Press buttons. CTRL+C to exit.\n")

try:
    while True:
        report = remote.read(64)

        if report and len(report) > 1 and report[1]:
            code = report[1]
            print(f"{BUTTONS.get(code, 'UNKNOWN')} | CODE: 0x{code:02X}")

        time.sleep(0.01)

except KeyboardInterrupt:
    print("\nStopped.")

finally:
    remote.close()
