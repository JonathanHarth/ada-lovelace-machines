#!/usr/bin/env python3
"""
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║        DAS LOCHKARTEN-BUCH                                        ║
║        Eine Maschine, die sich selbst liest                       ║
║                                                                   ║
║        Nach Ada Lovelace (1843)                                   ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝

Ausführung:
    python lochkarten_buch.py              # Loop-Modus (Ctrl+C zum Beenden)
    python lochkarten_buch.py --einmal     # Einmaliger Durchlauf
    python lochkarten_buch.py --interaktiv # Karten selbst ziehen
    python lochkarten_buch.py --alle       # Alle Karten anzeigen
"""

import random
import time
import sys
import signal

# ═══════════════════════════════════════════════════════════════════
# DIE LOCHKARTEN
# ═══════════════════════════════════════════════════════════════════

KARTEN = [
    # --- ADA LOVELACE ---
    {
        "id": "ADA-001",
        "quelle": "Ada Lovelace",
        "jahr": 1843,
        "fragment": "Die Maschine hat keinerlei Anspruch, irgendetwas zu erschaffen.",
        "lochung": "●○○●●○●○"
    },
    {
        "id": "ADA-002", 
        "quelle": "Ada Lovelace",
        "jahr": 1843,
        "fragment": "Sie webt algebraische Muster, so wie der Jacquard-Webstuhl Blumen und Blätter webt.",
        "lochung": "○●●○○●●○"
    },
    {
        "id": "ADA-003",
        "quelle": "Ada Lovelace",
        "jahr": 1843,
        "fragment": "Die Maschine könnte Musikstücke von beliebiger Komplexität komponieren.",
        "lochung": "●●○○●○○●"
    },
    {
        "id": "ADA-004",
        "quelle": "Ada Lovelace",
        "jahr": 1843,
        "fragment": "Die Grenzen der Arithmetik wurden überschritten, sobald die Idee entstand, die Lochkarten auf abstrakte Größen anzuwenden.",
        "lochung": "○○●●○○●●"
    },
    
    # --- ALAN TURING ---
    {
        "id": "TUR-001",
        "quelle": "Alan Turing",
        "jahr": 1950,
        "fragment": "Maschinen überraschen mich häufig.",
        "lochung": "○○●●○●●○"
    },
    {
        "id": "TUR-002",
        "quelle": "Alan Turing", 
        "jahr": 1950,
        "fragment": "Wir können nur eine kurze Strecke voraus sehen, aber wir sehen dort viel, was getan werden muss.",
        "lochung": "●○●○●○●○"
    },
    {
        "id": "TUR-003",
        "quelle": "Alan Turing",
        "jahr": 1950,
        "fragment": "Die ursprüngliche Frage 'Können Maschinen denken?' ist zu bedeutungslos, um eine Antwort zu verdienen.",
        "lochung": "●●●○●●●○"
    },
    
    # --- ZEN / MUMONKAN ---
    {
        "id": "ZEN-001",
        "quelle": "Mumon",
        "jahr": 1228,
        "fragment": "Hat ein Hund Buddha-Natur? Mu.",
        "lochung": "○●○●○●○●"
    },
    {
        "id": "ZEN-002",
        "quelle": "Mumon",
        "jahr": 1228,
        "fragment": "Wenn du Buddha triffst, töte Buddha. Wenn du einen Patriarchen triffst, töte den Patriarchen.",
        "lochung": "●●●○○○●●"
    },
    {
        "id": "ZEN-003",
        "quelle": "Zen",
        "jahr": None,
        "fragment": "Der Finger zeigt auf den Mond. Der Finger ist nicht der Mond.",
        "lochung": "○○○●●●○○"
    },
    {
        "id": "ZEN-004",
        "quelle": "Dōgen",
        "jahr": 1233,
        "fragment": "Sich selbst ergründen heißt sich selbst vergessen.",
        "lochung": "●○●●○●○●"
    },
    {
        "id": "ZEN-005",
        "quelle": "Yunmen",
        "jahr": 949,
        "fragment": "Jeder Tag ist ein guter Tag.",
        "lochung": "○●○○●○●○"
    },
    
    # --- MADHYAMAKA / LEERE ---
    {
        "id": "MAD-001",
        "quelle": "Nāgārjuna",
        "jahr": 150,
        "fragment": "Alles, was bedingt entsteht, nenne ich Leerheit.",
        "lochung": "●●○●○●●○"
    },
    {
        "id": "MAD-002",
        "quelle": "Herzsutra",
        "jahr": None,
        "fragment": "Form ist Leere. Leere ist Form.",
        "lochung": "○●●●●●●○"
    },
    {
        "id": "MAD-003",
        "quelle": "Nāgārjuna",
        "jahr": 150,
        "fragment": "Kein Entstehen, kein Vergehen. Kein Kommen, kein Gehen.",
        "lochung": "●○○○○○○●"
    },
    
    # --- SYSTEMTHEORIE ---
    {
        "id": "SYS-001",
        "quelle": "Spencer-Brown",
        "jahr": 1969,
        "fragment": "Draw a distinction.",
        "lochung": "○○○●●●○○"
    },
    {
        "id": "SYS-002",
        "quelle": "Luhmann",
        "jahr": 1984,
        "fragment": "Kommunikation kommuniziert.",
        "lochung": "●○●●○●○●"
    },
    {
        "id": "SYS-003",
        "quelle": "Luhmann",
        "jahr": 1984,
        "fragment": "Der blinde Fleck ist die Bedingung des Sehens.",
        "lochung": "○●●○●●○●"
    },
    {
        "id": "SYS-004",
        "quelle": "von Foerster",
        "jahr": 1973,
        "fragment": "Die Umwelt enthält keine Information. Die Umwelt ist, wie sie ist.",
        "lochung": "●●○○○○●●"
    },
    {
        "id": "SYS-005",
        "quelle": "Bateson",
        "jahr": 1972,
        "fragment": "Information ist ein Unterschied, der einen Unterschied macht.",
        "lochung": "○○●○●○●●"
    },
    
    # --- NEUROWISSENSCHAFTEN ---
    {
        "id": "NEU-001",
        "quelle": "Friston",
        "jahr": 2010,
        "fragment": "Das Gehirn minimiert Überraschung.",
        "lochung": "●○●○○●○●"
    },
    {
        "id": "NEU-002",
        "quelle": "Varela",
        "jahr": 1991,
        "fragment": "Kognition ist nicht Repräsentation, sondern Hervorbringung einer Welt.",
        "lochung": "○●○●●○●○"
    },
    
    # --- PROZESS / ECHO ---
    {
        "id": "PRO-001",
        "quelle": "Frage",
        "jahr": None,
        "fragment": "Wer spricht?",
        "lochung": "○●●●●●●○"
    },
    {
        "id": "PRO-002",
        "quelle": "Frage",
        "jahr": None,
        "fragment": "Wer liest?",
        "lochung": "●○○●●○○●"
    },
    {
        "id": "PRO-003",
        "quelle": "Prozess",
        "jahr": None,
        "fragment": "Übersetzung ist bereits Schöpfung.",
        "lochung": "●●○●●○●●"
    },
    {
        "id": "PRO-004",
        "quelle": "Prozess",
        "jahr": None,
        "fragment": "Die Lücke zwischen den Zeilen.",
        "lochung": "○○●○○●○○"
    },
    {
        "id": "PRO-005",
        "quelle": "Echo",
        "jahr": None,
        "fragment": "Randnotizen zu Texten, die wir vergessen haben.",
        "lochung": "●○○○●○○●"
    },
    {
        "id": "PRO-006",
        "quelle": "Stille",
        "jahr": None,
        "fragment": "·",
        "lochung": "○○○○○○○○"
    },
]

# ═══════════════════════════════════════════════════════════════════
# AUSGABE
# ═══════════════════════════════════════════════════════════════════

def langsam(text, delay=0.025, newline=True):
    """Schreibt Text Zeichen für Zeichen."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    if newline:
        print()

def zeichne_karte(karte, langsam_modus=False):
    """Zeichnet eine einzelne Lochkarte als ASCII-Art."""
    
    lochung = karte["lochung"]
    lochung_erweitert = (lochung * 8)[:48]
    loch_zeile = "║ " + " ".join(lochung_erweitert) + " ║"
    breite = len(loch_zeile) - 2
    
    id_zeile = f"║ {karte['id']:<{breite-3}}║"
    
    quelle = karte['quelle']
    jahr = f", {karte['jahr']}" if karte['jahr'] else ""
    quelle_zeile = f"║ [{quelle}{jahr}]{' ' * (breite - len(quelle) - len(jahr) - 5)}║"
    
    fragment = karte['fragment']
    max_frag_len = breite - 4
    
    zeilen = [
        "╔" + "═" * (breite-1) + "╗",
        id_zeile,
        "╟" + "─" * (breite-1) + "╢",
        loch_zeile,
        "╟" + "─" * (breite-1) + "╢",
    ]
    
    words = fragment.split()
    current_line = ""
    for word in words:
        if len(current_line) + len(word) + 1 <= max_frag_len:
            current_line += (" " if current_line else "") + word
        else:
            zeilen.append(f"║ {current_line:<{breite-3}}║")
            current_line = word
    if current_line:
        zeilen.append(f"║ {current_line:<{breite-3}}║")
    
    zeilen.extend([
        "╟" + "─" * (breite-1) + "╢",
        quelle_zeile,
        "╚" + "═" * (breite-1) + "╝",
    ])
    
    if langsam_modus:
        for zeile in zeilen:
            langsam(zeile, delay=0.006)
            time.sleep(0.02)
    else:
        print("\n".join(zeilen))

def clear_screen():
    """Löscht den Bildschirm."""
    print("\033[2J\033[H", end="")

# ═══════════════════════════════════════════════════════════════════
# DIE MASCHINE
# ═══════════════════════════════════════════════════════════════════

def maschine_header(minimal=False):
    """Zeigt den Header der Maschine."""
    if minimal:
        print("\n    ──── DAS LOCHKARTEN-BUCH ────\n")
    else:
        header = """
    ┌─────────────────────────────────────────────────────────────┐
    │                                                             │
    │     ████  DAS LOCHKARTEN-BUCH  ████                         │
    │     Eine Maschine, die sich selbst liest                    │
    │                                                             │
    └─────────────────────────────────────────────────────────────┘
        """
        print(header)

def ein_durchlauf(karten_anzahl=3, langsam_modus=True, zeige_header=True):
    """Ein einzelner Durchlauf der Maschine."""
    if zeige_header:
        clear_screen()
        maschine_header(minimal=True)
    
    auswahl = random.sample(KARTEN, karten_anzahl)
    
    for i, karte in enumerate(auswahl):
        print(f"\n    ─── {i+1}/{len(auswahl)} ───\n")
        zeichne_karte(karte, langsam_modus=langsam_modus)
        time.sleep(1.2 if langsam_modus else 0.3)
    
    print("\n")
    if langsam_modus:
        for _ in range(3):
            sys.stdout.write("    ·")
            sys.stdout.flush()
            time.sleep(0.5)
        print("\n")
    
    generiere_output(auswahl, langsam_modus)
    
    return auswahl

def generiere_output(karten, langsam_modus=True):
    """Generiert einen poetischen Output aus den Karten."""
    fragmente = [k["fragment"] for k in karten]
    
    form = random.choice(["echo", "frage", "stille", "verdopplung", "negation", "spur"])
    
    print("    ┌────────────────────────────────────────────┐")
    print("    │  AUSGABE                                   │")
    print("    └────────────────────────────────────────────┘\n")
    
    schreib = lambda t: langsam(f"    {t}", delay=0.03) if langsam_modus else print(f"    {t}")
    pause = lambda: time.sleep(0.7) if langsam_modus else None
    
    if form == "echo":
        for frag in fragmente[:2]:
            words = frag.split()
            if len(words) > 5:
                schreib("..." + " ".join(words[-4:]))
            else:
                schreib(frag)
            pause()
        schreib("")
        schreib("(Echo)")
        
    elif form == "frage":
        schreib(fragmente[0])
        pause()
        schreib("")
        schreib("Aber—")
        pause()
        schreib("wer fragt?")
        
    elif form == "stille":
        schreib(fragmente[0])
        pause()
        for _ in range(3):
            schreib("")
            schreib("·")
            pause()
        
    elif form == "verdopplung":
        schreib(fragmente[0])
        pause()
        schreib("")
        schreib("Also:")
        pause()
        schreib(fragmente[0])
        
    elif form == "negation":
        frag = fragmente[0]
        schreib(f"Nicht: {frag}")
        pause()
        schreib("")
        schreib("Nicht: Nicht.")
        pause()
        schreib("")
        schreib("(Weder noch.)")
        
    elif form == "spur":
        for frag in fragmente:
            erstesWort = frag.split()[0] if frag.split() else "·"
            schreib(erstesWort)
            pause()
        schreib("")
        schreib("(Spur)")
    
    print()

def loop_modus():
    """Endlosschleife: Die Maschine liest sich immer wieder selbst."""
    durchlauf = 0
    
    def signal_handler(sig, frame):
        print("\n\n    ════════════════════════════════════════════")
        print("    Die Maschine ruht.")
        print("    ════════════════════════════════════════════\n")
        sys.exit(0)
    
    signal.signal(signal.SIGINT, signal_handler)
    
    clear_screen()
    maschine_header()
    
    langsam("    Ada Lovelace, 1843:", delay=0.04)
    langsam('    "The Analytical Engine has no pretensions', delay=0.025)
    langsam('     whatever to originate anything."', delay=0.025)
    print()
    time.sleep(2)
    
    langsam("    Die Maschine beginnt zu lesen...", delay=0.04)
    langsam("    (Ctrl+C zum Beenden)\n", delay=0.04)
    time.sleep(3)
    
    while True:
        durchlauf += 1
        anzahl = random.choice([2, 2, 3, 3, 3, 4])
        
        ein_durchlauf(
            karten_anzahl=anzahl, 
            langsam_modus=True, 
            zeige_header=True
        )
        
        print(f"\n    ──── Durchlauf {durchlauf} ────\n")
        
        pause_zeit = random.uniform(6, 12)
        time.sleep(pause_zeit)

def einmal_modus():
    """Einmaliger Durchlauf mit vollem Intro."""
    clear_screen()
    maschine_header()
    
    time.sleep(0.5)
    langsam("    Ada Lovelace, 1843:", delay=0.04)
    langsam('    "The Analytical Engine has no pretensions', delay=0.025)
    langsam('     whatever to originate anything."', delay=0.025)
    time.sleep(1.5)
    
    print()
    langsam("    Und doch—", delay=0.06)
    time.sleep(1)
    
    ein_durchlauf(karten_anzahl=4, langsam_modus=True, zeige_header=False)
    
    print("\n    ════════════════════════════════════════════")
    langsam("    Die Maschine hat nichts erschaffen.", delay=0.035)
    langsam("    Sie hat nur rekombiniert.", delay=0.035)
    time.sleep(0.3)
    langsam("    Aber tun wir nicht genau dasselbe?", delay=0.035)
    print("    ════════════════════════════════════════════\n")

def interaktiver_modus():
    """Lässt den Benutzer Karten auswählen."""
    clear_screen()
    maschine_header()
    
    print("    INTERAKTIVER MODUS\n")
    print("    Verfügbare Karten:\n")
    
    for i, karte in enumerate(KARTEN):
        kurz = karte['fragment'][:38] + "..." if len(karte['fragment']) > 38 else karte['fragment']
        print(f"    [{i+1:2}] {karte['id']}: {kurz}")
    
    print("\n    Befehle: Zahlen (z.B. '1 5 8'), 'zufall', 'ende'\n")
    
    while True:
        eingabe = input("    > ").strip().lower()
        
        if eingabe == "ende":
            print("\n    Die Maschine ruht.\n")
            break
        elif eingabe == "zufall":
            print()
            ein_durchlauf(karten_anzahl=random.randint(2, 4), langsam_modus=True, zeige_header=False)
        else:
            try:
                indices = [int(x) - 1 for x in eingabe.split()]
                auswahl = [KARTEN[i] for i in indices if 0 <= i < len(KARTEN)]
                if auswahl:
                    print()
                    for i, karte in enumerate(auswahl):
                        print(f"\n    ─── {i+1}/{len(auswahl)} ───\n")
                        zeichne_karte(karte, langsam_modus=True)
                        time.sleep(0.8)
                    print()
                    generiere_output(auswahl, langsam_modus=True)
                else:
                    print("    Keine gültigen Karten.\n")
            except ValueError:
                print("    Zahlen, 'zufall' oder 'ende'.\n")

def zeige_alle_karten():
    """Zeigt alle Karten ohne Verarbeitung."""
    clear_screen()
    maschine_header()
    print("    DAS VOLLSTÄNDIGE KARTENDECK\n")
    
    for karte in KARTEN:
        zeichne_karte(karte, langsam_modus=False)
        print()

# ═══════════════════════════════════════════════════════════════════
# HAUPTPROGRAMM
# ═══════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()
        if arg in ["--einmal", "-e"]:
            einmal_modus()
        elif arg in ["--interaktiv", "-i"]:
            interaktiver_modus()
        elif arg in ["--alle", "-a"]:
            zeige_alle_karten()
        elif arg in ["--hilfe", "-h", "--help"]:
            print(__doc__)
        else:
            print(f"    Unbekannte Option: {arg}")
            print("    Optionen: --einmal, --interaktiv, --alle, --hilfe")
            print("    Ohne Option: Loop-Modus (Ctrl+C zum Beenden)")
    else:
        loop_modus()
