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

A visual presentation application for the lecture
"Ada Lovelace and the Thinking of Machines"

Controls:
    +/=     Increase font size
    -       Decrease font size
    SPACE   Pause/Resume
    R       Restart current cycle
    N       Next card immediately
    F       Toggle fullscreen
    Q/ESC   Quit

Requirements:
    pip install pygame

Usage:
    python punch_card_book.py
    python punch_card_book.py --fullscreen
    python punch_card_book.py --fontsize 32
"""

import pygame
import random
import sys
import time

# ═══════════════════════════════════════════════════════════════════
# CONFIGURATION
# ═══════════════════════════════════════════════════════════════════

# Window settings
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 800
WINDOW_TITLE = "The Punch Card Book — A Machine That Reads Itself"

# Colors (dark theme for presentation)
COLOR_BG = (15, 15, 20)
COLOR_CARD_BG = (25, 25, 35)
COLOR_CARD_BORDER = (60, 60, 80)
COLOR_TEXT = (220, 220, 220)
COLOR_TEXT_DIM = (120, 120, 140)
COLOR_ACCENT = (180, 160, 120)
COLOR_HOLE_FILLED = (200, 180, 140)
COLOR_HOLE_EMPTY = (40, 40, 50)
COLOR_HIGHLIGHT = (255, 220, 150)

# Timing (in milliseconds)
CARD_DISPLAY_TIME = 6000
PROCESSING_TIME = 2000
OUTPUT_DISPLAY_TIME = 8000
PAUSE_BETWEEN_CYCLES = 4000

# Font settings
DEFAULT_FONT_SIZE = 24
MIN_FONT_SIZE = 14
MAX_FONT_SIZE = 48
FONT_SIZE_STEP = 2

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
# APPLICATION
# ═══════════════════════════════════════════════════════════════════

class PunchCardBook:
    def __init__(self, fullscreen=False, font_size=DEFAULT_FONT_SIZE):
        pygame.init()
        pygame.display.set_caption(WINDOW_TITLE)
        
        self.fullscreen = fullscreen
        self.font_size = font_size
        
        if fullscreen:
            self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
            self.width, self.height = self.screen.get_size()
        else:
            self.width = WINDOW_WIDTH
            self.height = WINDOW_HEIGHT
            self.screen = pygame.display.set_mode((self.width, self.height), pygame.RESIZABLE)
        
        self.clock = pygame.time.Clock()
        self.running = True
        self.paused = False
        
        # State
        self.state = "intro"  # intro, card, processing, output, pause
        self.state_start_time = pygame.time.get_ticks()
        self.cycle_count = 0
        
        # Current cycle data
        self.selected_cards = []
        self.current_card_index = 0
        self.output_form = None
        self.output_lines = []
        
        # Animation
        self.fade_alpha = 0
        self.typing_progress = 0
        
        # Load fonts
        self._load_fonts()
    
    def _load_fonts(self):
        """Load fonts with current size."""
        try:
            # Try to use a monospace font
            self.font_mono = pygame.font.SysFont("Consolas, Monaco, monospace", self.font_size)
            self.font_mono_large = pygame.font.SysFont("Consolas, Monaco, monospace", int(self.font_size * 1.3))
            self.font_mono_small = pygame.font.SysFont("Consolas, Monaco, monospace", int(self.font_size * 0.8))
            self.font_title = pygame.font.SysFont("Georgia, serif", int(self.font_size * 1.5))
        except:
            self.font_mono = pygame.font.Font(None, self.font_size)
            self.font_mono_large = pygame.font.Font(None, int(self.font_size * 1.3))
            self.font_mono_small = pygame.font.Font(None, int(self.font_size * 0.8))
            self.font_title = pygame.font.Font(None, int(self.font_size * 1.5))
    
    def adjust_font_size(self, delta):
        """Adjust font size within bounds."""
        new_size = self.font_size + delta
        if MIN_FONT_SIZE <= new_size <= MAX_FONT_SIZE:
            self.font_size = new_size
            self._load_fonts()
    
    def toggle_fullscreen(self):
        """Toggle fullscreen mode."""
        self.fullscreen = not self.fullscreen
        if self.fullscreen:
            self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
            self.width, self.height = self.screen.get_size()
        else:
            self.width = WINDOW_WIDTH
            self.height = WINDOW_HEIGHT
            self.screen = pygame.display.set_mode((self.width, self.height), pygame.RESIZABLE)
    
    def start_cycle(self):
        """Start a new reading cycle."""
        self.cycle_count += 1
        num_cards = random.choice([2, 2, 3, 3, 3, 4])
        self.selected_cards = random.sample(CARDS, num_cards)
        self.current_card_index = 0
        self.state = "card"
        self.state_start_time = pygame.time.get_ticks()
        self.fade_alpha = 0
    
    def next_state(self):
        """Transition to the next state."""
        if self.state == "intro":
            self.start_cycle()
        
        elif self.state == "card":
            self.current_card_index += 1
            if self.current_card_index >= len(self.selected_cards):
                self.state = "processing"
            self.state_start_time = pygame.time.get_ticks()
            self.fade_alpha = 0
        
        elif self.state == "processing":
            self.generate_output()
            self.state = "output"
            self.state_start_time = pygame.time.get_ticks()
            self.typing_progress = 0
        
        elif self.state == "output":
            self.state = "pause"
            self.state_start_time = pygame.time.get_ticks()
        
        elif self.state == "pause":
            self.start_cycle()
    
    def generate_output(self):
        """Generate poetic output from selected cards."""
        fragments = [c["fragment"] for c in self.selected_cards]
        self.output_form = random.choice(["echo", "question", "silence", "doubling", "negation", "trace"])
        
        self.output_lines = []
        
        if self.output_form == "echo":
            for frag in fragments[:2]:
                words = frag.split()
                if len(words) > 5:
                    self.output_lines.append("..." + " ".join(words[-4:]))
                else:
                    self.output_lines.append(frag)
            self.output_lines.append("")
            self.output_lines.append("(Echo)")
        
        elif self.output_form == "question":
            self.output_lines.append(fragments[0])
            self.output_lines.append("")
            self.output_lines.append("But—")
            self.output_lines.append("who asks?")
        
        elif self.output_form == "silence":
            self.output_lines.append(fragments[0])
            self.output_lines.append("")
            self.output_lines.append("·")
            self.output_lines.append("·")
            self.output_lines.append("·")
        
        elif self.output_form == "doubling":
            self.output_lines.append(fragments[0])
            self.output_lines.append("")
            self.output_lines.append("Thus:")
            self.output_lines.append(fragments[0])
        
        elif self.output_form == "negation":
            self.output_lines.append(f"Not: {fragments[0]}")
            self.output_lines.append("")
            self.output_lines.append("Not: Not.")
            self.output_lines.append("")
            self.output_lines.append("(Neither nor.)")
        
        elif self.output_form == "trace":
            for frag in fragments:
                first_word = frag.split()[0] if frag.split() else "·"
                self.output_lines.append(first_word)
            self.output_lines.append("")
            self.output_lines.append("(Trace)")
    
    def handle_events(self):
        """Handle pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_q, pygame.K_ESCAPE):
                    self.running = False
                elif event.key == pygame.K_SPACE:
                    self.paused = not self.paused
                elif event.key in (pygame.K_PLUS, pygame.K_EQUALS, pygame.K_KP_PLUS):
                    self.adjust_font_size(FONT_SIZE_STEP)
                elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    self.adjust_font_size(-FONT_SIZE_STEP)
                elif event.key == pygame.K_f:
                    self.toggle_fullscreen()
                elif event.key == pygame.K_r:
                    self.state = "intro"
                    self.state_start_time = pygame.time.get_ticks()
                elif event.key == pygame.K_n:
                    self.next_state()
            
            elif event.type == pygame.VIDEORESIZE:
                if not self.fullscreen:
                    self.width, self.height = event.w, event.h
                    self.screen = pygame.display.set_mode((self.width, self.height), pygame.RESIZABLE)
    
    def update(self):
        """Update state based on timing."""
        if self.paused:
            return
        
        current_time = pygame.time.get_ticks()
        elapsed = current_time - self.state_start_time
        
        # Update fade animation
        self.fade_alpha = min(255, elapsed // 2)
        
        # State transitions based on timing
        if self.state == "intro":
            if elapsed > 4000:
                self.next_state()
        
        elif self.state == "card":
            if elapsed > CARD_DISPLAY_TIME:
                self.next_state()
        
        elif self.state == "processing":
            if elapsed > PROCESSING_TIME:
                self.next_state()
        
        elif self.state == "output":
            # Typing animation
            total_chars = sum(len(line) for line in self.output_lines)
            self.typing_progress = min(1.0, elapsed / (OUTPUT_DISPLAY_TIME * 0.6))
            
            if elapsed > OUTPUT_DISPLAY_TIME:
                self.next_state()
        
        elif self.state == "pause":
            if elapsed > PAUSE_BETWEEN_CYCLES:
                self.next_state()
    
    def draw_centered_text(self, text, y, font=None, color=None, alpha=255):
        """Draw centered text at given y position."""
        if font is None:
            font = self.font_mono
        if color is None:
            color = COLOR_TEXT
        
        surface = font.render(text, True, color)
        if alpha < 255:
            surface.set_alpha(alpha)
        rect = surface.get_rect(center=(self.width // 2, y))
        self.screen.blit(surface, rect)
    
    def draw_card(self, card, y_offset=0):
        """Draw a punch card."""
        # Card dimensions based on font size
        card_width = min(self.width - 80, self.font_size * 40)
        card_height = self.font_size * 8
        card_x = (self.width - card_width) // 2
        card_y = (self.height - card_height) // 2 + y_offset
        
        # Card background
        pygame.draw.rect(self.screen, COLOR_CARD_BG, 
                        (card_x, card_y, card_width, card_height),
                        border_radius=8)
        pygame.draw.rect(self.screen, COLOR_CARD_BORDER, 
                        (card_x, card_y, card_width, card_height),
                        width=2, border_radius=8)
        
        # Card ID
        id_surface = self.font_mono_small.render(card["id"], True, COLOR_TEXT_DIM)
        self.screen.blit(id_surface, (card_x + 20, card_y + 15))
        
        # Punch holes
        holes = card["holes"]
        extended_holes = (holes * 10)[:40]
        hole_y = card_y + self.font_size * 2
        hole_start_x = card_x + 20
        hole_spacing = (card_width - 40) // len(extended_holes)
        hole_radius = max(4, self.font_size // 6)
        
        for i, hole in enumerate(extended_holes):
            hole_x = hole_start_x + i * hole_spacing + hole_spacing // 2
            color = COLOR_HOLE_FILLED if hole == "●" else COLOR_HOLE_EMPTY
            pygame.draw.circle(self.screen, color, (hole_x, hole_y), hole_radius)
        
        # Fragment text (word wrap)
        fragment = card["fragment"]
        max_chars = (card_width - 40) // (self.font_size * 0.6)
        
        words = fragment.split()
        lines = []
        current_line = ""
        for word in words:
            test_line = current_line + (" " if current_line else "") + word
            if len(test_line) <= max_chars:
                current_line = test_line
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
        if current_line:
            lines.append(current_line)
        
        text_y = card_y + self.font_size * 3.2
        for line in lines:
            text_surface = self.font_mono.render(line, True, COLOR_TEXT)
            text_surface.set_alpha(self.fade_alpha)
            self.screen.blit(text_surface, (card_x + 20, text_y))
            text_y += self.font_size * 1.2
        
        # Source
        source = card["source"]
        year = f", {card['year']}" if card["year"] else ""
        source_text = f"[{source}{year}]"
        source_surface = self.font_mono_small.render(source_text, True, COLOR_ACCENT)
        self.screen.blit(source_surface, (card_x + 20, card_y + card_height - self.font_size * 1.5))
    
    def draw_intro(self):
        """Draw intro screen."""
        self.draw_centered_text("THE PUNCH CARD BOOK", 
                               self.height // 2 - self.font_size * 3,
                               self.font_title, COLOR_ACCENT, self.fade_alpha)
        
        self.draw_centered_text("A Machine That Reads Itself",
                               self.height // 2 - self.font_size,
                               self.font_mono, COLOR_TEXT_DIM, self.fade_alpha)
        
        self.draw_centered_text('"The Analytical Engine has no pretensions',
                               self.height // 2 + self.font_size * 2,
                               self.font_mono_small, COLOR_TEXT_DIM, self.fade_alpha)
        self.draw_centered_text('whatever to originate anything."',
                               self.height // 2 + self.font_size * 3,
                               self.font_mono_small, COLOR_TEXT_DIM, self.fade_alpha)
        self.draw_centered_text("— Ada Lovelace, 1843",
                               self.height // 2 + self.font_size * 4.5,
                               self.font_mono_small, COLOR_ACCENT, self.fade_alpha)
    
    def draw_processing(self):
        """Draw processing animation."""
        elapsed = pygame.time.get_ticks() - self.state_start_time
        dots = "·" * (1 + (elapsed // 400) % 4)
        
        self.draw_centered_text("The machine processes" + dots,
                               self.height // 2,
                               self.font_mono, COLOR_TEXT_DIM)
    
    def draw_output(self):
        """Draw output text with typing animation."""
        # Calculate how many characters to show
        total_chars = sum(len(line) for line in self.output_lines)
        chars_to_show = int(total_chars * self.typing_progress)
        
        # Header
        self.draw_centered_text("─── OUTPUT ───",
                               self.height // 3,
                               self.font_mono_small, COLOR_TEXT_DIM)
        
        # Draw lines with typing effect
        y = self.height // 3 + self.font_size * 2
        chars_shown = 0
        
        for line in self.output_lines:
            if chars_shown >= chars_to_show:
                break
            
            remaining = chars_to_show - chars_shown
            visible_text = line[:remaining]
            
            if visible_text:
                text_surface = self.font_mono.render(visible_text, True, COLOR_TEXT)
                rect = text_surface.get_rect(center=(self.width // 2, y))
                self.screen.blit(text_surface, rect)
            
            chars_shown += len(line)
            y += self.font_size * 1.5
    
    def draw_pause(self):
        """Draw pause between cycles."""
        self.draw_centered_text(f"─── Cycle {self.cycle_count} complete ───",
                               self.height // 2,
                               self.font_mono_small, COLOR_TEXT_DIM)
    
    def draw_status_bar(self):
        """Draw status bar with controls info."""
        status_y = self.height - self.font_size * 1.5
        
        # Left: font size
        font_text = f"Font: {self.font_size}  [+/-]"
        font_surface = self.font_mono_small.render(font_text, True, COLOR_TEXT_DIM)
        self.screen.blit(font_surface, (20, status_y))
        
        # Center: pause status
        if self.paused:
            pause_text = "PAUSED [SPACE]"
            pause_surface = self.font_mono_small.render(pause_text, True, COLOR_HIGHLIGHT)
            pause_rect = pause_surface.get_rect(center=(self.width // 2, status_y + self.font_size // 2))
            self.screen.blit(pause_surface, pause_rect)
        
        # Right: controls hint
        controls = "[F]ullscreen  [N]ext  [Q]uit"
        controls_surface = self.font_mono_small.render(controls, True, COLOR_TEXT_DIM)
        self.screen.blit(controls_surface, (self.width - controls_surface.get_width() - 20, status_y))
        
        # Card counter (during card display)
        if self.state == "card" and self.selected_cards:
            counter = f"Card {self.current_card_index + 1}/{len(self.selected_cards)}"
            counter_surface = self.font_mono_small.render(counter, True, COLOR_ACCENT)
            self.screen.blit(counter_surface, (20, 20))
    
    def draw(self):
        """Main draw method."""
        self.screen.fill(COLOR_BG)
        
        if self.state == "intro":
            self.draw_intro()
        
        elif self.state == "card":
            if self.current_card_index < len(self.selected_cards):
                self.draw_card(self.selected_cards[self.current_card_index])
        
        elif self.state == "processing":
            self.draw_processing()
        
        elif self.state == "output":
            self.draw_output()
        
        elif self.state == "pause":
            self.draw_pause()
        
        self.draw_status_bar()
        
        pygame.display.flip()
    
    def run(self):
        """Main loop."""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)
        
        pygame.quit()


# ═══════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════

def main():
    fullscreen = "--fullscreen" in sys.argv or "-f" in sys.argv
    
    font_size = DEFAULT_FONT_SIZE
    for i, arg in enumerate(sys.argv):
        if arg in ("--fontsize", "-s") and i + 1 < len(sys.argv):
            try:
                font_size = int(sys.argv[i + 1])
                font_size = max(MIN_FONT_SIZE, min(MAX_FONT_SIZE, font_size))
            except ValueError:
                pass
    
    if "--help" in sys.argv or "-h" in sys.argv:
        print(__doc__)
        return
    
    app = PunchCardBook(fullscreen=fullscreen, font_size=font_size)
    app.run()


if __name__ == "__main__":
    main()
