import numpy as np
import random
epsilon=0.2
lr=0.1 #Learning Rate
df=0.9 #Discount Factor
q_table=np.zeros((4,3))

def choose_action(state,epsilon):
    if random.random()<epsilon:
        return random.randint(0,2)
    max_val=np.max(q_table[state])
    best_actions=np.flatnonzero(q_table[state]==max_val)
    return np.random.choice(best_actions)
def update_table(state,action,reward,next_state,done):
    q_old=q_table[state,action]
    max_future=0.0 if done else np.max(q_table[next_state])
    new_q=q_old+lr*(reward+(max_future*df)-q_old)
    q_table[state,action]=new_q
def get_reward(opponent_move,action):
    if opponent_move==action:
        return 0
    elif (action-opponent_move)%3==1:
        return 1
    return -1
epochs=5000
batch=5
epsilon=1.0
epsilon_min=0.05
epsilon_decay=0.999
for epoch in range(epochs):
    state=3
    for i in range(batch):
        action=choose_action(state,epsilon)
        if state==3:
            opponent_move=random.randint(0,2)
        else:
            opponent_move=state
        reward=get_reward(action,opponent_move)
        next_state=opponent_move
        done=i==batch-1
        update_table(state,action,reward,next_state,done)
        state=next_state
    epsilon=max(epsilon_min,epsilon*epsilon_decay)
test_epochs=1000
wins,loss,draw,follow_up_wins=0,0,0,0
for i in range(test_epochs):
    state=3
    for k in range(batch):
        action=choose_action(state,0.0)
        if state==3:
            opponent_move=random.randint(0,2)
        else:
            opponent_move=state
        reward=get_reward(opponent_move,action)
        if reward==0:
            draw+=1
        elif reward==1:
            wins+=1
            if k>0:
                follow_up_wins+=1
        else:
            loss+=1
        state=opponent_move
tr=test_epochs*batch
follow_up_rounds=test_epochs*(batch-1)
print("Evaluation Results (1,000 Episodes / 5,000 Rounds):")
print(f"Overall Win Rate:       {wins / tr:.1%} (Theoretical max: 86.7%)")
print(f"Rounds 2-5 Win Rate:    {follow_up_wins / follow_up_rounds:.1%} (Theoretical max: 100.0%)")
print(f"Wins: {wins} | Draws: {draw} | Losses: {loss}")
print("\nTrained Q-Table (Rows = State [0,1,2,Start], Cols = Action [R,P,S]):")
print(np.round(q_table, 3))
import pickle
with open("rps_q_table.pkl", "wb") as f:
    pickle.dump(q_table, f)
print("Q-table saved ")



