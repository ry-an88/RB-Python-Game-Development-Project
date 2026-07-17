"""
Hangman CLI — A command-line version of the Hangman game.

Run with:  python hangman.py
"""

import random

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


def get_word():
    """Selects a random word from the word list, returned in uppercase."""
    return random.choice(WORD_LIST).upper()


def play(word):
    """
    Runs one full round of Hangman.

    Parameters:
        word (str): The secret word the player needs to guess (should be uppercase).
    """
    global total_games, wins, losses

    # Game state
    word_completion = "_" * len(word)
    guessed = False
    guessed_letters = []
    guessed_words = []
    tries = 6

    # Build the UI (CLI)
    print("|---------Welcome Player!---------|")
    print("Let's play Hangman!")
    print("You get 6 tries. Or you HANG!!")
    print(display_hangman(tries))
    print(word_completion)
    print("\n")

    # --- Game Logic ---
    while not guessed and tries > 0:
        guess = input("Please guess a letter or word: ").upper()

        if len(guess) == 1 and guess.isalpha():
            if guess in guessed_letters:
                print("You already guessed the letter", guess)

            elif guess not in word:
                # Wrong letter
                print(f"'{guess}' is not in the word.")
                tries -= 1
                guessed_letters.append(guess)

            else:
                # Correct letter
                print(f"Nice! '{guess}' is in the word.")
                guessed_letters.append(guess)

                word_as_list = list(word_completion)
                indices = [i for i, letter in enumerate(word) if letter == guess]
                for index in indices:
                    word_as_list[index] = guess
                word_completion = "".join(word_as_list)

                if "_" not in word_completion:
                    guessed = True

        elif len(guess) == len(word) and guess.isalpha():
            if guess in guessed_words:
                print("You already guessed the word", guess)

            elif guess != word:
                # Wrong word
                print(f"'{guess}' is not the word.")
                tries -= 1
                guessed_words.append(guess)

            else:
                # Correct word
                guessed = True
                word_completion = word

        else:
            print("Not a valid guess.")

        print(display_hangman(tries))
        print(word_completion)
        print("\n")

    # Check game over
    total_games += 1
    if guessed:
        wins += 1
        print("Congrats, you guessed the word! You win!")
    else:
        losses += 1
        print(f"Sorry, you ran out of tries. The word was {word}. Maybe next time!")


def display_hangman(tries):
    """
    Returns an ASCII drawing of the hangman matching the number of tries left.

    Parameters:
        tries (int): Number of incorrect guesses remaining (0 to 6).
    """
    stages = [
        # 0 tries left — right leg (game over)
        """
                 --------
                 |      |
                 |      O
                 |     /|\\
                 |      |
                 |     / \\
                 -
                """,
        # 1 try left — left leg
        """
                 --------
                 |      |
                 |      O
                 |     /|\\
                 |      |
                 |     /
                 -
                """,
        # 2 tries left — right arm
        """
                 --------
                 |      |
                 |      O
                 |     /|\\
                 |      |
                 |
                 -
                """,
        # 3 tries left — left arm
        """
                 --------
                 |      |
                 |      O
                 |     /|
                 |      |
                 |
                 -
                """,
        # 4 tries left — body
        """
                 --------
                 |      |
                 |      O
                 |      |
                 |      |
                 |
                 -
                """,
        # 5 tries left — head
        """
                 --------
                 |      |
                 |      O
                 |
                 |
                 |
                 -
                """,
        # 6 tries left — gallows only
        """
                 --------
                 |      |
                 |
                 |
                 |
                 |
                 -
                """,
    ]
    return stages[tries]


def show_statistics():
    """Prints a summary of the player's results for the current session."""
    print("\n--------- Session Statistics ---------")
    print(f"  Games Played : {total_games}")
    print(f"  Wins         : {wins}")
    print(f"  Losses       : {losses}")

    if total_games > 0:
        win_rate = (wins / total_games) * 100
        print(f"  Win Rate     : {win_rate:.0f}%")

    print("--------------------------------------\n")


def main():
    """Entry point for the game."""
    word = get_word()
    play(word)

    while input("Play Again? (Y/N) ").upper() == "Y":
        word = get_word()
        play(word)

    show_statistics()
    print("Thanks for playing!")


if __name__ == "__main__":
    main()