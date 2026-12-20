import base64,re
s=open('template.html').read()
def rep(a,b,cnt=1):
    global s
    assert a in s,'MISSING: '+a[:80]
    s=s.replace(a,b,cnt)

# ---------- CSS ----------
rep(".ov.hide{display:none}",".hide{display:none !important}\n.ov.hide{display:none}")
rep("#bPause{left:calc(872/960*100% - 2.3%)}","#bHelp{left:calc(924/960*100% - 2.3%);top:12%}#bPause{left:calc(872/960*100% - 2.3%)}")
rep("</style>","""#vCtl{position:absolute;left:2cqw;bottom:2cqw;display:flex;align-items:center;gap:1cqw;z-index:3}
#vCtl .btn{padding:.6cqw 1.6cqw;font-size:max(12px,1.4cqw);background:rgba(20,17,15,.7);color:var(--or-clair);border:2px solid var(--or)}
#vBar{width:20cqw;height:.7cqw;border-radius:9px;background:rgba(255,255,255,.2);overflow:hidden}#vBar i{display:block;height:100%;width:0;background:var(--or)}
#bSkipT{position:absolute;left:50%;transform:translateX(-50%);bottom:1.5%;z-index:4;padding:.5cqw 1.6cqw;font-size:max(11px,1.25cqw);background:rgba(20,17,15,.7)}
#ovHelp{z-index:6;background:rgba(20,17,15,.96)}
.rule .k{color:var(--or-clair);font-weight:700}
</style>""")

# ---------- HTML ----------
rep('<button class="ib" id="bPause" aria-label="Pause">','<button class="ib" id="bHelp" aria-label="Rappel de la consigne">?</button>\n  <button class="ib" id="bPause" aria-label="Pause">')
rep("""  <button class="btn ghost" id="bSkip" style="position:absolute;right:2cqw;bottom:2cqw;background:rgba(20,17,15,.6)">Passer</button>
  <button class="btn hide" id="bGo" style="position:absolute;left:50%;transform:translateX(-50%);bottom:2.4cqw">Lancer le service</button>""",
"""  <div id="vCtl"><button class="btn ghost" id="bPlay" aria-label="Pause de la vidéo">II Pause</button><div id="vBar" aria-hidden="true"><i id="vBarI"></i></div></div>
  <button class="btn ghost" id="bSkip" style="position:absolute;right:2cqw;bottom:2cqw;background:rgba(20,17,15,.6)">Passer</button>
  <button class="btn hide" id="bGo" style="position:absolute;right:2cqw;bottom:2cqw">S’entraîner</button>""")
rep('<div class="ov hide" id="ovEnd">','''<div class="ov hide" id="ovHelp" role="dialog" aria-label="Rappel de la consigne">
   <h2>Le rappel de la consigne</h2>
   <div class="rules">
    <div class="rule faux"><b>FAUX</b>Une affirmation fausse arrive : <span class="k">frappe-la</span> (Espace, J ou bouton FRAPPE).</div>
    <div class="rule vrai"><b>VRAI</b>Une affirmation vraie arrive : <span class="k">marche dessus</span> pour la valider.</div>
    <div class="rule"><b>PORTE ET BOSS</b>Trois verres s’affichent : <span class="k">frappe celui de la bonne réponse</span>.</div>
    <div class="rule"><b>COMMANDES</b>Flèches ou Z Q S D pour bouger. P ou Échap : pause.</div>
   </div>
   <p class="big" style="font-size:max(14px,1.7cqw)">Objectif : 50 % de bonnes réponses et une réputation au-dessus de zéro.</p>
   <button class="btn" id="bHelpOk">Reprendre</button>
  </div>

  <button class="btn ghost hide" id="bSkipT">Passer l’entraînement</button>

  <div class="ov hide" id="ovEnd">''')

# ---------- STATE : claims mélangées + rattrapage ----------
rep("en:[],parts:[],fl:[],spawnT:2.2,ci:0,waveEnd:0,","en:[],parts:[],fl:[],spawnT:2.2,ci:0,waveEnd:0,claims:shuffle(CLAIMS),retry:false,rAns:[],banner:null,tuto:null,")
rep("hint:9};","hint:14};")
rep("if(S.spawnT<=0&&S.ci<CLAIMS.length){\n   const c=CLAIMS[S.ci++];","if(S.spawnT<=0&&S.ci<S.claims.length){\n   const c=S.claims[S.ci++];")
rep("if(S.ci>=CLAIMS.length&&S.en.length===0){S.waveEnd+=dt;if(S.waveEnd>1.2){S.waveEnd=0;next();}}",
"""if(S.ci>=S.claims.length&&S.en.length===0){S.waveEnd+=dt;if(S.waveEnd>1.2){S.waveEnd=0;
     const miss=S.retry?[]:S.answers.filter(a=>!a.ok&&a.c).map(a=>a.c);
     if(!S.retry&&miss.length){S.retry=true;S.claims=shuffle(miss);S.ci=0;S.spawnT=3.2;S.banner={a:'SECONDE CHANCE',b:'Les affirmations ratées reviennent : pas de points, pas de pénalité',t:3};}
     else next();}}""")
# bannière (réutilise le rendu intro)
rep("if(S.fb){S.fb.t-=dt;if(S.fb.t<=0)S.fb=null;}","if(S.fb){S.fb.t-=dt;if(S.fb.t<=0)S.fb=null;}\n  if(S.banner){S.banner.t-=dt;if(S.banner.t<=0)S.banner=null;}")
rep("if(S.mode==='intro'){ctx.fillStyle='rgba(20,17,15,.78)';ctx.fillRect(0,190,W,130);txt(S.intro.a,480,252,'900 40px Montserrat',ORC,'center');txt(S.intro.b,480,292,'700 22px Montserrat',BL,'center');}",
"""if(S.mode==='intro'){ctx.fillStyle='rgba(20,17,15,.78)';ctx.fillRect(0,190,W,130);txt(S.intro.a,480,252,'900 40px Montserrat',ORC,'center');txt(S.intro.b,480,292,'700 22px Montserrat',BL,'center');}
   if(S.banner&&S.mode==='wave'){ctx.fillStyle='rgba(20,17,15,.82)';ctx.fillRect(0,200,W,110);txt(S.banner.a,480,252,'900 38px Montserrat',ORC,'center');txt(S.banner.b,480,288,'700 20px Montserrat',BL,'center');}
   if(S.mode==='tuto')drawTuto();""")
# résolution : en rattrapage, ni points ni pénalité
rep("if(ok)good('',e.x,e.y,100);else bad(dmg,e.x,e.y);\n S.answers.push({ok,q:c.q,e:c.e});",
"""if(S.retry){S.rAns.push({ok,q:c.q,e:c.e});if(ok){burst(e.x,e.y-50,16,ORC);sfx('good');}else sfx('bad');title='Seconde chance : '+(ok?'bien vu !':'à retenir');}
  else{if(ok)good('',e.x,e.y,100);else bad(dmg,e.x,e.y);S.answers.push({ok,q:c.q,e:c.e,c});}""")
rep("S.fb={ok,title,msg:c.e,t:3.4};\n}\nfunction pickChoice","S.fb={ok,title,msg:c.e,t:3.4};\n}\nfunction pickChoice")

# ---------- FIN : À retenir + rattrapage ----------
rep("const res={score:pct,raw:right,max:TOTAL,passed,points:S.score,reputation:S.rep};",
    "const rOk=S.rAns.filter(a=>a.ok).length;\n  const res={score:pct,raw:right,max:TOTAL,passed,points:S.score,reputation:S.rep,retryOk:rOk,retryTotal:S.rAns.length};")
rep("const miss=S.answers.filter(a=>!a.ok);","""const rec=document.createElement('div');rec.innerHTML='<b>À retenir :</b> broyage des grains, fermentation (environ 8'+NB+'% VA), distillation en trois colonnes (96-98'+NB+'% VA), filtration charbon et quartz, réduction à l’eau pure (environ 40'+NB+'% VA).';box.appendChild(rec);
  if(S.rAns.length){const r2=document.createElement('div');r2.innerHTML='<b>Seconde chance :</b> '+rOk+' / '+S.rAns.length+' reprises réussies.';box.appendChild(r2);}
  const miss=S.answers.filter(a=>!a.ok);""")
rep("if(!miss.length&&!dead){","if(!miss.length&&!dead){")

# ---------- TUTO JOUABLE ----------
tuto = r"""
/* ---------- TUTO JOUABLE ---------- */
const TSTEPS=[
 {k:'faux',h:'ÉTAPE 1/3 · Frappe l’affirmation FAUSSE',s:'Approche-toi, puis Espace (ou J, ou bouton FRAPPE)',claim:'ENTRAÎNEMENT : cette affirmation est FAUSSE.'},
 {k:'vrai',h:'ÉTAPE 2/3 · Valide l’affirmation VRAIE',s:'Marche dessus : flèches ou Z Q S D (ou la croix tactile)',claim:'ENTRAÎNEMENT : cette affirmation est VRAIE.'},
 {k:'verre',h:'ÉTAPE 3/3 · Frappe le bon verre',s:'Trois réponses : frappe le verre « Bonne réponse »'}
];
function tutoGame(){
 newGame();S.mode='tuto';S.hint=0;S.queue=[];
 S.tuto={i:0,adv:0,cool:0,e:null,ch:null,done:false};
 document.getElementById('bSkipT').classList.remove('hide');
 tutoStep();
}
function tutoStep(){
 const T=S.tuto,st=TSTEPS[T.i];S.fb=null;T.adv=0;S.p.x=150;S.p.y=465;
 if(st.k==='verre'){
  const xs=[250,430,610];const o=shuffle([{t:'Bonne réponse',ok:true},{t:'Mauvaise réponse',ok:false},{t:'Mauvaise réponse',ok:false}]);
  T.e=null;T.ch={res:-1,opts:o.map((q,i)=>({t:q.t,ok:q.ok,x:xs[i],y:470,lines:wrap(q.t,150,'700 18px Montserrat')}))};
 } else {
  T.ch=null;T.e={x:W+60,y:rnd(430,480),c:st,st:'walk',tm:0,ph:0,lines:wrap(st.claim,252,'700 17px Montserrat')};S.en=[T.e];
 }
}
function tutoOk(){const T=S.tuto;T.adv=1.7;S.fb={ok:true,title:'Bravo !',msg:T.i<2?'Étape réussie. Pas de points ici : c’est de l’entraînement.':'Tu sais tout faire. Le vrai service commence.',t:2.4};sfx('good');}
function tutoWrong(msg){const T=S.tuto;if(T.cool>0)return;T.cool=2;S.fb={ok:false,title:'Pas tout à fait',msg,t:2.4};sfx('bad');}
function tutoUpdate(dt,active,x0,x1){
 const T=S.tuto,p=S.p;if(T.cool>0)T.cool-=dt;
 if(T.i<2)S.scroll+=(RM?10:30)*dt;
 if(T.adv>0){T.adv-=dt;if(T.adv<=0){if(T.i<2){T.i++;tutoStep();}else if(!T.done){T.done=true;T.fin=2.2;S.fb=null;}}}
 if(T.done){T.fin-=dt;if(T.fin<=0)startReal();return;}
 const e=T.e;
 if(e){
  if(e.st==='walk'){
   if(e.x>650)e.x-=80*dt;e.ph+=dt*9;
   if(active&&!p.hit.has(e)&&e.x>x0-18&&e.x<x1+18&&Math.abs(e.y-p.y)<30){p.hit.add(e);S.stop=.06;sfx('hit');burst(e.x,e.y-50,8,BL);
    if(T.i===0){e.st='fly';e.tm=.55;tutoOk();}else tutoWrong('Cette affirmation est VRAIE : ne la frappe pas, marche dessus.');}
   else if(T.adv<=0&&Math.abs(e.x-p.x)<38&&Math.abs(e.y-p.y)<24){
    if(T.i===1){e.st='absorb';e.tm=.5;tutoOk();}else tutoWrong('Cette affirmation est FAUSSE : frappe-la (Espace) au lieu de marcher dessus.');}
  } else if(e.st==='fly'){e.tm-=dt;e.x+=p.f*340*dt;e.y-=Math.sin(e.tm*6)*60*dt;}
  else if(e.st==='absorb'){e.tm-=dt;}
  S.en=S.en.filter(q=>!((q.st==='fly'||q.st==='absorb')&&q.tm<=0));
 }
 if(T.ch&&T.ch.res<0&&active){
  T.ch.opts.forEach((o,i)=>{if(T.ch.res<0&&!p.hit.has(o)&&o.x>x0-30&&o.x<x1+30&&Math.abs(o.y-p.y)<45){p.hit.add(o);S.stop=.06;sfx('hit');burst(o.x,o.y-40,8,BL);
   if(o.ok){T.ch.res=i;tutoOk();}else tutoWrong('Ce n’est pas la bonne réponse : cherche le verre « Bonne réponse ».');}});
 }
}
function drawTuto(){
 const T=S.tuto;if(!T)return;
 if(T.done){ctx.fillStyle='rgba(20,17,15,.82)';ctx.fillRect(0,200,W,110);txt('TU ES PRÊT !',480,256,'900 42px Montserrat',ORC,'center');txt('Le vrai service commence : 50 % de bonnes réponses pour réussir',480,292,'700 20px Montserrat',BL,'center');return;}
 if(S.fb)return;
 const st=TSTEPS[T.i];const hl=wrap(st.h,800,'900 24px Montserrat'),sl=wrap(st.s,800,'700 19px Montserrat');
 const h=hl.length*30+sl.length*25+18;
 ctx.fillStyle='rgba(20,17,15,.94)';rr(60,104,840,h,12);ctx.fill();ctx.strokeStyle=OR;ctx.lineWidth=3;ctx.stroke();
 hl.forEach((l,i)=>txt(l,480,134+i*30,'900 24px Montserrat',ORC,'center'));
 sl.forEach((l,i)=>txt(l,480,134+hl.length*30+i*25-2,'700 19px Montserrat',BL,'center'));
}
function startReal(){document.getElementById('bSkipT').classList.add('hide');music('game');newGame();running=true;next();}
"""
rep("/* ---------- FIN ---------- */",tuto+"\n/* ---------- FIN ---------- */")
# branchement update / render
rep("else if(S.mode==='intro'){S.intro.t-=dt;","else if(S.mode==='tuto'){tutoUpdate(dt,active,x0,x1);}\n  else if(S.mode==='intro'){S.intro.t-=dt;")
rep("if(S.mode==='choice'||S.mode==='intro'){if(S.boss.on)drawBoss();else drawDoor();}","if(S.mode==='choice'||S.mode==='intro'||(S.mode==='tuto'&&S.tuto.ch)){if(S.boss.on)drawBoss();else drawDoor();}")
rep("if(S.choice&&S.mode==='choice')S.choice.opts.forEach(o=>list.push({y:o.y,f:()=>drawGlass(o,S.choice)}));",
    "if(S.choice&&S.mode==='choice')S.choice.opts.forEach(o=>list.push({y:o.y,f:()=>drawGlass(o,S.choice)}));\n   if(S.mode==='tuto'&&S.tuto&&S.tuto.ch)S.tuto.ch.opts.forEach(o=>list.push({y:o.y,f:()=>drawGlass(o,S.tuto.ch)}));")
# attaque autorisée en tuto
rep("(S.mode==='wave'||S.mode==='choice')){p.atk=.24","(S.mode==='wave'||S.mode==='choice'||S.mode==='tuto')){p.atk=.24")
# cartes : feedback tuto utilise S.fb (drawFeedback) ; hint wave inchangé

# ---------- VIDÉO : contrôles + enchaînement ----------
rep("function showGo(){bGo.classList.remove('hide');bSkip.classList.add('hide');bGo.focus();}",
"""const bPlay=document.getElementById('bPlay'),vBarI=document.getElementById('vBarI');
function showGo(){bGo.classList.remove('hide');bSkip.classList.add('hide');bGo.focus();}
bPlay.onclick=()=>{if(vI.paused){vI.play();bPlay.textContent='II Pause';bPlay.setAttribute('aria-label','Pause de la vidéo');}else{vI.pause();bPlay.textContent='▶ Lecture';bPlay.setAttribute('aria-label','Reprendre la vidéo');}};
vI.addEventListener('timeupdate',()=>{if(vI.duration)vBarI.style.width=(100*vI.currentTime/vI.duration)+'%';});""")
rep("vI.ontimeupdate=()=>{if(vI.duration&&vI.currentTime>=vI.duration-5.4)showGo();};","")
rep("if(vI.duration)vI.currentTime=Math.max(0,vI.duration-5.2);showGo();music('menu');};","if(vI.duration)vI.currentTime=Math.max(0,vI.duration-.3);showGo();music('menu');};")
rep("object-fit:cover","object-fit:contain")
# launch = tuto ; rejouer = direct
rep("function launch(){try{vI.pause();}catch(e){}music('game');document.getElementById('ovVideo').classList.add('hide');document.getElementById('ovEnd').classList.add('hide');newGame();running=true;next();}",
"""function launch(){try{vI.pause();}catch(e){}music('game');document.getElementById('ovVideo').classList.add('hide');document.getElementById('ovEnd').classList.add('hide');running=true;tutoGame();}
function replay(){document.getElementById('ovEnd').classList.add('hide');startReal();}""")
rep("document.getElementById('bAgain').onclick=launch;","""document.getElementById('bAgain').onclick=replay;
document.getElementById('bSkipT').onclick=startReal;
/* bouton ? Consigne */
const ovHelp=document.getElementById('ovHelp');let helpWas=false;
document.getElementById('bHelp').onclick=()=>{if(S&&running&&S.mode!=='ended'){helpWas=S.paused;S.paused=true;}ovHelp.classList.remove('hide');document.getElementById('bHelpOk').focus();};
document.getElementById('bHelpOk').onclick=()=>{ovHelp.classList.add('hide');if(S&&running&&S.mode!=='ended')S.paused=helpWas;};""")
rep("window.__csbar={get S(){return S;},launch,update,render,TOTAL};","window.__csbar={get S(){return S;},launch,startReal,update,render,TOTAL};")
open('template.html','w').write(s)
print('ok',len(s)//1024)
