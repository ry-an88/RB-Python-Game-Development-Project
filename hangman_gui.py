"""
Hangman GUI — A graphical version of the Hangman game built with Tkinter.

Run with:  python hangman_gui.py
"""

import random
import tkinter as tk
from tkinter import messagebox


# --- Global Statistics Counters ---
total_games = 0
wins = 0
losses = 0

# Word bank
WORD_LIST = ("apple", "apricot", "banana", "blackberry", "blueberry", "cantaloupe",
             "cherry", "coconut", "cranberry", "date", "elderberry", "fig",
             "grape", "grapefruit", "honeydew", "kiwi", "lemon", "mango",
             "orange", "papaya", "pineapple", "pomegranate", "raspberry",
             "strawberry", "watermelon")

# --- Colour Palette ---
BG_COLOUR = "#1a1a2e"
FRAME_BG = "#16213e"
ACCENT = "#0f3460"
TEXT_COLOUR = "#e0e0e0"
TITLE_COLOUR = "#e94560"
CORRECT_COLOUR = "#2ec4b6"
WRONG_COLOUR = "#e94560"
CANVAS_LINE = "#e0e0e0"
BTN_TEXT = "#e0e0e0"
BTN_DISABLED = "#555555"


def get_word():
    """Selects a random word from the word list, returned in uppercase."""
    return random.choice(WORD_LIST).upper()


def draw_hangman(canvas, tries):
    """
    Draws the hangman figure on the Canvas based on how many tries are left.

    Parameters:
        canvas: The tk.Canvas widget to draw on.
        tries (int): Number of incorrect guesses remaining (0 to 6).
    """
    canvas.delete("all")

    # Gallows — always visible
    canvas.create_line(30, 230, 170, 230, fill=CANVAS_LINE, width=3)   # Base
    canvas.create_line(60, 230, 60, 30, fill=CANVAS_LINE, width=3)     # Pole
    canvas.create_line(60, 30, 160, 30, fill=CANVAS_LINE, width=3)     # Beam
    canvas.create_line(160, 30, 160, 60, fill=CANVAS_LINE, width=3)    # Rope

    # Body parts — each appears as tries decrease
    if tries <= 5:
        canvas.create_oval(140, 60, 180, 100, outline=CANVAS_LINE, width=3)     # Head
    if tries <= 4:
        canvas.create_line(160, 100, 160, 160, fill=CANVAS_LINE, width=3)       # Body
    if tries <= 3:
        canvas.create_line(160, 120, 130, 150, fill=CANVAS_LINE, width=3)       # Left arm
    if tries <= 2:
        canvas.create_line(160, 120, 190, 150, fill=CANVAS_LINE, width=3)       # Right arm
    if tries <= 1:
        canvas.create_line(160, 160, 130, 200, fill=CANVAS_LINE, width=3)       # Left leg
    if tries == 0:
        canvas.create_line(160, 160, 190, 200, fill=CANVAS_LINE, width=3)       # Right leg


class HangmanGame:
    """
    Main class for the Hangman GUI application.

    Creates the window, sets up all widgets, and manages the game logic.
    """

    def __init__(self, root):
        """
        Sets up the game window and all its widgets.

        Parameters:
            root: The tk.Tk() root window.
        """
        self.root = root
        self.root.title("Hangman")
        self.root.configure(bg=BG_COLOUR)
        self.root.resizable(False, False)

        # Game state
        self.word = ""
        self.word_completion = ""
        self.guessed_letters = []
        self.tries = 6
        self.letter_buttons = {}

        # StringVars — linked to Labels so they auto-update the display
        self.word_var = tk.StringVar()
        self.message_var = tk.StringVar()
        self.stats_var = tk.StringVar()

        # Build the UI
        self._create_title()
        self._create_canvas()
        self._create_word_display()
        self._create_message_display()
        self._create_keyboard()
        self._create_bottom_bar()

        self.new_game()

    # --- UI Setup Methods ---

    def _create_title(self):
        """Creates the title label at the top of the window."""
        title_label = tk.Label(
            self.root,
            text="HANGMAN",
            font=("Helvetica", 28, "bold"),
            fg=TITLE_COLOUR,
            bg=BG_COLOUR
        )
        title_label.pack(pady=(20, 5))

    def _create_canvas(self):
        """Creates the Canvas widget where the hangman figure is drawn."""
        self.canvas = tk.Canvas(
            self.root,
            width=220,
            height=250,
            bg=FRAME_BG,
            highlightthickness=0
        )
        self.canvas.pack(pady=10)

    def _create_word_display(self):
        """Creates the label that shows the blanked-out word."""
        word_label = tk.Label(
            self.root,
            textvariable=self.word_var,
            font=("Courier", 26, "bold"),
            fg=TEXT_COLOUR,
            bg=BG_COLOUR
        )
        word_label.pack(pady=(10, 5))

    def _create_message_display(self):
        """Creates the label for feedback messages."""
        self.message_label = tk.Label(
            self.root,
            textvariable=self.message_var,
            font=("Helvetica", 12),
            fg=CORRECT_COLOUR,
            bg=BG_COLOUR,
            height=2
        )
        self.message_label.pack(pady=(0, 10))

    def _create_keyboard(self):
        """Creates A-Z letter buttons arranged in three rows."""
        rows = [
            "ABCDEFGHIJ",
            "KLMNOPQRST",
            "UVWXYZ"
        ]

        keyboard_frame = tk.Frame(self.root, bg=BG_COLOUR)
        keyboard_frame.pack(pady=5)

        for row_index, row_letters in enumerate(rows):
            row_frame = tk.Frame(keyboard_frame, bg=BG_COLOUR)
            row_frame.pack()

            for col_index, letter in enumerate(row_letters):
                btn = tk.Button(
                    row_frame,
                    text=letter,
                    font=("Helvetica", 11, "bold"),
                    width=3,
                    height=1,
                    fg=BTN_TEXT,
                    bg=ACCENT,
                    activebackground=CORRECT_COLOUR,
                    activeforeground=BG_COLOUR,
                    relief="flat",
                    cursor="hand2",
                    # lambda with default arg to capture current letter value
                    command=lambda l=letter: self.guess_letter(l)
                )
                btn.grid(row=0, column=col_index, padx=3, pady=3)
                self.letter_buttons[letter] = btn

    def _create_bottom_bar(self):
        """Creates the stats display and New Game button."""
        bottom_frame = tk.Frame(self.root, bg=FRAME_BG)
        bottom_frame.pack(fill="x", pady=(15, 0), ipady=10)

        stats_label = tk.Label(
            bottom_frame,
            textvariable=self.stats_var,
            font=("Helvetica", 11),
            fg=TEXT_COLOUR,
            bg=FRAME_BG
        )
        stats_label.pack(pady=(5, 5))

        new_game_btn = tk.Button(
            bottom_frame,
            text="New Game",
            font=("Helvetica", 11, "bold"),
            fg=BG_COLOUR,
            bg=CORRECT_COLOUR,
            activebackground="#28b5a8",
            activeforeground=BG_COLOUR,
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=5,
            command=self.new_game
        )
        new_game_btn.pack(pady=(0, 5))

    # --- Game Logic Methods ---

    def new_game(self):
        """Resets everything for a fresh round."""
        self.word = get_word()
        self.word_completion = "_" * len(self.word)
        self.guessed_letters = []
        self.tries = 6

        self.update_word_display()
        self.update_hangman()
        self.message_var.set("You get 6 tries. Good luck!")
        self.message_label.config(fg=CORRECT_COLOUR)
        self.update_stats()

        # Re-enable all letter buttons
        for letter, btn in self.letter_buttons.items():
            btn.config(state="normal", bg=ACCENT, fg=BTN_TEXT)

    def guess_letter(self, letter):
        """
        Handles a letter guess — checks if it's in the word, updates the
        display, disables the button, and checks for game over.

        Parameters:
            letter (str): The letter that was guessed (uppercase).
        """
        if letter in self.guessed_letters:
            return

        self.guessed_letters.append(letter)

        if letter in self.word:
            # Correct — reveal the letter in all matching positions
            word_as_list = list(self.word_completion)
            indices = [i for i, char in enumerate(self.word) if char == letter]
            for index in indices:
                word_as_list[index] = letter
            self.word_completion = "".join(word_as_list)

            self.update_word_display()
            self.message_var.set(f"Nice! '{letter}' is in the word.")
            self.message_label.config(fg=CORRECT_COLOUR)

            self.letter_buttons[letter].config(
                state="disabled", bg=CORRECT_COLOUR,
                fg=BG_COLOUR, disabledforeground=BG_COLOUR
            )
        else:
            # Wrong — lose a try and update the drawing
            self.tries -= 1
            self.update_hangman()
            self.message_var.set(f"'{letter}' is not in the word. {self.tries} tries left.")
            self.message_label.config(fg=WRONG_COLOUR)

            self.letter_buttons[letter].config(
                state="disabled", bg=WRONG_COLOUR,
                fg=BG_COLOUR, disabledforeground=BG_COLOUR
            )

        self.check_game_over()

    def update_word_display(self):
        """Refreshes the word label with spaces between characters."""
        self.word_var.set("  ".join(self.word_completion))

    def update_hangman(self):
        """Redraws the hangman figure on the canvas."""
        draw_hangman(self.canvas, self.tries)

    def check_game_over(self):
        """Checks for win/loss, updates stats, and prompts to play again."""
        global total_games, wins, losses

        if "_" not in self.word_completion:
            # Player won
            total_games += 1
            wins += 1
            self.update_stats()

            if messagebox.askyesno("You Win!", f"Well done! The word was {self.word}.\n\nPlay again?"):
                self.new_game()
            else:
                self.root.destroy()

        elif self.tries == 0:
            # Player lost
            total_games += 1
            losses += 1
            self.update_stats()

            if messagebox.askyesno("Game Over", f"The word was {self.word}.\n\nPlay again?"):
                self.new_game()
            else:
                self.root.destroy()

    def update_stats(self):
        """Updates the stats label at the bottom of the window."""
        win_rate = ""
        if total_games > 0:
            rate = (wins / total_games) * 100
            win_rate = f"   |   Win Rate: {rate:.0f}%"

        self.stats_var.set(
            f"Games: {total_games}   |   Wins: {wins}   |   Losses: {losses}{win_rate}"
        )


if __name__ == "__main__":
    root = tk.Tk()
    game = HangmanGame(root)
    root.mainloop()
