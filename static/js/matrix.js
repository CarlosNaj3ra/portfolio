const canvas = document.getElementById("matrix-bg");
const ctx = canvas.getContext("2d");

let fontSize = 16;
let columns;
let drops = [];
const letters = "01";

function setup(){

    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;

    columns = Math.floor(canvas.width / fontSize);

    drops = [];

    for(let x = 0; x < columns; x++){
        drops[x] = 1;
    }

}

setup();
window.addEventListener("resize", setup);

function draw(){

    ctx.fillStyle = "rgba(0,0,0,0.05)";
    ctx.fillRect(0,0,canvas.width,canvas.height);

    ctx.fillStyle = "#00ff2a25";
    ctx.font = fontSize + "px monospace";

    for(let i = 0; i < drops.length; i++){

        const text = letters[Math.floor(Math.random() * letters.length)];

        ctx.fillText(text, i * fontSize, drops[i] * fontSize);

        if(drops[i] * fontSize > canvas.height && Math.random() > 0.975){
            drops[i] = 0;
        }

        drops[i]++;
    }

}

setInterval(draw, 35);