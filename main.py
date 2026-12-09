import tkinter as tk
import ctypes
from ctypes import wintypes


user32 = ctypes.WinDLL('user32', use_last_error=True)

root = tk.Tk()
root.title("WRAITH")
root.configure(bg="black")
root.attributes("-fullscreen", True)
root.attributes("-topmost", True)

# Prevent normal close
root.protocol("WM_DELETE_WINDOW", lambda: None)

terminal = tk.Text(
    root,
    bg="#050505",
    fg="#00ff41",
    insertbackground="#00ff41",
    font=("Courier New", 15),
    relief="flat",
    borderwidth=0,
    wrap="word",
)
terminal.pack(fill="both", expand=True, padx=35, pady=35)
terminal.config(state="disabled")

message = r"""
 __        ___    ____  _____ _   _
 \ \      / / \  |  _ \|_   _| | | |
  \ \ /\ / / _ \ | |_) | | | | |_| |
   \ V  V / ___ \|  _ <  | | |  _  |
    \_/\_/_/   \_\_| \_\ |_| |_| |_|

          Hack Baby
================================================



================================================
                    Crying......
================================================
"""

def display():
    terminal.config(state="normal")
    terminal.insert("end", message)
    terminal.config(state="disabled")


display()

# ---- INPUT CAPTURE STATE ----
typed_buffer = ""
EXIT_WORD = "hello"


def on_key(event):
    global typed_buffer
    char = event.char

    if char and char.isprintable():
        typed_buffer += char.lower()

        terminal.config(state="normal")
        terminal.insert("end", "")  
        terminal.see("end")
        terminal.config(state="disabled")

        if len(typed_buffer) > len(EXIT_WORD):
            typed_buffer = typed_buffer[-len(EXIT_WORD):]

        if typed_buffer == EXIT_WORD:
            unlock_and_exit()

    return "break"


def unlock_and_exit():
    terminal.config(state="normal")
    terminal.insert("end", "\n\n[+] Exit phrase detected. Unlocking...\n")
    terminal.see("end")
    terminal.config(state="disabled")
    root.after(400, root.destroy)


root.bind("<Key>", on_key)
root.bind("<Alt-F4>", lambda e: "break")
root.bind("<Escape>", lambda e: "break")

# ---- LOCK: grab all input to this window ----
def activate_lock():
    try:
        root.grab_set_global()
    except Exception:
        try:
            root.grab_set()
        except Exception:
            pass
    root.focus_force()


root.after(800, activate_lock)

# Keep window focused & on top
def keep_focus():
    try:
        root.focus_force()
        root.lift()
        root.attributes("-topmost", True)
    except Exception:
        pass
    root.after(500, keep_focus)


keep_focus()

root.mainloop()