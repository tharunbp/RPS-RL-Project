let action;
const images = {
    'rock': "assets/Stone.png",
    'scissors': "assets/Scissor.png",
    'paper': "assets/Paper.png"
};

get_action();
async function get_action(){
    const response=await fetch("#")
    const data=await response.json();
    action=data.action;
};
async function send_state(val){
    const state=val;
    
    async function main(){
        const response = await fetch("#",{method:'GET',
            headers:{
                'COntent-Type':'application/json',
            },
            body:JSON.stringify({'data':state}),
        });
        const response2=await response.json()
        console.log(response2);
    }
    main().catch(console.error);

}
function resultHandler(action,val){
    function handleImage(val,action){
        const display = document.getElementById("player-move");
        display.textContent = "";
        const img=document.createElement("img");
        img.src = images[val];
        img.className("move-display");
        display.appendChild(img);
        const display2 = document.getElementById("ai-move");
        const img2=document.createElement("img");
        img2.src=images[action];
        img2.className("move-display");
        display2.appendChild(img2);

    }
    const res=document .getElementsByClassName("result")[0];
    if ((action==="paper" && val==="scissors") || (action==="rock" && val==="paper") || (action==="scissors" && val==="rock") ){
        res.textContent("PLAYER WINS");
    }
    else if (action===val){
        res.textContent("PLAYER LOSE");

    }
    else{
        res.textContent("DRAW");

    }
    handleImage(val,action);

    
}
function handleClick(event){
    let val=event.currentTarget.id;
    console.log(val);
    resultHandler(action,val);
    send_state(val);
    get_action();
}
document.querySelectorAll("button").forEach(btn=>{
    btn.addEventListener("click",handleClick);
});
