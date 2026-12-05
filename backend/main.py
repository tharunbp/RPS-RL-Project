
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal
from fastapi.middleware.cors import CORSMiddleware

from game_logic import determine_winner
from rl_agent import RLAgent

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

agent = RLAgent()

scores = {
    "player": 0,
    "agent": 0,
    "draws": 0
}


class PlayRequest(BaseModel):
    player_move: Literal["rock", "paper", "scissors"]


@app.get("/")
def home():
    return {"message": "RPS RL Backend Running"}


@app.post("/start")
def start_game():

    if agent.current_action is not None:
        raise HTTPException(
            status_code=400,
            detail="Complete the current round first"
        )

    agent_move = agent.predict()

    return {
        "agent_move": agent_move,
        "message": "Round started"
    }


@app.post("/play")
def play_game(request: PlayRequest):

    if agent.current_action is None:
        raise HTTPException(
            status_code=400,
            detail="Start a round before playing"
        )

    player_move = request.player_move
    agent_move = agent.current_move

    result = determine_winner(agent_move, player_move)

    agent.learn(player_move)

    if result == "win":
        scores["player"] += 1

    elif result == "loss":
        scores["agent"] += 1

    else:
        scores["draws"] += 1

    total_rounds = scores["player"] + scores["agent"] + scores["draws"]

    model_accuracy = (
        (scores["agent"] + scores["draws"]) / total_rounds
    ) * 100

    return {
        "agent_move": agent_move,
        "player_move": player_move,
        "result": result,
        "scores": scores,
        "total_rounds": total_rounds,
        "model_accuracy": round(model_accuracy, 2),
        "message": "Round completed"
    }
