from rl_model.train import predict, get_reward, update_table

MOVE_TO_NUMBER = {
    "rock": 0,
    "paper": 1,
    "scissors": 2
}

NUMBER_TO_MOVE = {
    0: "rock",
    1: "paper",
    2: "scissors"
}


class RLAgent:

    def __init__(self):
        self.previous_state = 3
        self.current_action = None
        self.current_move = None

    def predict(self):

        if self.current_action is not None:
            raise ValueError("Complete the current round first")

        action = predict(self.previous_state)

        self.current_action = action
        self.current_move = NUMBER_TO_MOVE[action]

        return self.current_move

    def learn(self, player_move):

        if self.current_action is None:
            raise ValueError("No active prediction")

        player_number = MOVE_TO_NUMBER[player_move]

        reward = get_reward(
            player_number,
            self.current_action
        )

        update_table(
            self.previous_state,
            self.current_action,
            reward,
            player_number
        )

        self.previous_state = player_number
        self.current_action = None
        self.current_move = None

        return reward