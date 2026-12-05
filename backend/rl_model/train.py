
import pickle
import numpy as np
import random
from pathlib import Path

Q_TABLE_PATH = Path(__file__).with_name("rps_q_table.pkl")

def predict(state):
    if state == 3:
        return random.randint(0, 2)

    with open(Q_TABLE_PATH, "rb") as f:
        q_table = pickle.load(f)

    max_val = np.max(q_table[state])
    best_actions = np.flatnonzero(q_table[state] == max_val)

    return int(np.random.choice(best_actions))


def get_reward(opponent_move, action):
    if opponent_move == action:
        return 0
    elif (action - opponent_move) % 3 == 1:
        return 1
    return -1


def update_table(state, action, reward, next_state):
    lr = 0.1
    df = 0.9

    with open(Q_TABLE_PATH, "rb") as f:
        q_table = pickle.load(f)

    q_old = q_table[state, action]
    max_future = np.max(q_table[next_state])

    new_q = q_old + lr * (reward + (max_future * df) - q_old)
    q_table[state, action] = new_q

    with open(Q_TABLE_PATH, "wb") as f:
        pickle.dump(q_table, f)
