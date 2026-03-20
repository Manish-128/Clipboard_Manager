 Clipboard Manager (Wayland/Linux)

A lightweight clipboard manager built with Tkinter and evdev, designed specifically for Wayland-based Linux systems.

It listens to low-level input events, captures clipboard history, and provides a minimal UI to quickly access and reuse previously copied items.

✨ Features

📋 Automatic clipboard history tracking (Ctrl + C)

⚡ Quick paste shortcuts (Ctrl + Alt + 1–9)

🪟 Popup clipboard viewer (Ctrl + Alt + F)

🖱 Click-to-copy from UI

🧵 Background input listener using evdev

🎯 Optimized for Wayland (no X11 dependency hacks)

🖥️ Demo Behavior
Action	Result
Ctrl + C	Captures copied text
Ctrl + Alt + 1-9	Paste from history (indexed)
Ctrl + Alt + F	Opens clipboard history window
Click item	Copies it back to clipboard
📦 Requirements

Linux (Wayland session)

Python 3.8+

Root/sudo access (required for input device access)

Python Dependencies
pip install evdev pyperclip
⚙️ Installation

Clone the repository:

git clone https://github.com/your-username/clipboard-manager.git
cd clipboard-manager

Install dependencies:

pip install -r requirements.txt

or manually:

pip install evdev pyperclip
🔍 Finding Your Input Device

This app listens directly to a keyboard event device like:

/dev/input/eventX
Step 1: List all input devices
ls /dev/input/

You’ll see entries like:

event0  event1  event2  event3 ...
Step 2: Identify your keyboard

Run:

sudo evtest

Select devices one by one and press keys. When you see key events, you've found your keyboard.

Example output:

Input device name: "AT Translated Set 2 keyboard"
Step 3: Update the script

Replace:

device = InputDevice("/dev/input/event3")

with your correct device:

device = InputDevice("/dev/input/eventX")
🚀 Running the App

⚠️ Requires root permissions (for reading input events):

sudo python main.py
🧠 How It Works

Uses evdev to capture low-level keyboard events

Detects key combinations like Ctrl, Alt, and numbers

Stores clipboard entries in a queue structure

Displays them in a scrollable Tkinter UI

Uses pyperclip for clipboard interaction

⚠️ Notes

Works best on Wayland (not designed for X11 tools like xclip)

Requires access to /dev/input/event* (root or proper udev rules)

Currently supports text-only clipboard data

🔒 Optional: Run Without sudo

You can allow your user to access input devices:

sudo usermod -aG input $USER

Then log out and back in.

📁 Project Structure
clipboard-manager/
│
├── main.py
├── README.md
└── requirements.txt
🛠 Future Improvements

Persistent clipboard history

Search/filter UI

Image clipboard support

Wayland-native clipboard APIs (wlroots integration)

📜 License

MIT License
