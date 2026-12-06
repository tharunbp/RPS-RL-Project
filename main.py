from fastapi import FastAPI
import uvicorn 
from train import predict,get_reward,update_table
from intial import initiate
from model import model
import pickle
from pathlib import Path
from fastapi import Request
from fastapi.middleware.cors import CORSMiddleware
import webbrowser
import threading
from fastapi.responses import FileResponse
BASE_DIR = Path(__file__).parent
FRONTEND_DIR = BASE_DIR / "frontend"
app=FastAPI()
from fastapi.staticfiles import StaticFiles

app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)
@app.get("/")
def home():
    return FileResponse("frontend/index.html")
@app.get("/send")
def send():
    with open("values.pkl", "rb") as f:
        data=pickle.load(f)
    data['action']=predict(data['state'])
    with open("values.pkl","wb") as f:
        pickle.dump(data,f)
    return data
@app.post("/receive")
async def receive(request : Request):
    r_state = await request.json()
    with open("values.pkl","rb") as f:
        data=pickle.load(f)
    data["next_state"]=r_state['state']
    data["reward"]=get_reward(data["next_state"],data["action"])
    if data["reward"]==0:
        data["draws"]+=1
    elif data["reward"]==1:
        data["wins"]+=1
    else:
        data["loss"]+=1
    print(data)
    update_table(data["state"],data['action'],data['reward'],data['next_state'])
    data["state"]=data['next_state']
    data['rounds']+=1
    with open("values.pkl","wb") as f:
        pickle.dump(data,f)
    return {'success':1}
@app.get("/reset")
async def reset():
    initiate()
    model()
    with open("values.pkl","rb") as f:
        data=pickle.load(f)
    data['action']=predict(data['state'])
    with open("values.pkl", "wb") as f:
        pickle.dump(data, f)
    print(data)
    return data



if __name__ == "__main__":
    threading.Timer(1.5, lambda: webbrowser.open("http://127.0.0.1:8000")).start()
    uvicorn.run(app, host="127.0.0.1", port=8000)
