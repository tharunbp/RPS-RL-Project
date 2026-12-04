import numpy as np
import random
epsilon=0.2
lr=0.1 #Learning Rate
df=0.9 #Discount Factor
def choose_action(state):
    if random.random()<epsilon:
        return random.randint(0,2)
    return np.argmax(q_table[state])
def update_table(state,action,reward,next_state):
    q_old=q_table[state,action]
    max_future=max(q_table[state])
    new_q=old_q+lr*(reward+(max_future*df)-old_q)
    q_table[state,action]=new_q
q_table=np.zeros((4,3))



