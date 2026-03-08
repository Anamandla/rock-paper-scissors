#Rock-Paper-Scissors-Shoot! Game

# Win rules: key beats value
WIN_RULES = {
    "rock": "scissors",
    "scissors": "paper",
    "paper": "rock"
}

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