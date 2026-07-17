# Rockborne: Python Game Development Project

## @Author: Dip Raiyan | Cohort: 20

**Repository:** [GitHub Link](https://github.com/ry-an88/RB-Python-Game-Development-Project.git)

# Hangman Game

A simple command-line Hangman game written in Python. This was made as part of a Python game development project, with the aim of practising core programming concepts like functions, loops, input validation, and tracking game state.

---

## How to Play

The game will randomly select a word from a built-in word list. Your job is to figure out what the word is by guessing one letter at a time — or, if you're feeling confident, you can guess the entire word at once.

You have **6 attempts** before the hangman is fully drawn and the game ends. Each incorrect guess brings the hangman one step closer to completion, so choose wisely.

### Steps:
1. Run the game (see below).
2. You will be shown a series of blanks representing the letters of the hidden word.
3. Type a single letter and press Enter to make a guess.
4. If the letter is in the word, it will be revealed in the correct position(s).
5. If the letter is not in the word, you will lose one of your 6 attempts.
6. You can also try to guess the full word at any point — but an incorrect word guess also costs you an attempt.
7. The game ends when you either guess the word correctly or run out of attempts.
8. After each round, you will be asked if you want to play again.
9. When you choose to stop, your session statistics will be displayed.

---

## How to Run

Make sure you have Python installed (Python 3 is recommended). Then, open a terminal or command prompt and navigate to the project folder.

### Command-Line Version

```
python hangman.py
```

This runs the text-based version in your terminal.

### GUI Version (Tkinter)

```
python hangman_gui.py
```

This opens a graphical window with clickable letter buttons, a drawn hangman figure, and a stats tracker. Tkinter comes bundled with Python, so there are no extra installations needed.

There are no external libraries or dependencies required for either version — only built-in modules (`random` and `tkinter`) are used.

---

## Features

- Randomly selects a word from a word bank each round
- Displays a hangman diagram that updates with each incorrect guess
- Accepts both single-letter guesses and full-word guesses
- Validates input and alerts you if you have already guessed a letter or word
- Tracks wins, losses, and total games played across multiple rounds
- Displays a statistics summary (end of session in CLI, live in GUI)
- Option to play again after each round
- **GUI version** with a dark-themed interface, clickable letter keyboard, and canvas-drawn hangman

---

## Game Flowchart

The flowchart below shows the overall logic of the game:

![Hangman Flowchart](flowchart.png)

---

## File Structure

```
Hangman/
│
├── hangman.py        # Command-line game script
├── hangman_gui.py    # GUI version using Tkinter
├── flowchart.png     # Game logic flowchart
└── README.md         # This file
```

---

## Notes

- The word list is currently small and built into the script. It can be expanded by editing the `word_list` variable near the top of `hangman.py`.
- All words are stored and compared in uppercase internally, but player input is not case-sensitive.
- Statistics (wins, losses, win rate) are tracked using global counters and are only kept for the current session — they reset when the programme is restarted.
- This project was developed for educational purposes as part of a structured Python training programme.
