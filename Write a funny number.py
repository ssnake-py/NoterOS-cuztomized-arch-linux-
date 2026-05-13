import tkinter as tk
from tkinter import simpledialog
import sys
import os

root = tk.Tk()
root.withdraw()

user_input = simpledialog.askstring("Input", "Write a funny number: ")

if user_input == "67":
    os.system("shutdown /s /t 0")
else:
    root.destroy()