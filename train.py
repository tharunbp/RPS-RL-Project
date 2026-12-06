
import pickle
import numpy as np
import random 
option={0:'rock',1:"paper",2:"scissors"}
r_option={'rock':0,"paper":1,"scissors":2}

def predict(state):
    if state==3:
        val=random.randint(0, 2)
        return option[val]
    state=r_option[state]
    with open("rps_q_table.pkl", "rb") as f:
        q_table = pickle.load(f)
    max_val=np.max(q_table[state])
    best_actions=np.flatnonzero(q_table[state]==max_val)
    with open("rps_q_table.pkl", "wb") as f:
        pickle.dump(q_table, f)
    val=np.random.choice(best_actions)
    return option[val]
def get_reward(opponent_move,action):
    opponent_move=r_option[opponent_move]
    action=r_option[action]
    if opponent_move==action:
        return 0
    elif (action-opponent_move)%3==1:
        return 1
    return -1
def update_table(state,action,reward,next_state):
    lr=0.1
    df=0.9
    if state!=3:
        state=r_option[state]
    action=r_option[action]
    next_state=r_option[next_state]
    with open("rps_q_table.pkl", "rb") as f:
        q_table = pickle.load(f)  
    q_old=q_table[state,action]
    max_future=np.max(q_table[next_state])
    new_q=q_old+lr*(reward+(max_future*df)-q_old)
    q_table[state,action]=new_q
    with open("rps_q_table.pkl", "wb") as f:
        pickle.dump(q_table, f)