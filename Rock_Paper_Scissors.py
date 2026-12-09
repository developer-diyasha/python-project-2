#!/usr/bin/env python3
"""
Rock Paper Scissors
===================

A command-line game where the player competes against the computer in
Rock, Paper, Scissors.

Features
--------
* Choose a match format: single round, best of 3, or best of 5.
* Accepts full words or shortcuts (r / p / s) in any letter case.
* Input validation, so mistyped choices never count as a round.
* Running score and a final match result.
* Session statistics across multiple matches.
* Replay support and clean exit with Ctrl+C.

How to run
----------
    python rock_paper_scissors.py

Requires only the Python standard library (Python 3.6+).
"""

import random

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# All valid moves in the game.
CHOICES = ("rock", "paper", "scissors")

# Maps each move to the move it defeats.
# Example: rock beats scissors, scissors beats paper, paper beats rock.
BEATS = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}

# Shortcut letters a player may type instead of the full word.
SHORTCUTS = {
    "r": "rock",
    "p": "paper",
    "s": "scissors",
}

# Menu choice -> (display name, rounds needed to win the match).
# A "single round" match needs 1 win; best of 3 needs 2; best of 5 needs 3.
MATCH_FORMATS = {
    "1": ("Single round", 1),
    "2": ("Best of 3", 2),
    "3": ("Best of 5", 3),
}


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def print_banner():
    """Print the welcome banner shown when the program starts."""
    print("=" * 44)
    print("        ROCK  PAPER  SCISSORS")
    print("=" * 44)
    print("Rock beats scissors, scissors beats paper,")
    print("paper beats rock.\n")


def choose_match_format():
    """
    Ask the player to select a match format.

    Keeps prompting until a valid option is entered.

    Returns:
        tuple: (name, wins_needed) for the chosen format.
    """
    print("Select a match format:")
    for key, (name, wins_needed) in MATCH_FORMATS.items():
        print(f"  {key}. {name} (first to {wins_needed} win"
              f"{'s' if wins_needed > 1 else ''})")

    while True:
        choice = input("Enter 1, 2 or 3: ").strip()
        if choice in MATCH_FORMATS:
            return MATCH_FORMATS[choice]
        print("Invalid choice. Please enter 1, 2 or 3.")


def get_player_choice():
    """
    Prompt the player for a move and validate it.

    Accepts "rock", "paper", "scissors" or the shortcuts "r", "p", "s"
    in any letter case. Invalid input is rejected and the player is
    asked again.

    Returns:
        str: One of "rock", "paper" or "scissors".
    """
    while True:
        raw = input("Your move (rock/paper/scissors or r/p/s): ")
        move = raw.strip().lower()

        # Convert a shortcut letter to the full word if needed.
        move = SHORTCUTS.get(move, move)

        if move in CHOICES:
            return move
        print("Invalid move. Please type rock, paper or scissors.")


def get_computer_choice():
    """
    Pick the computer's move at random.

    Returns:
        str: One of "rock", "paper" or "scissors".
    """
    return random.choice(CHOICES)


def decide_winner(player, computer):
    """
    Determine the result of a single round.

    Args:
        player (str): The player's move.
        computer (str): The computer's move.

    Returns:
        str: "player", "computer" or "tie".
    """
    if player == computer:
        return "tie"
    if BEATS[player] == computer:
        return "player"
    return "computer"


# ---------------------------------------------------------------------------
# Core game logic
# ---------------------------------------------------------------------------

def play_match(format_name, wins_needed):
    """
    Play a full match, made up of as many rounds as needed.

    The match ends as soon as either side reaches the required number
    of round wins. Tied rounds do not count for either side.

    Args:
        format_name (str): Display name of the match format.
        wins_needed (int): Round wins required to win the match.

    Returns:
        str: "player" or "computer", whoever won the match.
    """
    player_wins = 0
    computer_wins = 0
    round_number = 0

    print(f"\n--- {format_name}: first to {wins_needed} win"
          f"{'s' if wins_needed > 1 else ''} ---\n")

    while player_wins < wins_needed and computer_wins < wins_needed:
        round_number += 1
        print(f"Round {round_number}")

        player = get_player_choice()
        computer = get_computer_choice()
        print(f"You chose {player}. The computer chose {computer}.")

        result = decide_winner(player, computer)
        if result == "player":
            player_wins += 1
            print(f"You win this round! {player.capitalize()} beats "
                  f"{computer}.")
        elif result == "computer":
            computer_wins += 1
            print(f"The computer wins this round! "
                  f"{computer.capitalize()} beats {player}.")
        else:
            print("It's a tie! Go again.")

        print(f"Score -> You: {player_wins} | Computer: {computer_wins}\n")

    winner = "player" if player_wins > computer_wins else "computer"
    if winner == "player":
        print("You won the match! Congratulations!")
    else:
        print("The computer won the match. Better luck next time!")
    return winner


def ask_play_again():
    """
    Ask whether the player wants another match.

    Returns:
        bool: True if the player answers yes, False otherwise.
    """
    while True:
        answer = input("\nPlay again? (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please answer 'y' or 'n'.")


def main():
    """
    Run the game loop.

    Handles match format selection, repeated matches, and session
    statistics. Ctrl+C or end-of-input exits gracefully.
    """
    print_banner()

    matches_played = 0
    player_match_wins = 0
    computer_match_wins = 0

    try:
        while True:
            format_name, wins_needed = choose_match_format()
            winner = play_match(format_name, wins_needed)

            matches_played += 1
            if winner == "player":
                player_match_wins += 1
            else:
                computer_match_wins += 1

            if not ask_play_again():
                break
            print()  # Blank line between matches.
    except (KeyboardInterrupt, EOFError):
        print("\n\nGame interrupted.")

    # Session summary shown on exit.
    print("\n" + "-" * 44)
    print("Session summary")
    print(f"  Matches played : {matches_played}")
    print(f"  You won        : {player_match_wins}")
    print(f"  Computer won   : {computer_match_wins}")
    print("Thanks for playing!")


# Only run the game when executed directly, not when imported as a module.
if __name__ == "__main__":
    main()