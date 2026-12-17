# Tic-Tac-Toe Game in Python

A polished desktop Tic-Tac-Toe game built with **Python** and **Tkinter**. Play against a friend or challenge the computer at three difficulty levels.

## Features

- **Two game modes:** play against the computer or another person.
- **Three AI difficulty levels:** Easy (random moves), Medium (wins and blocks when possible), and Hard (Minimax algorithm).
- **Scoreboard:** tracks X wins, O wins, and draws.
- **Winning feedback:** highlights the winning combination.
- **New Round** and **Reset Scores** controls.
- Uses Python's standard library — no third-party packages required.

## Requirements

- Python 3.8 or newer
- Tkinter (usually included with standard Python installations)

## Run the game

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python tic_tac_toe.py
```

On some systems, use `python3 tic_tac_toe.py` instead.

## How to play

- Choose **Computer** or **2 Players** from the Opponent menu.
- When playing against the computer, choose Easy, Medium, or Hard.
- Click an empty square to place your X.
- In 2 Players mode, players take turns placing X and O.
- Get three marks in a row, column, or diagonal to win.

## Project structure

```text
tic.tac.toe.python/
├── tic_tac_toe.py   # Game and AI logic
├── README.md        # Project documentation
├── .gitignore       # Files Git should ignore
└── LICENSE          # MIT License
```

## Concepts used

- Python functions and classes
- Lists and game-state management
- Event-driven GUI programming with Tkinter
- Basic AI decision-making with the Minimax algorithm

## Author

**Antara Thapa**

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
