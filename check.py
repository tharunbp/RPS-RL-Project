from train import predict,get_reward,update_table
state=3
l=['draw','win','loss']
val=['Stone','Paper','Scissor']
for i in range(0,10):
    action=predict(state)
    next_state=int(input('--->'))
    reward=get_reward(next_state,action)
    print('Ai : ',val[action],"User : ",val[next_state])
    print(l[reward],reward)
    update_table(state,action,reward,next_state)
    state=next_state