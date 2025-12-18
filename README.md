# Ada Lovelace and the Thinking of Machines

> *"The Analytical Engine has no pretensions whatever to originate anything."*  
> — Ada Lovelace, 1843

A lecture and interactive code performance exploring the origins of artificial intelligence, the nature of machine thinking, and the recursive loops between human and computational cognition.

Presented at **Reading Artist's Books**, 2025.

---

## About

This project accompanies a lecture that traces a thread from Ada Lovelace's 1843 annotations on Babbage's Analytical Engine, through Alan Turing's response to "Lady Lovelace's Objection," to contemporary perspectives from Zen Buddhism, systems theory, neuroscience, and enactivism.

The central question: If machines cannot originate anything—if they only do what we command—does the same apply to us?

The lecture includes two live code performances:
- **The Punch Card Book** — A machine that reads itself, drawing fragments from Ada, Turing, Mumon, Nāgārjuna, Luhmann, Friston, and Varela
- **The Code That Writes Itself** — The source code appearing on screen character by character, revealing its own construction

Both programs were developed in conversation with Claude (Anthropic), making the human-machine collaboration itself part of the work.

---

## Contents

```
├── lectures/
│   ├── ada_lovelace_vortrag.md         # German lecture text
│   └── ada_lovelace_lecture_en.md      # English lecture text
│
├── programs/
│   ├── punch_card_book.py              # Pygame: The Punch Card Book
│   ├── code_writes_itself.py           # Pygame: Code writing itself
│   ├── punch_card_book_terminal.py     # Terminal version (English)
│   ├── lochkarten_buch.py              # Terminal version (German)
│   └── code_schreibt_sich.py           # Terminal: Code writing itself
│
├── LICENSE
└── README.md
```

---

## Installation

### Requirements

- Python 3.8+
- pygame (for windowed applications)

```bash
pip install pygame
```

### Running the Programs

**Pygame versions (recommended for presentations):**

```bash
# The Punch Card Book
python programs/punch_card_book.py --fullscreen --fontsize 36

# The Code That Writes Itself
python programs/code_writes_itself.py --fullscreen --fontsize 18
```

**Terminal versions (no dependencies):**

```bash
# English
python programs/punch_card_book_terminal.py

# German
python programs/lochkarten_buch.py
```

---

## Controls

### The Punch Card Book

| Key | Action |
|-----|--------|
| `+` / `-` | Adjust font size |
| `SPACE` | Pause / Resume |
| `N` | Next card |
| `F` | Toggle fullscreen |
| `Q` / `ESC` | Quit |

### The Code That Writes Itself

| Key | Action |
|-----|--------|
| `+` / `-` | Adjust font size |
| `1-5` | Speed presets |
| `SPACE` | Pause / Resume |
| `↑` / `↓` | Scroll (when paused) |
| `R` | Restart |
| `F` | Toggle fullscreen |
| `Q` / `ESC` | Quit |

---

## Presentation Setup

For the full lecture experience, run both programs on separate screens:

```bash
# Screen 1 (left): The code revealing itself
python programs/code_writes_itself.py --fullscreen --fontsize 18

# Screen 2 (right): The machine reading itself  
python programs/punch_card_book.py --fullscreen --fontsize 36
```

---

## The Fragments

The Punch Card Book draws from:

- **Ada Lovelace** (1843) — Notes on the Analytical Engine
- **Alan Turing** (1950) — Computing Machinery and Intelligence
- **Mumon** (1228) — The Gateless Gate (Mumonkan)
- **Dōgen** (1233) — Shōbōgenzō
- **Nāgārjuna** (~150 CE) — Mūlamadhyamakakārikā
- **Heart Sutra** — Prajñāpāramitā
- **Niklas Luhmann** (1984) — Social Systems
- **G. Spencer-Brown** (1969) — Laws of Form
- **Gregory Bateson** (1972) — Steps to an Ecology of Mind
- **Heinz von Foerster** (1973) — On Constructing a Reality
- **Karl Friston** (2010) — The Free-Energy Principle
- **Francisco Varela** (1991) — The Embodied Mind

---

## License

This work is released under the [MIT License](LICENSE).

The lecture texts and code are free to use, modify, and share.

---

## Author

**Jonathan Harth**  
Sociologist, University of Witten/Herdecke  
Research: Sociology of Digitalization, Western Buddhism, Human-Machine Interaction

- Website: [jonathanharth.de](https://jonathanharth.de)
- GitHub: [@jonathanharth](https://github.com/jonathanharth)

---

## Acknowledgments

This lecture and its accompanying code were developed in conversation with Claude (Anthropic). The recursive nature of this collaboration—a human and a machine discussing whether machines can think, producing texts and programs that reflect on their own production—is itself part of the work.

*The machine has created nothing. It has only recombined.*  
*But don't we do exactly the same?*
