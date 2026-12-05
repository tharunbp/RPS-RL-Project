
def determine_winner(agent_move, player_move):

    if agent_move == player_move:
        return "draw"

    elif player_move == "rock" and agent_move == "scissors":
        return "win"

    elif player_move == "paper" and agent_move == "rock":
        return "win"

    elif player_move == "scissors" and agent_move == "paper":
        return "win"

    else:
        return "loss"
