let action;
const images = {
    'rock': "/static/assets/Stone.png",
    'scissors':"/static/assets/Scissor.png",
    'paper': "/static/assets/Paper.png"
};
function changeDisplay(data){
    const loss=document.getElementById("losses");
    loss.innerHTML=data["wins"];
    const wins=document.getElementById("wins");
    wins.innerHTML=data["loss"];
    const rounds=document.getElementById("rounds");
    rounds.innerHTML=data["rounds"];
    const draws=document.getElementById("draws");
    draws.innerHTML=data["draws"];
    if (data["rounds"]>0){
        const accuracy=document.getElementById("accuracy");
        let v=((data['wins']+data['draws'])/(data['rounds']))*100
        accuracy.innerHTML=`${v}%`;
        const learned=document.getElementById("learned");
        learned.innerHTML=data['rounds'];
    }
    if(data['rounds']==0){
        const display = document.getElementById("player-move");
        display.textContent = "?";
        const display2 = document.getElementById("ai-move");
        display2.textContent = "?";
    }
}
async function get_action(){
    const response=await fetch("http://127.0.0.1:8000/send");
    const data=await response.json();
    action=data["action"];
    changeDisplay(data);

};
get_action();

async function send_state(val){
    const state=val;
    console.log('Ok')
    const response = await fetch("http://127.0.01:8000/receive",{method:'POST',
        headers:{
           'Content-Type':'application/json',
        },
        body:JSON.stringify({'state':state}),
    });
    const response2=await response.json()
    console.log(response2);
    

};
function resultHandler(action,val){
    function handleImage(val,action){
        const display = document.getElementById("player-move");
        display.textContent = "";
        const img1=document.createElement("img");
        img1.src = images[val];
        img1.className="move-display";
        display.appendChild(img1);
        const display2 = document.getElementById("ai-move");
        display2.textContent = "";
        const img2=document.createElement("img");
        img2.src=images[action];
        img2.className="move-display";
        display2.appendChild(img2);

    }
    const res=document .getElementsByClassName("result")[0];
    if ((action==="paper" && val==="scissors") || (action==="rock" && val==="paper") || (action==="scissors" && val==="rock") ){
        res.innerHTML="PLAYER WINS";
    }
    else if (action===val){
        res.innerHTML="DRAW";

    }
    else{
        res.innerHTML="PLAYER LOSE";

    }
    handleImage(val,action);

    
}
async function resetClick(){
    const response=await fetch("http://127.0.0.1:8000/reset");
    const data=await response.json();
    action=data["action"];
    changeDisplay(data);
    console.log(data);
}
async function handleClick(event){
    let val=event.currentTarget.id;
    const className = event.currentTarget.className;
    if (className==="cb"){
        resultHandler(action,val);
        await send_state(val);
        await get_action();
    }
    else if (className=="reset"){
        await resetClick();
    }
    
}
document.querySelectorAll("button").forEach(btn=>{
    btn.addEventListener("click",handleClick);
});
