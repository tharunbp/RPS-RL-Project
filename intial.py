import pickle
def initiate():
    data={"wins":0,"loss":0,"draws":0,"state":3,"next_state":0,"action":0,"reward":0,"rounds":0}
    with open("values.pkl","wb") as f:
        pickle.dump(data,f)
initiate()