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