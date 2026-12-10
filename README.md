# Rock Paper Scissors

A command-line game written in Python. You play Rock, Paper, Scissors against the computer in a single round or a best-of-3 or best-of-5 match.

## Features

- Three match formats: single round, best of 3, best of 5
- Accepts full words or shortcuts (`r`, `p`, `s`) in any letter case
- Input validation: mistyped moves never count as a round
- Running score after every round and a final match result
- Session statistics: matches played and matches won by you and by the computer
- Replay support and clean exit with Ctrl+C

<img width="744" height="911" alt="image" src="https://github.com/user-attachments/assets/354fcc21-8b62-4e2f-817e-d28b8c6d3b1b" />



## Requirements

- Python 3.6 or newer
- No third-party packages (standard library only)

## How to Run

```bash
python rock_paper_scissors.py
```

On some systems you may need to use `python3` instead of `python`.

## How to Play

1. Choose a match format (1, 2 or 3).
2. Each round, type `rock`, `paper` or `scissors` (or `r`, `p`, `s`).
3. The computer picks a move at random and the winner of the round is shown.
4. The first side to reach the required number of round wins takes the match.
5. Choose whether to play another match. A session summary is shown when you quit.

### Rules

| Your move | Beats    |
|-----------|----------|
| Rock      | Scissors |
| Paper     | Rock     |
| Scissors  | Paper    |

If both sides pick the same move, the round is a tie. Ties do not count for either side, and the round is simply replayed.

### Match Formats

| Format       | Wins needed to take the match |
|--------------|-------------------------------|
| Single round | 1                             |
| Best of 3    | 2                             |
| Best of 5    | 3                             |

## Example Session

```
============================================
        ROCK  PAPER  SCISSORS
============================================
Rock beats scissors, scissors beats paper,
paper beats rock.

Select a match format:
  1. Single round (first to 1 win)
  2. Best of 3 (first to 2 wins)
  3. Best of 5 (first to 3 wins)
Enter 1, 2 or 3: 2

--- Best of 3: first to 2 wins ---

Round 1
Your move (rock/paper/scissors or r/p/s): r
You chose rock. The computer chose scissors.
You win this round! Rock beats scissors.
Score -> You: 1 | Computer: 0
```

## Project Structure

```
.
├── rock_paper_scissors.py   # Game source code
└── README.md                # Project documentation
```

## Code Overview

| Function               | Purpose                                            |
|------------------------|----------------------------------------------------|
| `print_banner()`       | Prints the welcome banner                          |
| `choose_match_format()`| Prompts for and returns the chosen match format    |
| `get_player_choice()`  | Reads and validates the player's move              |
| `get_computer_choice()`| Picks the computer's move at random                |
| `decide_winner()`      | Decides the result of a single round               |
| `play_match()`         | Runs a full match until one side reaches the target|
| `ask_play_again()`     | Asks whether to start another match                |
| `main()`               | Runs the game loop and prints the session summary  |

## Customization

- **Add or change match formats:** edit the `MATCH_FORMATS` dictionary near the top of `rock_paper_scissors.py`. Each entry is `(display name, round wins needed)`.
- **Change the rules or add moves:** edit `CHOICES` and `BEATS`. For example, adding "lizard" and "spock" only needs new entries in both, plus matching shortcuts in `SHORTCUTS`.
