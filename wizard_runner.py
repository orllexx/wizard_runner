import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Маг-раннер", page_icon="🧙", layout="centered")
st.title("🧙 Маг против нежити")
st.caption("Кликните по игровому полю, чтобы включить управление с клавиатуры.")

GAME_HTML = """<!DOCTYPE html>
<html lang="ru"><head><meta charset="UTF-8"><style>
*{box-sizing:border-box;margin:0;padding:0}
body{display:flex;flex-direction:column;align-items:center;font-family:sans-serif;user-select:none;background:transparent}
canvas{background:linear-gradient(180deg,#161829 0%,#252942 78%,#131522 78%);border:2px solid #4c527a;border-radius:10px;outline:none;cursor:pointer;max-width:100%}
.bar{margin-top:8px;display:flex;gap:8px;flex-wrap:wrap;justify-content:center;color:#cbd2f0;font-size:13px}
.tag{background:#232740;border:1px solid #3c4269;padding:4px 9px;border-radius:6px}
button{background:#3a416f;color:#fff;border:1px solid #5c66a8;border-radius:7px;padding:7px 13px;font-size:13px;cursor:pointer}
button:active{background:#545ea0}
</style></head><body>
<canvas id="c" width="760" height="270" tabindex="0"></canvas>
<div class="bar">
  <span class="tag">⬆️/W/Пробел — Прыжок (👻)</span>
  <span class="tag">⬇️/S — Присед (🦇)</span>
  <span class="tag">➡️/E/Enter — Меч (🧟)</span>
</div>
<div class="bar">
  <button id="bJ">⬆️ Прыжок</button>
  <button id="bD">⬇️ Присед</button>
  <button id="bA">⚔️ Удар</button>
</div>
<script>
const c=document.getElementById("c"),ctx=c.getContext("2d"),GY=210;
let st="start",sc=0,hi=0,hp=3,spd=5.5,spT=60,obs=[],pts=[];
const w={x:75,y:GY,w:36,h:54,vy:0,gr:0.72,jf:-13.2,onG:true,dk:false,atk:0,cd:0,inv:0};

function reset(){
  sc=0;hp=3;spd=5.5;obs=[];pts=[];spT=50;
  w.y=GY;w.vy=0;w.onG=true;w.dk=false;w.atk=0;w.cd=0;w.inv=0;st="play";
}
function jump(){if(st!=="play"){reset();return;}if(w.onG&&!w.dk){w.vy=w.jf;w.onG=false;}}
function duck(v){if(st==="play"){w.dk=v;if(v&&!w.onG)w.vy+=3.5;}}
function attack(){if(st!=="play"){reset();return;}if(w.cd<=0){w.atk=16;w.cd=25;}}

window.addEventListener("keydown",e=>{
  if(["Space","ArrowUp","ArrowDown","ArrowRight"].includes(e.code))e.preventDefault();
  if(["Space","ArrowUp","KeyW"].includes(e.code))jump();
  if(["ArrowDown","KeyS"].includes(e.code))duck(true);
  if(["ArrowRight","KeyE","Enter"].includes(e.code))attack();
});
window.addEventListener("keyup",e=>{if(["ArrowDown","KeyS"].includes(e.code))duck(false);});
c.addEventListener("click",()=>{c.focus();if(st!=="play")reset();});
bJ.onclick=jump;bA.onclick=attack;
bD.onmousedown=()=>duck(true);bD.onmouseup=bD.onmouseleave=()=>duck(false);
bD.ontouchstart=e=>{e.preventDefault();duck(true);};bD.ontouchend=()=>duck(false);

function spawn(){
  const t=["ghost","bat","zombie"][Math.floor(Math.random()*3)];
  if(t==="ghost")obs.push({t,x:780,y:GY-38,w:34,h:38});
  else if(t==="bat")obs.push({t,x:780,y:GY-62,w:42,h:26});
  else obs.push({t,x:780,y:GY-64,w:36,h:64});
}
function burst(x,y,col){for(let i=0;i<12;i++)pts.push({x,y,vx:(Math.random()-0.5)*6,vy:(Math.random()-0.5)*6,l:22,col});}
function hit(a,b){return a.x<b.x+b.w&&a.x+a.w>b.x&&a.y<b.y+b.h&&a.y+a.h>b.y;}

function update(){
  for(let i=pts.length-1;i>=0;i--){pts[i].x+=pts[i].vx;pts[i].y+=pts[i].vy;if(--pts[i].l<=0)pts.splice(i,1);}
  if(st!=="play")return;
  sc+=0.15;spd=Math.min(12.5,5.5+sc*0.0045);
  if(!w.onG){w.vy+=w.gr;w.y+=w.vy;if(w.y>=GY){w.y=GY;w.vy=0;w.onG=true;}}
  if(w.atk>0)w.atk--;if(w.cd>0)w.cd--;if(w.inv>0)w.inv--;
  if(--spT<=0){spawn();spT=Math.max(46,Math.floor(95-spd*3.5))+Math.floor(Math.random()*42);}
  const h=w.dk&&w.onG?28:54;
  const wb={x:w.x+4,y:w.y-h+2,w:w.w-8,h:h-2};
  const sb=w.atk>0?{x:w.x+w.w-4,y:w.y-64,w:56,h:64}:null;
  for(let i=obs.length-1;i>=0;i--){
    const o=obs[i];o.x-=spd;
    if(o.t==="zombie"&&sb&&hit(sb,o)){sc+=15;burst(o.x+18,o.y+32,"#6ee7b7");obs.splice(i,1);continue;}
    if(hit(wb,o)){
      obs.splice(i,1);
      if(w.inv<=0){hp--;w.inv=55;burst(w.x+18,w.y-25,"#f87171");if(hp<=0){st="over";hi=Math.max(hi,Math.floor(sc));}}
      continue;
    }
    if(o.x+o.w<-30)obs.splice(i,1);
  }
}

function draw(){
  ctx.clearRect(0,0,c.width,c.height);
  ctx.strokeStyle="#64748b";ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(0,GY);ctx.lineTo(c.width,GY);ctx.stroke();
  for(const o of obs){
    if(o.t==="ghost"){
      ctx.fillStyle="#e2e8f0";ctx.beginPath();ctx.arc(o.x+17,o.y+16,16,Math.PI,0);
      ctx.lineTo(o.x+33,o.y+36);ctx.lineTo(o.x+17,o.y+29);ctx.lineTo(o.x+1,o.y+36);ctx.fill();
      ctx.fillStyle="#0f172a";ctx.fillRect(o.x+10,o.y+12,4,5);ctx.fillRect(o.x+20,o.y+12,4,5);
    }else if(o.t==="bat"){
      const fl=Math.sin(Date.now()*0.025)*7;ctx.fillStyle="#a855f7";
      ctx.beginPath();ctx.arc(o.x+21,o.y+14,9,0,Math.PI*2);ctx.fill();
      ctx.beginPath();ctx.moveTo(o.x+14,o.y+14);ctx.lineTo(o.x-4,o.y+4+fl);ctx.lineTo(o.x+6,o.y+20);
      ctx.moveTo(o.x+28,o.y+14);ctx.lineTo(o.x+46,o.y+4+fl);ctx.lineTo(o.x+36,o.y+20);ctx.fill();
    }else{
      ctx.fillStyle="#4d7c0f";ctx.fillRect(o.x+6,o.y+16,24,48);
      ctx.fillStyle="#84cc16";ctx.fillRect(o.x+8,o.y,20,18);ctx.fillRect(o.x-6,o.y+22,16,7);
      ctx.fillStyle="#dc2626";ctx.fillRect(o.x+10,o.y+6,4,4);
    }
  }
  if(!(w.inv>0&&Math.floor(w.inv/4)%2===0)){
    const dk=w.dk&&w.onG,bh=dk?26:44,ty=w.y-bh;
    ctx.fillStyle="#4f46e5";ctx.beginPath();ctx.moveTo(w.x+6,ty+10);ctx.lineTo(w.x+30,ty+10);ctx.lineTo(w.x+36,w.y);ctx.lineTo(w.x,w.y);ctx.fill();
    ctx.fillStyle="#fde68a";ctx.beginPath();ctx.arc(w.x+18,ty+7,8,0,Math.PI*2);ctx.fill();
    ctx.fillStyle="#312e81";ctx.beginPath();ctx.moveTo(w.x+4,ty+3);ctx.lineTo(w.x+32,ty+3);ctx.lineTo(w.x+17,ty-(dk?11:18));ctx.fill();
    ctx.strokeStyle="#d97706";ctx.lineWidth=3;ctx.beginPath();
    if(w.atk>0){
      ctx.moveTo(w.x+26,ty+18);ctx.lineTo(w.x+76,ty+14);ctx.stroke();
      ctx.strokeStyle="#38bdf8";ctx.lineWidth=4;ctx.beginPath();ctx.arc(w.x+34,ty+16,42,-0.7,0.7);ctx.stroke();
    }else{
      ctx.moveTo(w.x+28,w.y);ctx.lineTo(w.x+32,ty-4);ctx.stroke();
      ctx.fillStyle="#38bdf8";ctx.beginPath();ctx.arc(w.x+32,ty-6,4,0,Math.PI*2);ctx.fill();
    }
  }
  for(const p of pts){ctx.fillStyle=p.col;ctx.fillRect(p.x,p.y,4,4);}
  ctx.font="20px sans-serif";ctx.fillText("❤️".repeat(hp)+"🖤".repeat(Math.max(0,3-hp)),16,30);
  ctx.fillStyle="#f8fafc";ctx.font="bold 16px monospace";ctx.textAlign="right";
  ctx.fillText(`HI ${String(hi).padStart(5,"0")}  ${String(Math.floor(sc)).padStart(5,"0")}`,c.width-16,28);
  ctx.textAlign="left";
  if(st!=="play"){
    ctx.fillStyle="rgba(15,23,42,0.75)";ctx.fillRect(0,0,c.width,c.height);
    ctx.fillStyle=st==="over"?"#f87171":"#f8fafc";ctx.textAlign="center";ctx.font="bold 24px sans-serif";
    ctx.fillText(st==="over"?"ИГРА ОКОНЧЕНА":"Нажмите ПРОБЕЛ или кликните",c.width/2,125);
    ctx.fillStyle="#cbd5e1";ctx.font="15px sans-serif";
    ctx.fillText(st==="over"?`Счёт: ${Math.floor(sc)} • ПРОБЕЛ для рестарта`:"👻 Прыжок • 🦇 Присед • 🧟 Удар посохом",c.width/2,158);
    ctx.textAlign="left";
  }
}
(function loop(){update();draw();requestAnimationFrame(loop);})();
</script></body></html>"""

components.html(GAME_HTML, height=360)