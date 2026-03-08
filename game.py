#Rock-Paper-Scissors-Shoot! Game

# Win rules: key beats value
WIN_RULES = {
    "rock": "scissors",
    "scissors": "paper",
    "paper": "rock"
}

def get_computer_choice():
    """Return a random choice for the computer."""
    return random.choice(list(WIN_RULES.keys()))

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

