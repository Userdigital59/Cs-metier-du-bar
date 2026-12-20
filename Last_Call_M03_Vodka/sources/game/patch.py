import json
s=open('template_v1_procedural.html').read()
A=json.load(open('/home/claude/assets/assets.json'))
meta=A['meta']; img=A['img']
import base64
MUS={k:'data:audio/mpeg;base64,'+base64.b64encode(open('/home/claude/audio/%s.mp3'%k,'rb').read()).decode() for k in ['game','menu']}

s=s.replace(".kicker{",""".ov.img{background-size:cover;background-position:center;background-color:var(--noir)}
#ovTitle.img{justify-content:space-between;padding:3.2cqw 5cqw}
#ovTitle .top{display:flex;flex-direction:column;align-items:center;gap:.5cqw;padding:1cqw 2cqw;border-radius:2cqw;background:radial-gradient(ellipse at center,rgba(20,17,15,.78),rgba(20,17,15,0) 72%)}
#ovTitle .top h1{font-size:max(24px,5.2cqw);text-shadow:0 .3cqw 1.2cqw #000}
#ovTitle .top h2{font-size:max(14px,2.2cqw);text-shadow:0 .2cqw .8cqw #000}
#ovEnd.img{align-items:flex-start;justify-content:center;text-align:left;padding:3cqw 4cqw 3cqw 47cqw;gap:1.3cqw}
#ovEnd .kpis{gap:1.2cqw}#ovEnd .kpi{padding:.6cqw 1.3cqw;background:rgba(20,17,15,.72)}
#ovEnd .kpi b{font-size:max(18px,2.5cqw)}
#ovEnd .bad{max-width:48cqw;max-height:19cqh;background:rgba(20,17,15,.72);padding:.5cqw}
.btn:disabled{opacity:.6;cursor:wait}
.kicker{""",1)
s=s.replace("""  <p class="kicker">CS Métiers du Bar · Module 3</p>
  <h1>LAST <em>CALL</em></h1>
  <h2>La vodka, du grain au verre</h2>
  <p>Un barman-bouteille traverse la rue des bars et corrige les erreurs de métier à coups de poing.</p>
  <button class="btn" id="bStart">Commencer</button>""","""  <div class="top">
   <p class="kicker">CS Métiers du Bar · Module 3</p>
   <h1>LAST <em>CALL</em></h1>
   <h2>La vodka, du grain au verre</h2>
  </div>
  <button class="btn" id="bStart" disabled>Chargement…</button>""")

loader="""
/* ---------- IMAGES ---------- */
const ASSETS=__ASSETS__;
const IM={},MT=ASSETS.meta;let TILE={};
function loadImages(cb){
 const keys=Object.keys(ASSETS.img);let n=0;
 keys.forEach(k=>{const i=new Image();i.onload=i.onerror=()=>{IM[k]=i;if(++n===keys.length)cb();};i.src=ASSETS.img[k];});
}
function mirror(im,w,h){const c=document.createElement('canvas');c.width=w*2;c.height=h;const g=c.getContext('2d');g.drawImage(im,0,0,w,h);g.save();g.translate(w*2,0);g.scale(-1,1);g.drawImage(im,0,0,w,h);g.restore();return c;}
function buildTiles(){
 TILE.sky={c:mirror(IM.sky,960,540),w:960};
 const fh=250,fw=Math.round(MT.facades.w*fh/MT.facades.h);TILE.fac={c:mirror(IM.facades,fw,fh),w:fw,h:fh};
 const gh=160,gw=Math.round(MT.ground.w*gh/MT.ground.h);TILE.gro={c:mirror(IM.ground,gw,gh),w:gw,h:gh};
}
function spr(k,x,y,sc,flip,sx,sy){
 const im=IM[k],m=MT[k];if(!im||!im.width)return;
 const w=m.w*sc,h=m.h*sc,ax=m.ax*sc;
 ctx.save();ctx.translate(x,y);if(flip)ctx.scale(-1,1);if(sx||sy)ctx.scale(sx||1,sy||1);
 ctx.drawImage(im,-ax,-h,w,h);ctx.restore();
}
function strip(t,off,y){const p=t.w*2;const o=((off%p)+p)%p;for(let x=-o;x<W;x+=p)ctx.drawImage(t.c,x,y);}
""".replace('__ASSETS__',json.dumps({'img':img,'meta':meta}))
s=s.replace("/* ---------- CONTENU (source",loader+"\n/* ---------- CONTENU (source",1)

a=s.index("function drawBG(){"); b=s.index("/* ---------- PERSONNAGES")
s=s[:a]+"""function drawBG(){
 const sc=S?S.scroll:0;
 ctx.fillStyle=NOIR;ctx.fillRect(0,0,W,H);
 strip(TILE.sky,sc*.04,0);
 strip(TILE.fac,sc*.45,392-TILE.fac.h);
 strip(TILE.gro,sc*1.0,380);
 const g=ctx.createLinearGradient(0,0,0,150);g.addColorStop(0,'rgba(20,17,15,.55)');g.addColorStop(1,'rgba(20,17,15,0)');ctx.fillStyle=g;ctx.fillRect(0,0,W,150);
}

"""+s[b:]

a=s.index("function shadow(x,y,rx)"); b=s.index("function drawCard(e)")
s=s[:a]+"""function shadow(x,y,rx){ctx.fillStyle='rgba(0,0,0,.45)';ctx.beginPath();ctx.ellipse(x,y+2,rx,9,0,0,6.3);ctx.fill();}
const KH=.395,KE=.475;
function drawPlayer(p){
 const end=S.mode==='ended'?S.endPose:null;
 if(!end&&p.inv>0&&p.inv<.5&&Math.floor(S.t*20)%2===0)return;
 let k='p_guard',bob=0,sx=1,sy=1,rot=0;
 if(end==='win')k='p_win';
 else if(end==='ko')k='p_ko';
 else if(p.atk>0)k='p_punch';
 else if(p.inv>.5)k='p_hurt';
 else if(p.mv){k=(Math.floor(p.walk/2.2)%2)?'p_walk2':'p_walk1';bob=-Math.abs(Math.sin(p.walk))*5;rot=Math.sin(p.walk)*.025;}
 else{const b=Math.sin(S.t*3);sy=1+b*.012;sx=1-b*.006;}
 shadow(p.x,p.y,k==='p_ko'?60:34);
 ctx.save();ctx.translate(p.x,p.y+bob);ctx.rotate(rot*p.f);
 spr(k,0,0,KH,p.f<0,sx,sy);
 ctx.restore();
}
function drawEnemy(e){
 ctx.save();ctx.translate(e.x,e.y);
 let sc=1,al=1,k=(Math.floor(e.ph/2)%2)?'e_walk2':'e_walk',sx=1,sy=1,bob=0;
 if(e.st==='absorb'){sc=Math.max(.01,e.tm/.5);al=sc;}
 if(e.st==='fly'){k='e_ko';ctx.rotate((.55-e.tm)*7*S.p.f);al=Math.min(1,e.tm/.3);}
 else{const w=Math.sin(e.ph);bob=-Math.abs(w)*6;sy=1+w*.03;sx=1-w*.02;}
 ctx.globalAlpha=al;ctx.scale(sc,sc);
 shadow(0,0,30);
 ctx.translate(0,bob);
 spr(k,0,0,KE,k!=='e_ko',sx,sy);
 ctx.restore();
}
"""+s[b:]

a=s.index("function drawBoss(){"); b=s.index("/* ---------- HUD")
s=s[:a]+"""function drawBoss(){
 const b=S.boss;if(!b.on)return;
 const x=838,y=470,t=S.t;
 let k='b_idle';
 if(b.hp<=0)k='b_dead';else if(b.flash>0)k='b_hit';else if(b.atk>0)k='b_atk';
 const sc=.5,br=Math.sin(t*2.2)*.012;
 shadow(x,y,100);
 const jit=(b.atk>0&&!RM)?rnd(-2,2):0;
 spr(k,x+jit,y,sc,false,1-br,1+br);
 const bw=220,ty=y+40;
 txt('LA COLONNE INFERNALE',x,ty,'900 15px Montserrat',ORC,'center',NOIR);
 ctx.fillStyle='rgba(20,17,15,.9)';rr(x-bw/2,ty+8,bw,14,6);ctx.fill();ctx.strokeStyle=OR;ctx.lineWidth=2;ctx.stroke();
 ctx.fillStyle=OR;rr(x-bw/2+3,ty+11,Math.max(0,(bw-6)*b.hp/5),8,4);ctx.fill();
}
function drawDoor(){spr('door',860,472,.52,false);}
function drawGlass(o,c){
 const done=c.res>=0;const isSel=done&&c.opts[c.res]===o;
 shadow(o.x,o.y,34);
 spr(done&&o.ok?'g_good':'g_neutral',o.x,o.y,.5,false);
 const lh=22,w=170,h=o.lines.length*lh+14,x=o.x-w/2,y=o.y-86-h;
 let bg='rgba(20,17,15,.94)',bd=OR,col=BL;
 if(done&&o.ok){bg=OR;col=NOIR;bd=BL;}else if(isSel){bg=ROUGE;col=BL;bd=BL;}
 ctx.fillStyle=bg;rr(x,y,w,h,10);ctx.fill();ctx.strokeStyle=bd;ctx.lineWidth=3;ctx.stroke();
 o.lines.forEach((l,i)=>txt(l,o.x,y+24+i*lh,'700 18px Montserrat',col,'center'));
}

"""+s[b:]

a=s.index("ctx.fillStyle=NOIR;ctx.beginPath();ctx.arc(56,53,31,0,6.3);ctx.fill();"); b=s.index("txt('LE BARMAN'")
s=s[:a]+"""ctx.fillStyle=NOIR;ctx.beginPath();ctx.arc(56,53,31,0,6.3);ctx.fill();
 ctx.save();ctx.beginPath();ctx.arc(56,53,29,0,6.3);ctx.clip();if(IM.portrait&&IM.portrait.width)ctx.drawImage(IM.portrait,25,22,62,62);ctx.restore();
 ctx.strokeStyle=OR;ctx.lineWidth=4;ctx.beginPath();ctx.arc(56,53,31,0,6.3);ctx.stroke();
 """+s[b:]

MUSIC_JS='''
/* ---------- MUSIQUE ---------- */
const MUS=__MUS__;
const MA={};let curMus=null;
function music(k){
 curMus=k;
 for(const n of Object.keys(MUS)){
  if(!MA[n]){const a=new Audio();a.src=MUS[n];a.loop=true;a.preload='auto';a.volume=.32;MA[n]=a;}
  const a=MA[n];
  if(n===k&&!muted){const p=a.play();if(p&&p.catch)p.catch(()=>{});}
  else a.pause();
 }
}
function musicDuck(on){for(const n of Object.keys(MA))MA[n].volume=on?.12:.32;}
document.addEventListener('visibilitychange',()=>{if(document.hidden){for(const n of Object.keys(MA))MA[n].pause();}else if(curMus)music(curMus);});
'''.replace('__MUS__',json.dumps(MUS))
def rep(a,b):
    global s
    assert a in s,a[:50]
    s=s.replace(a,b,1)
rep("p.walk+=(dx||dy)?dt*11:0;","p.walk+=(dx||dy)?dt*11:0;p.mv=!!(dx||dy);")
rep("boss:{on:false,hp:5,flash:0,gone:false}","boss:{on:false,hp:5,flash:0,atk:0,gone:false},endPose:null")
rep("S.boss.flash=.18;","S.boss.flash=.5;")
rep("else{bad(20,o.x,o.y);}","else{bad(20,o.x,o.y);if(c.kind==='boss')S.boss.atk=.7;}")
rep("if(S.boss.flash>0)S.boss.flash-=dt;","if(S.boss.flash>0)S.boss.flash-=dt;if(S.boss.atk>0)S.boss.atk-=dt;")
rep("const res={score:pct","S.endPose=passed?'win':'ko';S.p.atk=0;\n const res={score:pct")
rep("setTimeout(()=>document.getElementById('ovEnd').classList.remove('hide'),600);","""const oe=document.getElementById('ovEnd');oe.style.backgroundImage='linear-gradient(90deg,rgba(20,17,15,0) 30%,rgba(20,17,15,.82) 55%),url('+ASSETS.img[passed?'end_ok':'end_ko']+')';
 setTimeout(()=>oe.classList.remove('hide'),RM?300:1800);""")
rep("document.getElementById('bStart').onclick=","""const bS=document.getElementById('bStart');
loadImages(()=>{buildTiles();const ot=document.getElementById('ovTitle');ot.classList.add('img');ot.style.backgroundImage='linear-gradient(180deg,rgba(20,17,15,.7) 0%,rgba(20,17,15,0) 30%,rgba(20,17,15,0) 70%,rgba(20,17,15,.8) 100%),url('+ASSETS.img.intro+')';document.getElementById('ovEnd').classList.add('img');bS.disabled=false;bS.textContent='Commencer';});
bS.onclick=""")
rep("let AC=null,muted=false;","let AC=null,muted=false;"+MUSIC_JS)
rep("if(ok){good('',o.x,o.y,c.kind","if(ok){good('',o.x,o.y-80,c.kind")
rep("else{bad(20,o.x,o.y);if(c.kind","else{bad(20,o.x,o.y-80);if(c.kind")
rep("function launch(){","function launch(){music('game');")
rep("bS.onclick=()=>{initAudio();","bS.onclick=()=>{initAudio();music('menu');")
rep("muted=!muted;document.getElementById('bSnd').style.opacity=muted?.45:1;","muted=!muted;document.getElementById('bSnd').style.opacity=muted?.45:1;music(curMus);")
rep("S.paused=!S.paused;}","S.paused=!S.paused;musicDuck(S.paused);}")
rep("if(passed)sfx('win');","music('menu');if(passed)sfx('win');")
open('template.html','w').write(s)
print(len(s)//1024,'Ko')
