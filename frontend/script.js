
const API_URL = "http://127.0.0.1:8000";

const images = {
    rock: "assets/Stone.png",
    paper: "assets/Paper.png",
    scissors: "assets/Scissor.png"
};

let roundStarted = false;

const playerDisplay = document.getElementById("player-move");
const aiDisplay = document.getElementById("ai-move");
const resultDisplay = document.querySelector(".result");

async function startRound() {
    try {
        const response = await fetch(`${API_URL}/start`, {
    method: "POST"
});

        if (!response.ok) {
            throw new Error("Could not start round");
        }

        const data = await response.json();

        aiDisplay.textContent = "?";
        playerDisplay.textContent = "?";
        resultDisplay.textContent = "Choose your move!";

        roundStarted = true;

    } catch (error) {
        resultDisplay.textContent = "Cannot connect to backend. Start FastAPI first.";
        console.error(error);
    }
}

async function playRound(playerMove) {
    if (!roundStarted) {
        await startRound();
        if (!roundStarted) return;
    }

    try {
        const response = await fetch(`${API_URL}/play`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                player_move: playerMove
            })
        });

        if (!response.ok) {
            throw new Error("Could not complete round");
        }

        const data = await response.json();

       playerDisplay.innerHTML =
    `<img class="move-img" src="${images[data.player_move]}">`;

        aiDisplay.innerHTML =
    `<img class="move-img" src="${images[data.agent_move]}">`;

        resultDisplay.textContent = data.result.toUpperCase();

        document.getElementById("wins").textContent = data.scores.player;
        document.getElementById("losses").textContent = data.scores.agent;
        document.getElementById("draws").textContent = data.scores.draws;
        document.getElementById("rounds").textContent = data.total_rounds;

        document.getElementById("accuracy").textContent =
            `${data.model_accuracy}%`;

        document.getElementById("learned").textContent = data.total_rounds;
        document.getElementById("learning-status").textContent = "Learning from your move";
        document.getElementById("ai-strategy").textContent = "Adapting to player";

        roundStarted = false;

    } catch (error) {
        resultDisplay.textContent = "Something went wrong. Check the backend.";
        console.error(error);
    }
}

document.querySelectorAll(".cb").forEach(button => {
    button.addEventListener("click", () => {
        playRound(button.dataset.move);
    });
});

document.querySelector(".reset button").addEventListener("click", () => {
    location.reload();
});

document.querySelector(".navbar button").addEventListener("click", () => {
    document.getElementById("play").scrollIntoView({
        behavior: "smooth"
    });
});

document.querySelector(".hero button").addEventListener("click", () => {
    document.getElementById("play").scrollIntoView({
        behavior: "smooth"
    });
});
