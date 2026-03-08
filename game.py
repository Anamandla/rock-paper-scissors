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