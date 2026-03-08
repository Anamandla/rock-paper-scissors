#Rock-Paper-Scissors-Shoot! Game

import random
import sys


# Emoji display for choices
CHOICE_DISPLAY = {
    "rock": "🪨  Rock",
    "paper": "📄  Paper",
    "scissors": "✂️  Scissors"
}

# Win rules: key beats value
WIN_RULES = {
    "rock": "scissors",
    "scissors": "paper",
    "paper": "rock"
}

def get_computer_choice():
    """Return a random choice for the computer."""
    return random.choice(list(WIN_RULES.keys()))

def display_banner():
    """Print the game banner."""
    print("\n" + "=" * 50)
    print("       🎮  ROCK  •  PAPER  •  SCISSORS  🎮")
    print("=" * 50)
    
def determine_winner(player, computer):
    """
    Determine the winner of a round.
    Returns: 'player', 'computer', or 'tie'
    """
    if player == computer:
        return "tie"
    elif WIN_RULES[player] == computer:
        return "player"
    else:
        return "computer"

def display_scores(scores):
    """Print the current scoreboard."""
    print(f"\n  📊  Scoreboard")
    print(f"  {'─' * 30}")
    print(f"  You     : {scores['player']} wins")
    print(f"  Computer: {scores['computer']} wins")
    print(f"  Ties    : {scores['ties']}")
    total = scores['player'] + scores['computer'] + scores['ties']
    print(f"  Rounds  : {total}")
    print(f"  {'─' * 30}")

    
def get_player_choice():
    """Prompt the player for a valid choice."""
    valid_choices = {
        "r": "rock",
        "p": "paper",
        "s": "scissors",
        "rock": "rock",
        "paper": "paper",
        "scissors": "scissors"
    }

    
    print("\n  Your move:")
    print("    [R] Rock")
    print("    [P] Paper")
    print("    [S] Scissors")
    print("    [Q] Quit\n")

    while True:
        raw = input("  Enter your choice: ").strip().lower()

        if raw in ("q", "quit", "exit"):
            return None  # Signal to quit

        if raw in valid_choices:
            return valid_choices[raw]

        print("  ⚠️  Invalid input. Please enter R, P, S, or Q.")


def play_round(scores):
    """Play a single round and update scores."""
    player = get_player_choice()

    if player is None:
        return False  # Quit signal

    computer = get_computer_choice()

    print(f"\n  You chose    : {CHOICE_DISPLAY[player]}")
    print(f"  Computer chose: {CHOICE_DISPLAY[computer]}")

    result = determine_winner(player, computer)

    if result == "tie":
        print("\n  🤝  It's a tie!")
        scores["ties"] += 1
    elif result == "player":
        print(f"\n  🎉  You win! {CHOICE_DISPLAY[player]} beats {CHOICE_DISPLAY[computer]}.")
        scores["player"] += 1
    else:
        print(f"\n  💻  Computer wins! {CHOICE_DISPLAY[computer]} beats {CHOICE_DISPLAY[player]}.")
        scores["computer"] += 1

    return True  # Continue playing


def print_final_summary(scores):
    """Print the final summary when the game ends."""
    print("\n" + "=" * 50)
    print("           🏁  GAME OVER — FINAL SCORES")
    print("=" * 50)
    display_scores(scores)

    total = scores["player"] + scores["computer"]
    if total == 0:
        print("\n  No rounds played. Goodbye!\n")
        return

    if scores["player"] > scores["computer"]:
        print("\n  🏆  Overall winner: YOU! Well played!\n")
    elif scores["computer"] > scores["player"]:
        print("\n  🤖  Overall winner: Computer. Better luck next time!\n")
    else:
        print("\n  🤝  Overall result: A perfect tie!\n")


def main():
    """Main game loop."""
    display_banner()
    print("\n  Welcome! First to outsmart the machine wins.")
    print("  Type Q at any time to quit and see your final score.")

    scores = {"player": 0, "computer": 0, "ties": 0}

    while True:
        display_scores(scores)
        keep_playing = play_round(scores)

        if not keep_playing:
            break

    print_final_summary(scores)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n  Game interrupted. Goodbye! 👋\n")
        sys.exit(0)

