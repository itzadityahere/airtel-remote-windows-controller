# Airtel Remote Windows Controller

Turn an Airtel Xstream Bluetooth remote into a custom Windows controller using Python.

## Features
- Bluetooth HID button detection
- Customizable button mappings
- Windows keyboard and media controls
- Volume and mute controls
- Launch YouTube, Crunchyroll and Prime Video
- Automatic Bluetooth reconnection
- Windows startup support
- AutoHotkey integration
- Experimental Chrome extension

## Requirements
- Windows 10/11
- Python 3
- Airtel Xstream Bluetooth remote
- Bluetooth
- AutoHotkey v2

## Installation

Clone the repository:

    git clone https://github.com/YOUR-USERNAME/airtel-remote-windows-controller.git

Install dependencies:

    pip install -r requirements.txt

## Run

    py remote_mapper.py

## Default Button Mappings

| Button | Action |
|---|---|
| Navigation | Arrow keys |
| OK | Enter |
| Back | Escape |
| Menu | Space |
| Netflix | Crunchyroll |
| YouTube | YouTube |
| Prime Video | Prime Video |
| Volume | System volume |
| Mute | System mute |
| Channel | Page Up / Page Down |
| Power double-click | Windows power menu |

Edit config.json to customize mappings.

## Chrome Extension

Load the TV-Navigation folder through chrome://extensions using Developer mode.

## Disclaimer

Independent hobby project. Not affiliated with or endorsed by Airtel.

## License

MIT License
