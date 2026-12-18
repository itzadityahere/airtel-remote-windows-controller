import hid
import keyboard
import json
import time
import ctypes
import webbrowser
from pathlib import Path

# Airtel remote Consumer Control HID codes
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

VK = {
    "VOLUME_UP": 0xAF,
    "VOLUME_DOWN": 0xAE,
    "VOLUME_MUTE": 0xAD,
    "APPS": 0x5D
}

user32 = ctypes.windll.user32
KEYEVENTF_KEYUP = 0x0002

CONFIG_FILE = Path(__file__).with_name("config.json")

with open(CONFIG_FILE, "r", encoding="utf-8-sig") as file:
    CONFIG = json.load(file)


def press_vk(code):
    user32.keybd_event(code, 0, 0, 0)
    user32.keybd_event(code, 0, KEYEVENTF_KEYUP, 0)


def execute_action(action):
    websites = {
        "OPEN_CRUNCHYROLL": "https://www.crunchyroll.com",
        "OPEN_YOUTUBE": "https://www.youtube.com",
        "OPEN_PRIME": "https://www.primevideo.com"
    }

    if action == "UNASSIGNED":
        return

    if action == "POWER_MENU":
        keyboard.send("windows+x")
        time.sleep(0.5)
        keyboard.send("u")

    elif action in websites:
        webbrowser.open(websites[action])

    elif action in VK:
        press_vk(VK[action])

    elif action == "WIN+D":
        keyboard.send("windows+d")

    else:
        keyboard.send(action.lower())


def find_remote():
    devices = hid.enumerate(0x06E7, 0x8126)

    for info in devices:
        if info.get("usage_page") == 0x0C and info.get("usage") == 0x01:
            return info

    return None


def remote_listener():
    while True:
        device = None

        try:
            print("[SEARCH] Looking for Airtel remote...")

            info = find_remote()

            if not info:
                time.sleep(2)
                continue

            device = hid.device()
            device.open_path(info["path"])
            device.set_nonblocking(False)

            print("[CONNECTED] Airtel remote is ready!")

            previous_code = 0
            last_power_press = 0

            while True:
                report = device.read(64, timeout_ms=500)

                if not report or len(report) < 2:
                    continue

                code = report[1]

                if code == 0:
                    previous_code = 0
                    continue

                if code == previous_code:
                    continue

                previous_code = code

                name = BUTTONS.get(code)

                if not name:
                    print(f"[UNKNOWN] 0x{code:02X}")
                    continue

                action = CONFIG.get(name, "UNASSIGNED")

                print(f"[REMOTE] {name} -> {action}")

                if action == "POWER_MENU":
                    now = time.monotonic()

                    if now - last_power_press <= 0.5:
                        last_power_press = 0
                        print("[POWER] Double-click detected!")
                        execute_action(action)
                    else:
                        last_power_press = now
                        print("[POWER] Press again quickly.")

                    continue

                try:
                    execute_action(action)
                except Exception as error:
                    print(f"[ACTION ERROR] {error}")

        except KeyboardInterrupt:
            raise

        except Exception as error:
            print(f"[DISCONNECTED] {error}")
            print("[RECONNECT] Retrying in 3 seconds...")

        finally:
            if device:
                try:
                    device.close()
                except Exception:
                    pass

        time.sleep(3)


def main():
    print("=" * 42)
    print("       AIRTEL WINDOWS CONTROLLER")
    print("=" * 42)
    print("Automatic Bluetooth reconnection enabled.")
    print("Press Ctrl+C to exit.\n")

    try:
        remote_listener()
    except KeyboardInterrupt:
        print("\n[EXIT] Controller stopped.")


if __name__ == "__main__":
    main()
