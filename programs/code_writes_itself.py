#!/usr/bin/env python3
"""
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║        THE CODE THAT WRITES ITSELF                                ║
║        A Machine Revealing Its Own Blueprint                      ║
║                                                                   ║
║        Pygame version with syntax highlighting                    ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝

For the lecture: Display alongside the Punch Card Book
Left screen: This code writing itself
Right screen: The machine executing the code

Controls:
    +/=     Increase font size
    -       Decrease font size
    SPACE   Pause/Resume
    R       Restart from beginning
    F       Toggle fullscreen
    UP/DOWN Scroll manually (when paused)
    1-5     Speed presets (1=slow, 5=fast)
    Q/ESC   Quit

Requirements:
    pip install pygame

Usage:
    python code_writes_itself.py
    python code_writes_itself.py --fullscreen
    python code_writes_itself.py --fontsize 20
    python code_writes_itself.py punch_card_book.py
"""

import pygame
import sys
import os
import time

# ═══════════════════════════════════════════════════════════════════
# CONFIGURATION
# ═══════════════════════════════════════════════════════════════════

WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 800
WINDOW_TITLE = "The Code That Writes Itself"

# Colors (dark IDE theme)
COLOR_BG = (30, 30, 36)
COLOR_LINE_BG = (35, 35, 42)
COLOR_LINE_BG_ALT = (32, 32, 38)
COLOR_LINE_NUMBER = (90, 90, 110)
COLOR_CURSOR = (255, 200, 100)

# Syntax colors (inspired by popular dark themes)
SYNTAX = {
    "default": (212, 212, 212),
    "comment": (106, 153, 85),       # Green
    "string": (206, 145, 120),        # Orange/Brown
    "keyword": (197, 134, 192),       # Purple
    "function": (220, 220, 170),      # Yellow
    "class": (78, 201, 176),          # Teal
    "number": (181, 206, 168),        # Light green
    "operator": (212, 212, 212),      # White
    "decorator": (220, 220, 170),     # Yellow
    "builtin": (86, 156, 214),        # Blue
    "constant": (100, 150, 200),      # Light blue
    "punctuation": (150, 150, 150),   # Gray
    "docstring": (106, 153, 85),      # Green (like comment)
    "important": (255, 200, 100),     # Highlight
    "separator": (70, 70, 85),        # Dim for ═══ lines
}

# Python keywords
KEYWORDS = {
    'def', 'class', 'if', 'elif', 'else', 'for', 'while', 'try', 'except',
    'finally', 'with', 'as', 'import', 'from', 'return', 'yield', 'raise',
    'pass', 'break', 'continue', 'lambda', 'and', 'or', 'not', 'in', 'is',
    'None', 'True', 'False', 'global', 'nonlocal', 'assert', 'async', 'await'
}

BUILTINS = {
    'print', 'len', 'range', 'str', 'int', 'float', 'list', 'dict', 'set',
    'tuple', 'open', 'input', 'type', 'isinstance', 'hasattr', 'getattr',
    'setattr', 'min', 'max', 'sum', 'abs', 'round', 'sorted', 'enumerate',
    'zip', 'map', 'filter', 'any', 'all', 'format', 'repr', 'chr', 'ord'
}

# Font settings
DEFAULT_FONT_SIZE = 16
MIN_FONT_SIZE = 10
MAX_FONT_SIZE = 32
FONT_SIZE_STEP = 2

# Timing
DEFAULT_CHARS_PER_SECOND = 60
SPEED_PRESETS = {
    1: 20,   # Slow
    2: 40,   # Medium-slow
    3: 60,   # Normal
    4: 120,  # Fast
    5: 250,  # Very fast
}

# Default file to display
DEFAULT_FILE = "punch_card_book.py"

# ═══════════════════════════════════════════════════════════════════
# SYNTAX HIGHLIGHTING
# ═══════════════════════════════════════════════════════════════════

class Token:
    """A colored piece of text."""
    def __init__(self, text, color):
        self.text = text
        self.color = color

def tokenize_line(line, in_docstring=False):
    """
    Simple tokenizer for Python syntax highlighting.
    Returns list of Token objects and updated docstring state.
    """
    tokens = []
    
    if not line:
        return tokens, in_docstring
    
    # Check for separator lines (═══)
    if '═══' in line or '───' in line or '╔' in line or '╚' in line or '║' in line:
        return [Token(line, SYNTAX["separator"])], in_docstring
    
    # Handle docstrings
    if '"""' in line or "'''" in line:
        # Count quotes to determine state change
        triple_double = line.count('"""')
        triple_single = line.count("'''")
        
        if in_docstring:
            # We're ending a docstring
            tokens.append(Token(line, SYNTAX["docstring"]))
            if triple_double % 2 == 1 or triple_single % 2 == 1:
                in_docstring = False
            return tokens, in_docstring
        else:
            # Starting or single-line docstring
            tokens.append(Token(line, SYNTAX["docstring"]))
            # If odd number of triple quotes, we're entering a docstring
            if (triple_double == 1 or triple_single == 1):
                in_docstring = True
            return tokens, in_docstring
    
    if in_docstring:
        return [Token(line, SYNTAX["docstring"])], in_docstring
    
    # Regular line parsing
    i = 0
    while i < len(line):
        char = line[i]
        
        # Whitespace
        if char in ' \t':
            j = i
            while j < len(line) and line[j] in ' \t':
                j += 1
            tokens.append(Token(line[i:j], SYNTAX["default"]))
            i = j
            continue
        
        # Comment
        if char == '#':
            tokens.append(Token(line[i:], SYNTAX["comment"]))
            break
        
        # String
        if char in '"\'':
            quote = char
            j = i + 1
            while j < len(line):
                if line[j] == '\\' and j + 1 < len(line):
                    j += 2
                elif line[j] == quote:
                    j += 1
                    break
                else:
                    j += 1
            tokens.append(Token(line[i:j], SYNTAX["string"]))
            i = j
            continue
        
        # Number
        if char.isdigit() or (char == '.' and i + 1 < len(line) and line[i+1].isdigit()):
            j = i
            while j < len(line) and (line[j].isdigit() or line[j] in '.eExX_'):
                j += 1
            tokens.append(Token(line[i:j], SYNTAX["number"]))
            i = j
            continue
        
        # Identifier or keyword
        if char.isalpha() or char == '_':
            j = i
            while j < len(line) and (line[j].isalnum() or line[j] == '_'):
                j += 1
            word = line[i:j]
            
            # Check if it's followed by '(' - then it's a function call
            rest = line[j:].lstrip()
            
            if word in KEYWORDS:
                tokens.append(Token(word, SYNTAX["keyword"]))
            elif word in BUILTINS:
                tokens.append(Token(word, SYNTAX["builtin"]))
            elif word.isupper() and len(word) > 1:
                tokens.append(Token(word, SYNTAX["constant"]))
            elif rest.startswith('('):
                tokens.append(Token(word, SYNTAX["function"]))
            elif word == 'self':
                tokens.append(Token(word, SYNTAX["keyword"]))
            else:
                tokens.append(Token(word, SYNTAX["default"]))
            i = j
            continue
        
        # Decorator
        if char == '@':
            j = i + 1
            while j < len(line) and (line[j].isalnum() or line[j] == '_'):
                j += 1
            tokens.append(Token(line[i:j], SYNTAX["decorator"]))
            i = j
            continue
        
        # Operators and punctuation
        if char in '+-*/%=<>!&|^~':
            j = i
            while j < len(line) and line[j] in '+-*/%=<>!&|^~':
                j += 1
            tokens.append(Token(line[i:j], SYNTAX["operator"]))
            i = j
            continue
        
        # Punctuation
        if char in '()[]{}:;,.':
            tokens.append(Token(char, SYNTAX["punctuation"]))
            i += 1
            continue
        
        # Default
        tokens.append(Token(char, SYNTAX["default"]))
        i += 1
    
    return tokens, in_docstring


# ═══════════════════════════════════════════════════════════════════
# APPLICATION
# ═══════════════════════════════════════════════════════════════════

class CodeWriter:
    def __init__(self, filepath, fullscreen=False, font_size=DEFAULT_FONT_SIZE):
        pygame.init()
        pygame.display.set_caption(WINDOW_TITLE)
        
        self.fullscreen = fullscreen
        self.font_size = font_size
        self.filepath = filepath
        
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
        
        # Load code
        self.load_file(filepath)
        
        # State
        self.chars_per_second = DEFAULT_CHARS_PER_SECOND
        self.current_char = 0
        self.total_chars = sum(len(line) + 1 for line in self.lines)  # +1 for newlines
        self.scroll_offset = 0
        self.cycle_count = 0
        
        # Animation
        self.last_update = time.time()
        self.cursor_blink = True
        self.cursor_blink_time = 0
        
        # Load fonts
        self._load_fonts()
        
        # Pre-tokenize lines
        self._tokenize_all()
    
    def _load_fonts(self):
        """Load monospace fonts."""
        try:
            self.font = pygame.font.SysFont("Consolas, Monaco, Courier New, monospace", self.font_size)
        except:
            self.font = pygame.font.Font(None, self.font_size)
        
        self.line_height = self.font.get_linesize()
        self.char_width = self.font.size("M")[0]
        
        # Calculate visible lines
        self.header_height = self.line_height * 2
        self.visible_lines = (self.height - self.header_height - 40) // self.line_height
    
    def _tokenize_all(self):
        """Pre-tokenize all lines for syntax highlighting."""
        self.tokenized_lines = []
        in_docstring = False
        
        for line in self.lines:
            tokens, in_docstring = tokenize_line(line, in_docstring)
            self.tokenized_lines.append(tokens)
    
    def load_file(self, filepath):
        """Load a file to display."""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                self.lines = f.read().split('\n')
        except FileNotFoundError:
            # Try in same directory as script
            script_dir = os.path.dirname(os.path.abspath(__file__))
            alt_path = os.path.join(script_dir, filepath)
            try:
                with open(alt_path, 'r', encoding='utf-8') as f:
                    self.lines = f.read().split('\n')
            except FileNotFoundError:
                self.lines = [
                    "# File not found: " + filepath,
                    "",
                    "# Please specify a valid Python file",
                    "# Usage: python code_writes_itself.py <filename.py>",
                ]
        
        self.filename = os.path.basename(filepath)
    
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
        self._load_fonts()
    
    def restart(self):
        """Restart from the beginning."""
        self.current_char = 0
        self.scroll_offset = 0
        self.cycle_count += 1
    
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
                    self.restart()
                elif event.key == pygame.K_UP and self.paused:
                    self.scroll_offset = max(0, self.scroll_offset - 3)
                elif event.key == pygame.K_DOWN and self.paused:
                    self.scroll_offset = min(len(self.lines) - self.visible_lines, self.scroll_offset + 3)
                elif event.key in (pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5):
                    speed_key = event.key - pygame.K_0
                    self.chars_per_second = SPEED_PRESETS.get(speed_key, DEFAULT_CHARS_PER_SECOND)
            
            elif event.type == pygame.VIDEORESIZE:
                if not self.fullscreen:
                    self.width, self.height = event.w, event.h
                    self.screen = pygame.display.set_mode((self.width, self.height), pygame.RESIZABLE)
                    self._load_fonts()
    
    def update(self):
        """Update animation state."""
        current_time = time.time()
        
        # Cursor blink
        self.cursor_blink_time += current_time - self.last_update
        if self.cursor_blink_time > 0.5:
            self.cursor_blink = not self.cursor_blink
            self.cursor_blink_time = 0
        
        if not self.paused:
            # Calculate chars to add
            elapsed = current_time - self.last_update
            chars_to_add = elapsed * self.chars_per_second
            self.current_char += chars_to_add
            
            # Check for end of file
            if self.current_char >= self.total_chars:
                # Pause at end, then restart
                time.sleep(3)
                self.restart()
            
            # Auto-scroll to keep cursor visible
            current_line = self._get_current_line()
            if current_line > self.scroll_offset + self.visible_lines - 3:
                self.scroll_offset = current_line - self.visible_lines + 5
            self.scroll_offset = max(0, min(self.scroll_offset, len(self.lines) - self.visible_lines))
        
        self.last_update = current_time
    
    def _get_current_line(self):
        """Get the line number where the cursor currently is."""
        chars = 0
        for i, line in enumerate(self.lines):
            chars += len(line) + 1
            if chars > self.current_char:
                return i
        return len(self.lines) - 1
    
    def _get_visible_chars_in_line(self, line_index):
        """Get how many characters of a line should be visible."""
        chars_before = sum(len(self.lines[i]) + 1 for i in range(line_index))
        chars_in_line = int(self.current_char) - chars_before
        return max(0, min(chars_in_line, len(self.lines[line_index])))
    
    def draw_header(self):
        """Draw the header bar."""
        # Background
        pygame.draw.rect(self.screen, (25, 25, 30), (0, 0, self.width, self.header_height))
        pygame.draw.line(self.screen, (50, 50, 60), (0, self.header_height), (self.width, self.header_height))
        
        # Title
        title = f"THE CODE THAT WRITES ITSELF — {self.filename}"
        title_surface = self.font.render(title, True, (150, 150, 160))
        self.screen.blit(title_surface, (20, (self.header_height - self.line_height) // 2))
        
        # Cycle counter
        if self.cycle_count > 0:
            cycle_text = f"Cycle {self.cycle_count + 1}"
            cycle_surface = self.font.render(cycle_text, True, (100, 100, 120))
            self.screen.blit(cycle_surface, (self.width - 150, (self.header_height - self.line_height) // 2))
    
    def draw_line_numbers(self):
        """Draw the line number gutter."""
        gutter_width = self.char_width * 5
        
        # Gutter background
        pygame.draw.rect(self.screen, (25, 25, 30), (0, self.header_height, gutter_width, self.height))
        pygame.draw.line(self.screen, (50, 50, 60), (gutter_width, self.header_height), (gutter_width, self.height))
        
        return gutter_width
    
    def draw_code(self):
        """Draw the code with syntax highlighting."""
        gutter_width = self.draw_line_numbers()
        code_x = gutter_width + 10
        
        current_line = self._get_current_line()
        
        for i in range(self.visible_lines + 1):
            line_index = self.scroll_offset + i
            if line_index >= len(self.lines):
                break
            
            y = self.header_height + 10 + i * self.line_height
            
            # Line background (alternating)
            bg_color = COLOR_LINE_BG if line_index % 2 == 0 else COLOR_LINE_BG_ALT
            if line_index == current_line:
                bg_color = (45, 45, 55)  # Highlight current line
            pygame.draw.rect(self.screen, bg_color, (gutter_width, y - 2, self.width - gutter_width, self.line_height))
            
            # Line number
            line_num = str(line_index + 1)
            num_color = (120, 120, 150) if line_index == current_line else COLOR_LINE_NUMBER
            num_surface = self.font.render(line_num, True, num_color)
            num_x = gutter_width - 10 - num_surface.get_width()
            self.screen.blit(num_surface, (num_x, y))
            
            # Code content
            visible_chars = self._get_visible_chars_in_line(line_index)
            
            if visible_chars > 0 and line_index < len(self.tokenized_lines):
                x = code_x
                chars_drawn = 0
                
                for token in self.tokenized_lines[line_index]:
                    if chars_drawn >= visible_chars:
                        break
                    
                    # Calculate how much of this token to show
                    token_visible = min(len(token.text), visible_chars - chars_drawn)
                    visible_text = token.text[:token_visible]
                    
                    if visible_text:
                        text_surface = self.font.render(visible_text, True, token.color)
                        self.screen.blit(text_surface, (x, y))
                        x += text_surface.get_width()
                    
                    chars_drawn += len(token.text)
                
                # Draw cursor
                if line_index == current_line and self.cursor_blink and not self.paused:
                    cursor_x = code_x + self.font.size(self.lines[line_index][:visible_chars])[0]
                    pygame.draw.rect(self.screen, COLOR_CURSOR, (cursor_x, y, 2, self.line_height - 2))
    
    def draw_status_bar(self):
        """Draw status bar at bottom."""
        status_y = self.height - self.line_height - 10
        
        # Background
        pygame.draw.rect(self.screen, (25, 25, 30), (0, status_y - 5, self.width, self.line_height + 15))
        pygame.draw.line(self.screen, (50, 50, 60), (0, status_y - 5), (self.width, status_y - 5))
        
        # Left: font size and speed
        left_text = f"Font: {self.font_size}  Speed: {self.chars_per_second} cps  [+/-] [1-5]"
        left_surface = self.font.render(left_text, True, (100, 100, 120))
        self.screen.blit(left_surface, (20, status_y))
        
        # Center: pause status
        if self.paused:
            pause_text = "PAUSED [SPACE]"
            pause_surface = self.font.render(pause_text, True, COLOR_CURSOR)
            pause_rect = pause_surface.get_rect(center=(self.width // 2, status_y + self.line_height // 2))
            self.screen.blit(pause_surface, pause_rect)
        
        # Right: progress and controls
        progress = int((self.current_char / self.total_chars) * 100) if self.total_chars > 0 else 0
        right_text = f"{progress}%  [F]ull  [R]estart  [Q]uit"
        right_surface = self.font.render(right_text, True, (100, 100, 120))
        self.screen.blit(right_surface, (self.width - right_surface.get_width() - 20, status_y))
    
    def draw(self):
        """Main draw method."""
        self.screen.fill(COLOR_BG)
        
        self.draw_header()
        self.draw_code()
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
    filepath = DEFAULT_FILE
    
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        arg = args[i]
        if arg in ("--fontsize", "-s") and i + 1 < len(args):
            try:
                font_size = int(args[i + 1])
                font_size = max(MIN_FONT_SIZE, min(MAX_FONT_SIZE, font_size))
            except ValueError:
                pass
            i += 2
            continue
        elif arg in ("--help", "-h"):
            print(__doc__)
            return
        elif not arg.startswith("-"):
            filepath = arg
        i += 1
    
    app = CodeWriter(filepath, fullscreen=fullscreen, font_size=font_size)
    app.run()


if __name__ == "__main__":
    main()
