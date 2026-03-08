# 🪨📄✂️ Rock-Paper-Scissors — Python CLI Game

A clean, fully-featured command-line Rock-Paper-Scissors game built in Python.
Developed as part of the Postgraduate Diploma in Software Engineering — Version Control Assignment.

---

## 📋 Table of Contents

- [Description](#description)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [How to Run](#how-to-run)
- [How to Play](#how-to-play)
- [Running the Tests](#running-the-tests)
- [Project Structure](#project-structure)
- [Example Gameplay](#example-gameplay)
- [Screenshots](#screenshots)

---

## Description

This project is a command-line implementation of the classic Rock-Paper-Scissors game.
The player competes against the computer across as many rounds as they like.
The game tracks wins, losses, and ties, and prints a final summary when the player quits.

The codebase is intentionally kept simple and well-documented to demonstrate:

- Clean Python code organisation and separation of concerns
- Meaningful, atomic Git commits
- Comprehensive unit tests
- Professional project documentation

---

## Features

- ✅ Play unlimited rounds against the computer
- 📊 Live scoreboard after every round
- 🎮 Accepts both full words (`rock`) and single-letter shortcuts (`r`, `p`, `s`)
- 🛡️ Robust input validation — no crashes on bad input
- 🏁 Final summary with overall winner on exit
- 🧪 Unit-tested game logic

---

## Prerequisites

| Requirement | Version  | Notes                             |
|-------------|----------|-----------------------------------|
| Python      | 3.7 +    | Check with `python3 --version`    |
| pytest      | 7.0 +    | Only needed to run tests          |

No third-party libraries are required to **play** the game — the standard library is sufficient.

---

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/rock-paper-scissors.git
cd rock-paper-scissors
```

### 2. Start the game

```bash
python3 game.py
```

On Windows:

```bash
python game.py
```

---

## How to Play

```
==================================================
       🎮  ROCK  •  PAPER  •  SCISSORS  🎮
==================================================

  Your move:
    [R] Rock
    [P] Paper
    [S] Scissors
    [Q] Quit

  Enter your choice:
```

- Type `R`, `P`, or `S` (case-insensitive) and press **Enter**.
- You can also type the full word: `rock`, `paper`, or `scissors`.
- Type `Q` or `quit` at any time to end the session and view your final score.
- Press **Ctrl + C** to force-quit safely at any time.

---

## Running the Tests

Install pytest (one-time setup):

```bash
pip install pytest
```

Run all tests:

```bash
pytest test_game.py -v
```

Expected output:

```
test_game.py::TestDetermineWinner::test_rock_beats_scissors    PASSED
test_game.py::TestDetermineWinner::test_scissors_beats_paper   PASSED
test_game.py::TestDetermineWinner::test_paper_beats_rock       PASSED
...
14 passed in 0.05s
```

---

## Project Structure

```
rock-paper-scissors/
├── game.py          # Main game logic and entry point
├── test_game.py     # Unit tests for core game functions
└── README.md        # Project documentation (this file)
```

| File           | Purpose                                             |
|----------------|-----------------------------------------------------|
| `game.py`      | All game logic: loop, input handling, scoring, display |
| `test_game.py` | pytest unit tests for `determine_winner`, computer choice, and win rules |
| `README.md`    | Setup and usage documentation                       |

---

## Example Gameplay

```
==================================================
       🎮  ROCK  •  PAPER  •  SCISSORS  🎮
==================================================

  Welcome! First to outsmart the machine wins.
  Type Q at any time to quit and see your final score.

  📊  Scoreboard
  ──────────────────────────────
  You     : 0 wins
  Computer: 0 wins
  Ties    : 0
  Rounds  : 0
  ──────────────────────────────

  Your move:
    [R] Rock
    [P] Paper
    [S] Scissors
    [Q] Quit

  Enter your choice: r

  You chose    : 🪨  Rock
  Computer chose: ✂️  Scissors

  🎉  You win! 🪨  Rock beats ✂️  Scissors.

  📊  Scoreboard
  ──────────────────────────────
  You     : 1 wins
  Computer: 0 wins
  Ties    : 0
  Rounds  : 1
  ──────────────────────────────
  ...

  Enter your choice: q

==================================================
           🏁  GAME OVER — FINAL SCORES
==================================================
  You     : 2 wins
  Computer: 1 wins
  Ties    : 1
  Rounds  : 4

  🏆  Overall winner: YOU! Well played!
```

---

## Screenshots

> Screenshots of the game running locally (with system timestamp visible) are included in the `/screenshots` folder of this repository.

---

## Commit History

This project was developed incrementally with the following commit structure:

| Commit | Message |
|--------|---------|
| 1st    | `Initial project setup — add game.py skeleton` |
| 2nd    | `Add core game logic: determine_winner and WIN_RULES` |
| 3rd    | `Add computer random choice and player input handling` |
| 4th    | `Add scoreboard tracking and round loop` |
| 5th    | `Add final summary and keyboard interrupt handling` |
| 6th    | `Add unit tests in test_game.py` |
| 7th    | `Add README with setup instructions and examples` |

---

## Author

**Anamandla Zweni**  
Postgraduate Diploma in ICT (AI and Data Science)  
Student Number: 223095435  

---

## License

This project is submitted for academic purposes. All rights reserved.