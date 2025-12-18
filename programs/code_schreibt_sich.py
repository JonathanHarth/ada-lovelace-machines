#!/usr/bin/env python3
"""
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║        DER CODE, DER SICH SCHREIBT                                ║
║        Eine Maschine, die ihren eigenen Bauplan zeigt             ║
║                                                                   ║
║        Für den Vortrag: Links dieser Code, rechts das Programm    ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝

Ausführung:
    python code_schreibt_sich.py                    # Loop-Modus
    python code_schreibt_sich.py --einmal           # Einmaliger Durchlauf
    python code_schreibt_sich.py --schnell          # Schnellerer Durchlauf
    python code_schreibt_sich.py datei.py           # Andere Datei anzeigen
"""

import time
import sys
import os
import signal

# ═══════════════════════════════════════════════════════════════════
# KONFIGURATION
# ═══════════════════════════════════════════════════════════════════

# Standard-Datei: das Lochkarten-Buch
STANDARD_DATEI = "lochkarten_buch.py"

# Geschwindigkeiten (Sekunden pro Zeichen)
GESCHWINDIGKEIT = {
    "normal": 0.008,
    "kommentar": 0.004,      # Kommentare etwas schneller
    "leerzeile": 0.3,        # Pause bei Leerzeilen
    "abschnitt": 1.5,        # Pause bei ═══ Trennern
    "string": 0.006,         # Strings etwas schneller
    "wichtig": 0.015,        # Wichtige Zeilen langsamer
}

# ANSI Farben
class Farbe:
    RESET = "\033[0m"
    GRAU = "\033[90m"
    GRUEN = "\033[32m"
    BLAU = "\033[34m"
    GELB = "\033[33m"
    CYAN = "\033[36m"
    MAGENTA = "\033[35m"
    WEISS = "\033[97m"
    DIM = "\033[2m"

# ═══════════════════════════════════════════════════════════════════
# CODE-ANALYSE
# ═══════════════════════════════════════════════════════════════════

def analysiere_zeile(zeile):
    """
    Analysiert eine Zeile und gibt Typ und Farbe zurück.
    """
    stripped = zeile.strip()
    
    # Leerzeile
    if not stripped:
        return "leerzeile", Farbe.RESET
    
    # Abschnitt-Trenner
    if "═══" in zeile or "───" in zeile:
        return "abschnitt", Farbe.GRAU
    
    # Kommentare
    if stripped.startswith("#"):
        return "kommentar", Farbe.GRAU
    
    # Docstrings
    if stripped.startswith('"""') or stripped.startswith("'''"):
        return "docstring", Farbe.GRAU
    
    # Wichtige Schlüsselwörter
    if any(kw in stripped for kw in ["def ", "class ", "if __name__"]):
        return "wichtig", Farbe.GELB
    
    # Import-Statements
    if stripped.startswith("import ") or stripped.startswith("from "):
        return "import", Farbe.CYAN
    
    # Strings mit Fragmenten (die Karten-Texte)
    if '"fragment"' in zeile or "'fragment'" in zeile:
        return "wichtig", Farbe.WEISS
    
    # Dictionary/List-Einträge
    if stripped.startswith('"') or stripped.startswith("'"):
        return "string", Farbe.GRUEN
    
    # Return-Statements
    if "return " in stripped:
        return "wichtig", Farbe.MAGENTA
    
    # Print-Statements
    if "print(" in stripped or "langsam(" in stripped:
        return "output", Farbe.BLAU
    
    return "normal", Farbe.RESET

def ist_in_docstring(zeilen, index):
    """Prüft, ob wir uns in einem mehrzeiligen Docstring befinden."""
    docstring_offen = False
    for i in range(index):
        zeile = zeilen[i]
        if '"""' in zeile or "'''" in zeile:
            # Zähle Anführungszeichen
            count = zeile.count('"""') + zeile.count("'''")
            if count == 1:
                docstring_offen = not docstring_offen
            # Bei count == 2 öffnet und schließt sich in derselben Zeile
    return docstring_offen

# ═══════════════════════════════════════════════════════════════════
# AUSGABE
# ═══════════════════════════════════════════════════════════════════

def clear_screen():
    """Löscht den Bildschirm."""
    print("\033[2J\033[H", end="")

def schreibe_zeile(zeile, farbe, geschwindigkeit, zeilennummer=None):
    """Schreibt eine Zeile Zeichen für Zeichen."""
    
    # Zeilennummer anzeigen (optional, auskommentiert für cleanen Look)
    # if zeilennummer is not None:
    #     prefix = f"{Farbe.DIM}{zeilennummer:4d} │ {Farbe.RESET}"
    #     sys.stdout.write(prefix)
    
    sys.stdout.write(farbe)
    
    for char in zeile:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(geschwindigkeit)
    
    sys.stdout.write(Farbe.RESET)
    print()  # Newline

def schreibe_code(code, schnell=False):
    """
    Schreibt den Code Zeile für Zeile auf den Bildschirm.
    """
    zeilen = code.split('\n')
    
    speed_multiplier = 0.3 if schnell else 1.0
    
    in_docstring = False
    
    for i, zeile in enumerate(zeilen):
        # Docstring-Tracking
        if '"""' in zeile or "'''" in zeile:
            count = zeile.count('"""') + zeile.count("'''")
            if count == 1:
                in_docstring = not in_docstring
        
        # Analyse
        typ, farbe = analysiere_zeile(zeile)
        
        # In Docstrings: grau
        if in_docstring or typ == "docstring":
            farbe = Farbe.GRAU
        
        # Geschwindigkeit bestimmen
        if typ == "leerzeile":
            print()
            time.sleep(GESCHWINDIGKEIT["leerzeile"] * speed_multiplier)
            continue
        elif typ == "abschnitt":
            geschw = GESCHWINDIGKEIT["kommentar"] * speed_multiplier
            # Extra Pause nach Abschnitten
            schreibe_zeile(zeile, farbe, geschw, i+1)
            time.sleep(GESCHWINDIGKEIT["abschnitt"] * speed_multiplier)
            continue
        elif typ == "kommentar":
            geschw = GESCHWINDIGKEIT["kommentar"] * speed_multiplier
        elif typ == "wichtig":
            geschw = GESCHWINDIGKEIT["wichtig"] * speed_multiplier
        elif typ == "string":
            geschw = GESCHWINDIGKEIT["string"] * speed_multiplier
        else:
            geschw = GESCHWINDIGKEIT["normal"] * speed_multiplier
        
        schreibe_zeile(zeile, farbe, geschw, i+1)

# ═══════════════════════════════════════════════════════════════════
# MODI
# ═══════════════════════════════════════════════════════════════════

def header():
    """Zeigt den Header."""
    h = f"""
{Farbe.GRAU}    ┌─────────────────────────────────────────────────────────────┐
    │                                                             │
    │     DER CODE, DER SICH SCHREIBT                             │
    │                                                             │
    └─────────────────────────────────────────────────────────────┘{Farbe.RESET}
    """
    print(h)
    time.sleep(1)

def lade_datei(pfad):
    """Lädt eine Datei und gibt den Inhalt zurück."""
    try:
        with open(pfad, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        # Versuche im selben Verzeichnis
        verzeichnis = os.path.dirname(os.path.abspath(__file__))
        alternativer_pfad = os.path.join(verzeichnis, pfad)
        try:
            with open(alternativer_pfad, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            print(f"    Fehler: Datei '{pfad}' nicht gefunden.")
            sys.exit(1)

def loop_modus(datei, schnell=False):
    """Endlosschleife: Der Code schreibt sich immer wieder."""
    durchlauf = 0
    
    def signal_handler(sig, frame):
        print(f"\n\n{Farbe.GRAU}    ════════════════════════════════════════════")
        print("    Der Code ruht.")
        print(f"    ════════════════════════════════════════════{Farbe.RESET}\n")
        sys.exit(0)
    
    signal.signal(signal.SIGINT, signal_handler)
    
    code = lade_datei(datei)
    
    while True:
        durchlauf += 1
        
        clear_screen()
        header()
        
        print(f"{Farbe.DIM}    Durchlauf {durchlauf} · {datei}{Farbe.RESET}")
        print(f"{Farbe.DIM}    (Ctrl+C zum Beenden){Farbe.RESET}\n")
        time.sleep(2)
        
        schreibe_code(code, schnell=schnell)
        
        print(f"\n{Farbe.GRAU}    ──── Ende des Codes ────{Farbe.RESET}")
        print(f"{Farbe.GRAU}    Neustart in 5 Sekunden...{Farbe.RESET}\n")
        time.sleep(5)

def einmal_modus(datei, schnell=False):
    """Einmaliger Durchlauf."""
    clear_screen()
    header()
    
    print(f"{Farbe.DIM}    {datei}{Farbe.RESET}\n")
    time.sleep(1)
    
    code = lade_datei(datei)
    schreibe_code(code, schnell=schnell)
    
    print(f"\n{Farbe.GRAU}    ════════════════════════════════════════════")
    print("    Der Code hat sich geschrieben.")
    print(f"    ════════════════════════════════════════════{Farbe.RESET}\n")

# ═══════════════════════════════════════════════════════════════════
# HAUPTPROGRAMM
# ═══════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    datei = STANDARD_DATEI
    schnell = False
    einmal = False
    
    # Argumente parsen
    args = sys.argv[1:]
    
    for arg in args:
        if arg in ["--schnell", "-s"]:
            schnell = True
        elif arg in ["--einmal", "-e"]:
            einmal = True
        elif arg in ["--hilfe", "-h", "--help"]:
            print(__doc__)
            sys.exit(0)
        elif not arg.startswith("-"):
            datei = arg
    
    # Modus starten
    if einmal:
        einmal_modus(datei, schnell=schnell)
    else:
        loop_modus(datei, schnell=schnell)
