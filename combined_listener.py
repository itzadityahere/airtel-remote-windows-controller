import hid
import keyboard
import threading
import time

VID = 0x06E7
PID = 0x8126

BUTTONS = {
    0x21: "GOOGLE ASSISTANT",
    0x23: "HOME",
    0x24: "BACK",
    0x30: "POWER",
    0x40: "MENU",
    0x41: "OK",
    0x42: "UP",
    0x43: "DOWN",
    0x44: "LEFT",
    0x45: "RIGHT",
    0x6C: "NETFLIX",
    0x6D: "YOUTUBE",
    0x72: "PRIME VIDEO",
    0x73: "MICROPHONE",
    0x89: "LIVE TV",
    0x8D: "GUIDE",
    0x9C: "CHANNEL UP",
    0x9D: "CHANNEL DOWN",
    0xB2: "RECORD",
    0xE2: "MUTE",
    0xE9: "VOLUME UP",
    0xEA: "VOLUME DOWN"
}

def hid_listener():
    info = next(
        (d for d in hid.enumerate(VID, PID)
         if d.get("usage_page") == 0x0C),
        None
    )

    if not info:
        print("[ERROR] Consumer interface not found.")
        return

    dev = hid.device()

    try:
        dev.open_path(info["path"])
        dev.set_nonblocking(True)

        previous = 0

        while True:
            report = dev.read(64)

            if report and len(report) > 1:
                code = report[1]

                if code and code != previous:
                    name = BUTTONS.get(code, "UNKNOWN")
                    print(f"[HID]      {name:<20} 0x{code:02X}")

                previous = code

            time.sleep(0.005)

    except Exception as e:
        print(f"[HID ERROR] {e}")

    finally:
        dev.close()


def keyboard_listener(event):
    if event.event_type != "down":
        return

    if event.name == "esc":
        return

    if event.name.isdigit():
        print(f"[KEYBOARD] NUMBER {event.name}")


print("\n================================")
print("       AIRTEL REMOTE ENGINE")
print("================================")
print("Remote connected.")
print("Press buttons to see their events.")
print("Press ESC on your laptop to exit.\n")

threading.Thread(
    target=hid_listener,
    daemon=True
).start()

keyboard.hook(keyboard_listener)
keyboard.wait("esc")

print("\nRemote listener stopped.")
