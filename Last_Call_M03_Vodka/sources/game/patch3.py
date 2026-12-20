s=open('template.html').read()
def rep(a,b):
    global s
    assert a in s,'MISSING: '+a[:70]
    s=s.replace(a,b,1)

# 1. boucle de rendu qui ne meurt jamais
rep("function loop(ts){","function loop(ts){try{loopBody(ts);}catch(err){console.error(err);}requestAnimationFrame(loop);}\nfunction loopBody(ts){")
rep("render();requestAnimationFrame(loop);\n}","render();\n}")
rep(" strip(TILE.sky,sc*.04,0);"," if(!TILE.sky)return;\n strip(TILE.sky,sc*.04,0);")
rep("const im=IM[k],m=MT[k];if(!im||!im.width)return;","const im=IM[k],m=MT[k];if(!im||!im.width||!m)return;")
rep("function mirror(im,w,h){","function mirror(im,w,h){if(!im||!im.width){const e=document.createElement('canvas');e.width=w*2;e.height=h;return e;}")

# 2. bulles plus petites et jamais superposées
rep("lines:wrap(c.q,300,'700 19px Montserrat')","lines:wrap(c.q,252,'700 17px Montserrat')")
rep("S.spawnT=5.4;","S.spawnT=6.2;")
a=s.index("function drawCard(e){"); b=s.index("function drawBoss(){")
s=s[:a]+"""function drawCards(){
 const placed=[];
 S.en.filter(e=>!(e.st==='fly'||e.st==='absorb'||e.st==='gone')).sort((p,q)=>p.x-q.x).forEach(e=>{
  const lh=22,w=280,h=e.lines.length*lh+16;
  const x=clamp(e.x-w/2,6,W-w-6);let y=e.y-100-h;
  for(let t=0;t<4;t++){const hit=placed.find(r=>x<r.x+r.w+8&&x+w+8>r.x&&y<r.y+r.h+8&&y+h+8>r.y);if(!hit)break;y=hit.y-h-10;}
  y=Math.max(y,108);placed.push({x,y,w,h});
  ctx.fillStyle='rgba(20,17,15,.94)';rr(x,y,w,h,12);ctx.fill();ctx.strokeStyle=OR;ctx.lineWidth=3;ctx.stroke();
  const ax=clamp(e.x,x+20,x+w-20);ctx.beginPath();ctx.moveTo(ax-8,y+h);ctx.lineTo(e.x,Math.min(e.y-96,y+h+14));ctx.lineTo(ax+8,y+h);ctx.fillStyle='rgba(20,17,15,.94)';ctx.fill();
  e.lines.forEach((l,i)=>txt(l,x+w/2,y+25+i*lh,'700 17px Montserrat',BL,'center'));
 });
}
"""+s[b:]
rep("S.en.forEach(drawCard);","drawCards();")

# 3. briefing en 2 slides
a=s.index('<div class="ov hide" id="ovBrief">'); b=s.index('<div class="ov hide" id="ovEnd">')
s=s[:a]+"""<div class="ov hide" id="ovBrief">
  <div class="slide" id="bs1">
   <p class="kicker">Règle n°1 · 1/2</p>
   <h2>Vrai ou faux ?</h2>
   <div class="duo">
    <div class="duocard faux"><b>FAUX</b><span>Frappe-le</span></div>
    <div class="duocard vrai"><b>VRAI</b><span>Marche dessus</span></div>
   </div>
   <button class="btn" id="bNext">Suivant</button>
  </div>
  <div class="slide hide" id="bs2">
   <p class="kicker">Règle n°2 · 2/2</p>
   <h2>Porte du bar et boss</h2>
   <p class="big">Frappe le bon verre.</p>
   <p class="keys">Flèches ou Z Q S D pour bouger · Espace pour frapper</p>
   <button class="btn" id="bGo">Lancer le service</button>
  </div>
 </div>

 """+s[b:]
rep(".btn:disabled{",""".slide{display:flex;flex-direction:column;align-items:center;gap:2cqw}.slide.hide{display:none}
.duo{display:flex;gap:3cqw}
.duocard{border:3px solid var(--or);border-radius:1.6cqw;padding:2cqw 3.4cqw;display:flex;flex-direction:column;gap:.6cqw;align-items:center;background:rgba(20,17,15,.7)}
.duocard b{font-size:max(20px,3.4cqw);padding:.2cqw 1.4cqw;border-radius:.8cqw;color:#fff}
.duocard.faux b{background:var(--rouge-err)}.duocard.vrai b{background:var(--vert-ok)}
.duocard span{font-weight:900;font-size:max(14px,2.1cqw);color:var(--blanc)}
p.big{font-weight:900;font-size:max(16px,2.6cqw);color:var(--blanc)}
p.keys{font-size:max(12px,1.5cqw);color:var(--or-clair)}
.btn:disabled{""")
rep("document.getElementById('bGo').focus();};","document.getElementById('bNext').focus();};\ndocument.getElementById('bNext').onclick=()=>{document.getElementById('bs1').classList.add('hide');document.getElementById('bs2').classList.remove('hide');document.getElementById('bGo').focus();};")
rep("function launch(){music('game');","function launch(){music('game');document.getElementById('bs2').classList.add('hide');document.getElementById('bs1').classList.remove('hide');")
open('template.html','w').write(s)
print('ok')
