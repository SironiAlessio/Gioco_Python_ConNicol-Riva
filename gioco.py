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

# -------------------- IMMAGINI --------------------
def carica_immagine(nome, dimensione=None, ritaglia=False):
    with Image.open(CARTELLA / nome) as img:
        img = img.convert("RGBA")
        if dimensione:
            img = ImageOps.fit(img, dimensione) if ritaglia else ImageOps.contain(img, dimensione)
        return ImageTk.PhotoImage(img)
 
# -------------------- SCHERMATA INIZIALE --------------------
iniziale = tk.Canvas(finestra, width=800, height=600, highlightthickness=0)
iniziale.pack(fill="both", expand=True)
try:
    immagine_iniziale = carica_immagine("Immagine 2 generata.png", (800, 600), True)
    iniziale.create_image(0, 0, image=immagine_iniziale, anchor="nw")
except Exception as errore:
    iniziale.configure(bg="#071916")
    print("Immagine iniziale non caricata:", errore)
iniziale.create_text(390, 50, text="SOCCER PENALTY 6.7", fill="#D4AF37", font=("Ravie", 30))
iniziale.create_text(600, 500, text="GIOCA", fill="#D4AF37", font=("Ravie", 30, "bold"), tags="gioca")
 # -------------------- SQUADRE --------------------
squadre = [
    {"nome": "INTER", "logo": "images.png", "sfondo": "images (4).jpg"},
    {"nome": "JUVE", "logo": "images (5).jpg", "sfondo": "images (3).jpg"},
    {"nome": "GALGIANA NEXT GEN", "logo": "Emblema calcistico Galgiana Next Gen.png", "sfondo": "images (2).jpg"},
]
indice_squadra = 0
squadra_avversaria = ""


def schermata_squadra():
    global indice_squadra
    iniziale.destroy()
    canvas = tk.Canvas(finestra, width=800, height=600, highlightthickness=0)
    canvas.pack(fill="both", expand=True)
    sfondo_id = canvas.create_image(0, 0, anchor="nw")
    canvas.create_rectangle(0, 0, 800, 105, fill="#102c2a", outline="")
    canvas.create_text(400, 38, text="SCEGLI LA SQUADRA AVVERSARIA", fill="#D4AF37", font=("Arial", 23, "bold"))
    canvas.create_text(400, 75, text="Usa le frecce per sfogliare, poi conferma", fill="white", font=("Arial", 12))
    canvas.create_rectangle(198, 125, 602, 480, fill="#102c2a", outline="#D4AF37", width=2)
    logo_id = canvas.create_image(400, 278)
    nome_id = canvas.create_text(400, 423, text="", fill="#D4AF37", font=("Arial", 24, "bold"))
    canvas.create_text(145, 273, text="‹", fill="#D4AF37", font=("Arial", 38, "bold"), tags="indietro")
    canvas.create_text(655, 273, text="›", fill="#D4AF37", font=("Arial", 38, "bold"), tags="avanti")
    contatore = canvas.create_text(400, 493, text="", fill="white", font=("Arial", 11))
    canvas.create_rectangle(280, 520, 520, 570, fill="#075b3b", outline="#D4AF37", width=2, tags="conferma")
    canvas.create_text(400, 545, text="CONFERMA SQUADRA", fill="white", font=("Arial", 14, "bold"), tags="conferma")
    immagini_logo, immagini_sfondo = {}, {}

    def aggiorna():
        squadra = squadre[indice_squadra]
        try:
            if indice_squadra not in immagini_logo:
                immagini_logo[indice_squadra] = carica_immagine(squadra["logo"], (250, 250))
                immagini_sfondo[indice_squadra] = carica_immagine(squadra["sfondo"], (800, 600), True)
            canvas.itemconfig(sfondo_id, image=immagini_sfondo[indice_squadra])
            canvas.itemconfig(logo_id, image=immagini_logo[indice_squadra])
        except Exception as errore:
            canvas.itemconfig(sfondo_id, image="")
            canvas.configure(bg="#102c2a")
            print("Immagine squadra non caricata:", errore)
        canvas.itemconfig(nome_id, text=squadra["nome"])
        canvas.itemconfig(contatore, text=f"{indice_squadra + 1} / {len(squadre)}")
 
    def cambia(direzione):
        global indice_squadra
        indice_squadra = (indice_squadra + direzione) % len(squadre)
        aggiorna()
 
    def conferma(event=None):
        global squadra_avversaria
        squadra_avversaria = squadre[indice_squadra]["nome"]
        canvas.destroy()
        partita()
 
    canvas.tag_bind("indietro", "<Button-1>", lambda e: cambia(-1))
    canvas.tag_bind("avanti", "<Button-1>", lambda e: cambia(1))
    canvas.tag_bind("conferma", "<Button-1>", conferma)
    canvas.bind("<Left>", lambda e: cambia(-1))
    canvas.bind("<Right>", lambda e: cambia(1))
    canvas.bind("<Return>", conferma)
    canvas.focus_set()
    aggiorna()