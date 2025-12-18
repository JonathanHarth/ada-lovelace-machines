#!/usr/bin/env python3
"""
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║        THE PUNCH CARD BOOK                                        ║
║        A Machine That Reads Itself                                ║
║                                                                   ║
║        After Ada Lovelace (1843)                                  ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝

Terminal version for the lecture
"Ada Lovelace and the Thinking of Machines"

Usage:
    python punch_card_book_terminal.py              # Loop mode (Ctrl+C to quit)
    python punch_card_book_terminal.py --once       # Single run
    python punch_card_book_terminal.py --interactive # Select cards manually
    python punch_card_book_terminal.py --all        # Show all cards
"""

import random
import time
import sys
import signal

# ═══════════════════════════════════════════════════════════════════
# THE PUNCH CARDS
# ═══════════════════════════════════════════════════════════════════

CARDS = [
    # --- ADA LOVELACE ---
    {
        "id": "ADA-001",
        "source": "Ada Lovelace",
        "year": 1843,
        "fragment": "The machine has no pretensions to originate anything.",
        "holes": "●○○●●○●○"
    },
    {
        "id": "ADA-002", 
        "source": "Ada Lovelace",
        "year": 1843,
        "fragment": "It weaves algebraical patterns just as the Jacquard loom weaves flowers and leaves.",
        "holes": "○●●○○●●○"
    },
    {
        "id": "ADA-003",
        "source": "Ada Lovelace",
        "year": 1843,
        "fragment": "The engine might compose elaborate pieces of music of any degree of complexity.",
        "holes": "●●○○●○○●"
    },
    {
        "id": "ADA-004",
        "source": "Ada Lovelace",
        "year": 1843,
        "fragment": "The bounds of arithmetic were outstepped the moment the idea of applying the cards to abstract quantities arose.",
        "holes": "○○●●○○●●"
    },
    
    # --- ALAN TURING ---
    {
        "id": "TUR-001",
        "source": "Alan Turing",
        "year": 1950,
        "fragment": "Machines take me by surprise with great frequency.",
        "holes": "○○●●○●●○"
    },
    {
        "id": "TUR-002",
        "source": "Alan Turing", 
        "year": 1950,
        "fragment": "We can only see a short distance ahead, but we can see plenty there that needs to be done.",
        "holes": "●○●○●○●○"
    },
    {
        "id": "TUR-003",
        "source": "Alan Turing",
        "year": 1950,
        "fragment": "The original question, 'Can machines think?' is too meaningless to deserve discussion.",
        "holes": "●●●○●●●○"
    },
    
    # --- ZEN / MUMONKAN ---
    {
        "id": "ZEN-001",
        "source": "Mumon",
        "year": 1228,
        "fragment": "Does a dog have Buddha-nature? Mu.",
        "holes": "○●○●○●○●"
    },
    {
        "id": "ZEN-002",
        "source": "Mumon",
        "year": 1228,
        "fragment": "If you meet the Buddha, kill the Buddha. If you meet a patriarch, kill the patriarch.",
        "holes": "●●●○○○●●"
    },
    {
        "id": "ZEN-003",
        "source": "Zen",
        "year": None,
        "fragment": "The finger points at the moon. The finger is not the moon.",
        "holes": "○○○●●●○○"
    },
    {
        "id": "ZEN-004",
        "source": "Dōgen",
        "year": 1233,
        "fragment": "To study the self is to forget the self.",
        "holes": "●○●●○●○●"
    },
    {
        "id": "ZEN-005",
        "source": "Yunmen",
        "year": 949,
        "fragment": "Every day is a good day.",
        "holes": "○●○○●○●○"
    },
    
    # --- MADHYAMAKA / EMPTINESS ---
    {
        "id": "MAD-001",
        "source": "Nāgārjuna",
        "year": 150,
        "fragment": "Whatever arises dependently, that I call emptiness.",
        "holes": "●●○●○●●○"
    },
    {
        "id": "MAD-002",
        "source": "Heart Sutra",
        "year": None,
        "fragment": "Form is emptiness. Emptiness is form.",
        "holes": "○●●●●●●○"
    },
    {
        "id": "MAD-003",
        "source": "Nāgārjuna",
        "year": 150,
        "fragment": "No arising, no ceasing. No coming, no going.",
        "holes": "●○○○○○○●"
    },
    
    # --- SYSTEMS THEORY ---
    {
        "id": "SYS-001",
        "source": "Spencer-Brown",
        "year": 1969,
        "fragment": "Draw a distinction.",
        "holes": "○○○●●●○○"
    },
    {
        "id": "SYS-002",
        "source": "Luhmann",
        "year": 1984,
        "fragment": "Communication communicates.",
        "holes": "●○●●○●○●"
    },
    {
        "id": "SYS-003",
        "source": "Luhmann",
        "year": 1984,
        "fragment": "The blind spot is the condition of seeing.",
        "holes": "○●●○●●○●"
    },
    {
        "id": "SYS-004",
        "source": "von Foerster",
        "year": 1973,
        "fragment": "The environment contains no information. The environment is as it is.",
        "holes": "●●○○○○●●"
    },
    {
        "id": "SYS-005",
        "source": "Bateson",
        "year": 1972,
        "fragment": "Information is a difference that makes a difference.",
        "holes": "○○●○●○●●"
    },
    
    # --- NEUROSCIENCE ---
    {
        "id": "NEU-001",
        "source": "Friston",
        "year": 2010,
        "fragment": "The brain minimizes surprise.",
        "holes": "●○●○○●○●"
    },
    {
        "id": "NEU-002",
        "source": "Varela",
        "year": 1991,
        "fragment": "Cognition is not representation but the enactment of a world.",
        "holes": "○●○●●○●○"
    },
    
    # --- PROCESS / ECHO ---
    {
        "id": "PRO-001",
        "source": "Question",
        "year": None,
        "fragment": "Who speaks?",
        "holes": "○●●●●●●○"
    },
    {
        "id": "PRO-002",
        "source": "Question",
        "year": None,
        "fragment": "Who reads?",
        "holes": "●○○●●○○●"
    },
    {
        "id": "PRO-003",
        "source": "Process",
        "year": None,
        "fragment": "Translation is already creation.",
        "holes": "●●○●●○●●"
    },
    {
        "id": "PRO-004",
        "source": "Process",
        "year": None,
        "fragment": "The gap between the lines.",
        "holes": "○○●○○●○○"
    },
    {
        "id": "PRO-005",
        "source": "Echo",
        "year": None,
        "fragment": "Marginal notes to texts we have forgotten.",
        "holes": "●○○○●○○●"
    },
    {
        "id": "PRO-006",
        "source": "Silence",
        "year": None,
        "fragment": "·",
        "holes": "○○○○○○○○"
    },
]

# ═══════════════════════════════════════════════════════════════════
# OUTPUT
# ═══════════════════════════════════════════════════════════════════

def typewrite(text, delay=0.025, newline=True):
    """Write text character by character."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    if newline:
        print()

def draw_card(card, slow_mode=False):
    """Draw a single punch card as ASCII art."""
    
    holes = card["holes"]
    holes_extended = (holes * 8)[:48]
    hole_line = "║ " + " ".join(holes_extended) + " ║"
    width = len(hole_line) - 2
    
    id_line = f"║ {card['id']:<{width-3}}║"
    
    source = card['source']
    year = f", {card['year']}" if card['year'] else ""
    source_line = f"║ [{source}{year}]{' ' * (width - len(source) - len(year) - 5)}║"
    
    fragment = card['fragment']
    max_frag_len = width - 4
    
    lines = [
        "╔" + "═" * (width-1) + "╗",
        id_line,
        "╟" + "─" * (width-1) + "╢",
        hole_line,
        "╟" + "─" * (width-1) + "╢",
    ]
    
    words = fragment.split()
    current_line = ""
    for word in words:
        if len(current_line) + len(word) + 1 <= max_frag_len:
            current_line += (" " if current_line else "") + word
        else:
            lines.append(f"║ {current_line:<{width-3}}║")
            current_line = word
    if current_line:
        lines.append(f"║ {current_line:<{width-3}}║")
    
    lines.extend([
        "╟" + "─" * (width-1) + "╢",
        source_line,
        "╚" + "═" * (width-1) + "╝",
    ])
    
    if slow_mode:
        for line in lines:
            typewrite(line, delay=0.006)
            time.sleep(0.02)
    else:
        print("\n".join(lines))

def clear_screen():
    """Clear the screen."""
    print("\033[2J\033[H", end="")

# ═══════════════════════════════════════════════════════════════════
# THE MACHINE
# ═══════════════════════════════════════════════════════════════════

def machine_header(minimal=False):
    """Show the machine header."""
    if minimal:
        print("\n    ──── THE PUNCH CARD BOOK ────\n")
    else:
        header = """
    ┌─────────────────────────────────────────────────────────────┐
    │                                                             │
    │     ████  THE PUNCH CARD BOOK  ████                         │
    │     A Machine That Reads Itself                             │
    │                                                             │
    └─────────────────────────────────────────────────────────────┘
        """
        print(header)

def single_run(num_cards=3, slow_mode=True, show_header=True):
    """A single run of the machine."""
    if show_header:
        clear_screen()
        machine_header(minimal=True)
    
    selection = random.sample(CARDS, num_cards)
    
    for i, card in enumerate(selection):
        print(f"\n    ─── {i+1}/{len(selection)} ───\n")
        draw_card(card, slow_mode=slow_mode)
        time.sleep(1.2 if slow_mode else 0.3)
    
    print("\n")
    if slow_mode:
        for _ in range(3):
            sys.stdout.write("    ·")
            sys.stdout.flush()
            time.sleep(0.5)
        print("\n")
    
    generate_output(selection, slow_mode)
    
    return selection

def generate_output(cards, slow_mode=True):
    """Generate poetic output from the cards."""
    fragments = [c["fragment"] for c in cards]
    
    form = random.choice(["echo", "question", "silence", "doubling", "negation", "trace"])
    
    print("    ┌────────────────────────────────────────────┐")
    print("    │  OUTPUT                                    │")
    print("    └────────────────────────────────────────────┘\n")
    
    write = lambda t: typewrite(f"    {t}", delay=0.03) if slow_mode else print(f"    {t}")
    pause = lambda: time.sleep(0.7) if slow_mode else None
    
    if form == "echo":
        for frag in fragments[:2]:
            words = frag.split()
            if len(words) > 5:
                write("..." + " ".join(words[-4:]))
            else:
                write(frag)
            pause()
        write("")
        write("(Echo)")
        
    elif form == "question":
        write(fragments[0])
        pause()
        write("")
        write("But—")
        pause()
        write("who asks?")
        
    elif form == "silence":
        write(fragments[0])
        pause()
        for _ in range(3):
            write("")
            write("·")
            pause()
        
    elif form == "doubling":
        write(fragments[0])
        pause()
        write("")
        write("Thus:")
        pause()
        write(fragments[0])
        
    elif form == "negation":
        frag = fragments[0]
        write(f"Not: {frag}")
        pause()
        write("")
        write("Not: Not.")
        pause()
        write("")
        write("(Neither nor.)")
        
    elif form == "trace":
        for frag in fragments:
            first_word = frag.split()[0] if frag.split() else "·"
            write(first_word)
            pause()
        write("")
        write("(Trace)")
    
    print()

def loop_mode():
    """Infinite loop: The machine reads itself over and over."""
    cycle = 0
    
    def signal_handler(sig, frame):
        print("\n\n    ════════════════════════════════════════════")
        print("    The machine rests.")
        print("    ════════════════════════════════════════════\n")
        sys.exit(0)
    
    signal.signal(signal.SIGINT, signal_handler)
    
    clear_screen()
    machine_header()
    
    typewrite("    Ada Lovelace, 1843:", delay=0.04)
    typewrite('    "The Analytical Engine has no pretensions', delay=0.025)
    typewrite('     whatever to originate anything."', delay=0.025)
    print()
    time.sleep(2)
    
    typewrite("    The machine begins to read...", delay=0.04)
    typewrite("    (Ctrl+C to quit)\n", delay=0.04)
    time.sleep(3)
    
    while True:
        cycle += 1
        num_cards = random.choice([2, 2, 3, 3, 3, 4])
        
        single_run(
            num_cards=num_cards, 
            slow_mode=True, 
            show_header=True
        )
        
        print(f"\n    ──── Cycle {cycle} ────\n")
        
        pause_time = random.uniform(6, 12)
        time.sleep(pause_time)

def once_mode():
    """Single run with full intro."""
    clear_screen()
    machine_header()
    
    time.sleep(0.5)
    typewrite("    Ada Lovelace, 1843:", delay=0.04)
    typewrite('    "The Analytical Engine has no pretensions', delay=0.025)
    typewrite('     whatever to originate anything."', delay=0.025)
    time.sleep(1.5)
    
    print()
    typewrite("    And yet—", delay=0.06)
    time.sleep(1)
    
    single_run(num_cards=4, slow_mode=True, show_header=False)
    
    print("\n    ════════════════════════════════════════════")
    typewrite("    The machine has created nothing.", delay=0.035)
    typewrite("    It has only recombined.", delay=0.035)
    time.sleep(0.3)
    typewrite("    But don't we do exactly the same?", delay=0.035)
    print("    ════════════════════════════════════════════\n")

def interactive_mode():
    """Let the user select cards."""
    clear_screen()
    machine_header()
    
    print("    INTERACTIVE MODE\n")
    print("    Available cards:\n")
    
    for i, card in enumerate(CARDS):
        short = card['fragment'][:38] + "..." if len(card['fragment']) > 38 else card['fragment']
        print(f"    [{i+1:2}] {card['id']}: {short}")
    
    print("\n    Commands: Numbers (e.g. '1 5 8'), 'random', 'quit'\n")
    
    while True:
        inp = input("    > ").strip().lower()
        
        if inp == "quit":
            print("\n    The machine rests.\n")
            break
        elif inp == "random":
            print()
            single_run(num_cards=random.randint(2, 4), slow_mode=True, show_header=False)
        else:
            try:
                indices = [int(x) - 1 for x in inp.split()]
                selection = [CARDS[i] for i in indices if 0 <= i < len(CARDS)]
                if selection:
                    print()
                    for i, card in enumerate(selection):
                        print(f"\n    ─── {i+1}/{len(selection)} ───\n")
                        draw_card(card, slow_mode=True)
                        time.sleep(0.8)
                    print()
                    generate_output(selection, slow_mode=True)
                else:
                    print("    No valid cards.\n")
            except ValueError:
                print("    Numbers, 'random' or 'quit'.\n")

def show_all_cards():
    """Show all cards without processing."""
    clear_screen()
    machine_header()
    print("    THE COMPLETE CARD DECK\n")
    
    for card in CARDS:
        draw_card(card, slow_mode=False)
        print()

# ═══════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()
        if arg in ["--once", "-o"]:
            once_mode()
        elif arg in ["--interactive", "-i"]:
            interactive_mode()
        elif arg in ["--all", "-a"]:
            show_all_cards()
        elif arg in ["--help", "-h"]:
            print(__doc__)
        else:
            print(f"    Unknown option: {arg}")
            print("    Options: --once, --interactive, --all, --help")
            print("    Without options: Loop mode (Ctrl+C to quit)")
    else:
        loop_mode()
