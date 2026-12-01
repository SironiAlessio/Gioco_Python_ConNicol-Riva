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

# -------------------- Suono --------------------
ALIASES = ["audio_gol", "audio_parata", "audio_vittoria", "audio_sconfitta", "audio_gol_pc", "audio_parata_pc"]
FILES_AUDIO = [
    "Score a goal Sound effect  HD.mp3",
    "OOOHHH YESSS!! - Football Commentary Sound Effect.mp3",
    "Victory Sound Effect.mp3",
    "Sad Trombone - Sound Effect (HD).mp3",
    "Noooo! sound effect.mp3",
    "Boo - Sound Effects.mp3",
]
try:
    mci = ctypes.windll.winmm.mciSendStringW
    for alias, file in zip(ALIASES, FILES_AUDIO):
        percorso = CARTELLA / file
        mci(f'open "{percorso}" type mpegvideo alias {alias}', None, 0, None)
    audio_disponibile = True
except Exception as errore:
    audio_disponibile = False
    print("Audio non inizializzato:", errore)
 
def suono(alias):
    if audio_disponibile:
        mci(f"stop {alias}", None, 0, None)
        mci(f"play {alias} from 0", None, 0, None)

def stop_audio():
    if audio_disponibile:
        for alias in ALIASES:
            mci(f"stop {alias}", None, 0, None)