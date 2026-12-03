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

    # -------------------- PARTITA --------------------
def partita():
    global gol_giocatore, gol_pc, turno, fase, direzione_portiere, tiro_pc
    campo = tk.Canvas(finestra, width=800, height=600, bg="#164f38", highlightthickness=0)
    campo.pack(fill="both", expand=True)
    campo.create_rectangle(0, 0, 800, 82, fill="#102c2a", outline="")
    campo.create_text(400, 20, text="SOCCER PENALTY 6.7", fill="#D4AF37", font=("Arial", 20, "bold"))
    punteggio = campo.create_text(400, 53, text="", fill="white", font=("Arial", 17, "bold"))
 
    # Campo e porta
    for i, y in enumerate(range(90, 570, 60)):
        campo.create_rectangle(0, y, 800, y + 60, fill="#27804a" if i % 2 == 0 else "#2d8950", outline="")
    campo.create_rectangle(35, 90, 765, 570, outline="#e9f4e9", width=3)
    campo.create_rectangle(226, 88, 574, 194, fill="#dce9e7", outline="#405457", width=2)
    for x in range(240, 570, 18):
        campo.create_line(x, 90, x, 192, fill="#9db8b2")
    for y in range(102, 193, 12):
        campo.create_line(228, y, 572, y, fill="#9db8b2")
    campo.create_line(220, 198, 220, 80, 580, 80, 580, 198, fill="#263d3b", width=14, capstyle=tk.ROUND, joinstyle=tk.ROUND)
    campo.create_line(220, 198, 220, 80, 580, 80, 580, 198, fill="#f6f7ed", width=8, capstyle=tk.ROUND, joinstyle=tk.ROUND)
    campo.create_rectangle(70, 270, 730, 330, fill="#153f32", outline="#b3d3aa", width=2)
    istruzioni = campo.create_text(400, 300, text="", fill="white", font=("Arial", 14, "bold"), width=620)
    zone = [280, 400, 520]
    for x in zone:
        campo.create_rectangle(x-55, 105, x+55, 190, outline="#D4AF37", width=3, tags="zona")
    palla = campo.create_oval(390, 480, 410, 500, fill="#f8f8f2", outline="#1f2925", width=2)

    # tiratori e portiere
    def omino(x, y, colore, tag):
        campo.create_oval(x-9, y-44, x+9, y-26, fill="#e8b995", outline="#302a26", tags=tag)
        campo.create_oval(x-9, y-46, x+9, y-36, fill="#302a26", outline="", tags=tag)
        campo.create_polygon(x-9, y-25, x+9, y-25, x+11, y+2, x-11, y+2, fill=colore, outline="#172d37", tags=tag)
        campo.create_line(x-7, y-20, x-19, y-6, fill=colore, width=7, capstyle=tk.ROUND, tags=tag)
        campo.create_line(x+7, y-20, x+17, y-8, fill=colore, width=7, capstyle=tk.ROUND, tags=tag)
        campo.create_line(x-5, y+9, x-12, y+28, fill="#f3f2e9", width=6, capstyle=tk.ROUND, tags=tag)
        campo.create_line(x+5, y+9, x+13, y+23, fill="#f3f2e9", width=6, capstyle=tk.ROUND, tags=tag)
    omino(345, 479, "#1677ff", "tiratore_tu")
    omino(455, 479, "#e64747", "tiratore_pc")
    campo.itemconfig("tiratore_pc", state="hidden")

    # Portiere disegnato a forme
    portiere = campo.create_oval(391, 122, 409, 140, fill="#e8b995", outline="#302a26")
    capelli = campo.create_oval(391, 120, 409, 130, fill="#302a26", outline="")
    corpo = campo.create_polygon(391, 141, 409, 141, 412, 165, 388, 165, fill="#f4c542", outline="#172d37")
    braccia = [campo.create_line(393, 145, 380, 158, fill="#f4c542", width=7, capstyle=tk.ROUND),
               campo.create_line(407, 145, 420, 158, fill="#f4c542", width=7, capstyle=tk.ROUND)]
    guanti = [campo.create_oval(376, 154, 384, 162, fill="white", outline="#34464b"),
              campo.create_oval(416, 154, 424, 162, fill="white", outline="#34464b")]
    pantaloncini = campo.create_polygon(389, 164, 411, 164, 412, 174, 388, 174, fill="#263746", outline="")
    gambe = [campo.create_line(394, 172, 388, 190, fill="#f3f2e9", width=6, capstyle=tk.ROUND),
             campo.create_line(406, 172, 412, 190, fill="#f3f2e9", width=6, capstyle=tk.ROUND)]
    scarpe = [campo.create_line(388, 190, 381, 190, fill="#202a31", width=5, capstyle=tk.ROUND),
              campo.create_line(412, 190, 419, 190, fill="#202a31", width=5, capstyle=tk.ROUND)]
    parti_portiere = [portiere, capelli, corpo] + braccia + guanti + [pantaloncini] + gambe + scarpe
    
    def disegna_portiere(x, colore):
        campo.itemconfig(corpo, fill=colore)
        for braccio in braccia:
            campo.itemconfig(braccio, fill=colore)
        campo.coords(portiere, x-9, 122, x+9, 140)
        campo.coords(capelli, x-9, 120, x+9, 130)
        campo.coords(corpo, x-9, 141, x+9, 141, x+12, 165, x-12, 165)
        campo.coords(braccia[0], x-7, 145, x-20, 158)
        campo.coords(braccia[1], x+7, 145, x+20, 158)
        campo.coords(guanti[0], x-24, 154, x-16, 162)
        campo.coords(guanti[1], x+16, 154, x+24, 162)
        campo.coords(pantaloncini, x-11, 164, x+11, 164, x+12, 174, x-12, 174)
        campo.coords(gambe[0], x-6, 172, x-12, 190)
        campo.coords(gambe[1], x+6, 172, x+12, 190)
        campo.coords(scarpe[0], x-12, 190, x-20, 190)
        campo.coords(scarpe[1], x+12, 190, x+20, 190)

    gol_giocatore, gol_pc, turno = 0, 0, 1
    fase, direzione_portiere, tiro_pc = "tiro", 1, 0

    def aggiorna_punteggio():
        if turno <= TURNI:
            numero = f"Rigore {turno}/{TURNI}"
        else:
            numero = f"Oltranza - coppia {turno-TURNI}"
        campo.itemconfig(punteggio, text=f"Tu {gol_giocatore} - {gol_pc} {squadra_avversaria}   |   {numero}")
 
    def mostra_tiratore(chi):
        campo.itemconfig("tiratore_tu", state="normal" if chi == "tu" else "hidden")
        campo.itemconfig("tiratore_pc", state="normal" if chi == "pc" else "hidden")

    def fine_partita():
        global fase
        fase = "fine"
        if gol_giocatore > gol_pc:
            stop_audio()
            suono("audio_vittoria")
            testo = "HAI VINTO! Sei il campione dei rigori!"
        else:
            stop_audio()
            suono("audio_sconfitta")
            testo = "Hai perso! Riprova!"
        campo.itemconfig(istruzioni, text=testo + "\nPremi INVIO per giocare ancora")

        def prossimo():
            global turno, fase
        turno += 1
        if turno > TURNI and gol_giocatore != gol_pc:
            aggiorna_punteggio()
            fine_partita()
        else:
            fase = "tiro"
            aggiorna_punteggio()
            mostra_tiratore("tu")
            testo = "IL TUO TIRO: clicca a sinistra, al centro o a destra nella porta"
            if turno > TURNI:
                testo = "OLTRANZA! Clicca in porta per tirare"
            campo.itemconfig(istruzioni, text=testo)
            campo.coords(palla, 390, 480, 410, 500)
            disegna_portiere(400, "#f4c542")

            def tiro_giocatore(event):
                global fase, gol_giocatore
        if fase != "tiro":
            return
        x = event.x
        direzione = min(range(3), key=lambda i: abs(x-zone[i]))
        campo.coords(palla, zone[direzione]-10, 155, zone[direzione]+10, 175)
        parata = random.randrange(3)
        disegna_portiere(zone[parata], "#f4c542")
        if parata == direzione:
            suono("audio_parata_pc")
            campo.itemconfig(istruzioni, text="PARATA! Ora tocca al computer tirare.")
        else:
            gol_giocatore += 1
            suono("audio_gol")
            campo.itemconfig(istruzioni, text="GOOOL! Ora tocca al computer tirare.")
        aggiorna_punteggio()
        fase = "attesa_pc"
        finestra.after(1000, prepara_tiro_pc)

    def prepara_tiro_pc():
        global fase, tiro_pc, direzione_portiere
        if fase != "attesa_pc":
            return
        tiro_pc = random.randrange(3)
        direzione_portiere = 1
        fase = "para"
        mostra_tiratore("pc")
        campo.coords(palla, 390, 480, 410, 500)
        campo.itemconfig(istruzioni, text="IL COMPUTER TIRA! Sposta il portiere con A/D o frecce, poi premi SPAZIO")
        disegna_portiere(zone[direzione_portiere], "#19a86b")

    def tasti(event):
        global fase, direzione_portiere, gol_pc, gol_giocatore, turno
        tasto = event.keysym.lower()
        if fase == "fine" and tasto == "return":
            stop_audio()
            gol_giocatore, gol_pc, turno = 0, 0, 1
            fase = "tiro"
            mostra_tiratore("tu")
            aggiorna_punteggio()
            campo.itemconfig(istruzioni, text="IL TUO TIRO: clicca a sinistra, al centro o a destra nella porta")
            campo.coords(palla, 390, 480, 410, 500)
            disegna_portiere(400, "#f4c542")
            return
        if fase != "para":
            return
        if tasto in ("left", "a"):
            direzione_portiere = max(0, direzione_portiere-1)
            disegna_portiere(zone[direzione_portiere], "#19a86b")
        elif tasto in ("right", "d"):
            direzione_portiere = min(2, direzione_portiere+1)
            disegna_portiere(zone[direzione_portiere], "#19a86b")
        elif tasto in ("space", "return"):
            campo.coords(palla, zone[tiro_pc]-10, 155, zone[tiro_pc]+10, 175)
            decisivo = turno >= TURNI and (gol_giocatore != gol_pc)
            if direzione_portiere == tiro_pc:
                if not decisivo:
                    suono("audio_parata")
                campo.itemconfig(istruzioni, text="GRANDE PARATA! Prossimo rigore.")
            else:
                gol_pc += 1
                if not decisivo:
                    suono("audio_gol_pc")
                campo.itemconfig(istruzioni, text="GOL DEL COMPUTER! Prossimo rigore.")
            aggiorna_punteggio()
            fase = "attesa_prossimo"
            finestra.after(1000, prossimo)

    campo.bind("<Button-1>", tiro_giocatore)
    finestra.bind("<KeyPress>", tasti)
    campo.focus_set()
    campo.itemconfig(istruzioni, text="IL TUO TIRO: clicca a sinistra, al centro o a destra nella porta")
    aggiorna_punteggio()
 
iniziale.tag_bind("gioca", "<Button-1>", lambda e: schermata_squadra())
finestra.mainloop()