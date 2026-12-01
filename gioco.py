import tkinter as tk
import random
import ctypes
from pathlib import Path
from PIL import Image, ImageOps, ImageTk

# -------------------- CONFIGURAZIONE --------------------
LARGHEZZA, ALTEZZA = 800, 600
TURNI = 5
CARTELLA = Path(__file__).parent

finestra = tk.Tk()
finestra.title("Soccer Penalty 6.7")
finestra.geometry(f"800x600")
finestra.minsize(600, 450)
finestra.configure(bg="#071916")
finestra.bind("<F11>", lambda e: finestra.attributes("-fullscreen", not finestra.attributes("-fullscreen")))
finestra.bind("<Escape>", lambda e: finestra.attributes("-fullscreen", False))
