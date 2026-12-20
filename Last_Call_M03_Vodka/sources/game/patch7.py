import re
s=open('template.html').read()
def rep(a,b):
    global s
    assert a in s,'MISSING: '+a[:80]
    s=s.replace(a,b,1)

# 1. CSS tactile : remplace les anciennes règles .touch
a=s.index('.touch{display:none;position:absolute;'); b=s.index('#rotate{display:none')
s=s[:a]+""".touch{display:none;pointer-events:none;z-index:5;--b:clamp(44px,14vh,72px)}
.touch .pad{display:grid;grid-template-columns:repeat(3,var(--b));grid-template-rows:repeat(2,var(--b));gap:6px;pointer-events:auto}
.touch button{border-radius:50%;border:2px solid var(--or);background:rgba(20,17,15,.42);color:var(--or-clair);font:900 max(13px,2vh) 'Montserrat',sans-serif;touch-action:none;user-select:none;-webkit-user-select:none;padding:0}
.touch button.act{background:rgba(201,162,39,.45)}
.touch .atk{width:calc(var(--b)*1.7);height:calc(var(--b)*1.7);pointer-events:auto;background:rgba(201,162,39,.7);color:var(--noir)}
@media (pointer:coarse){
 body.play:not(.help) .touch{display:flex;position:fixed;left:0;right:0;bottom:1.5vh;padding:0 2vw;justify-content:space-between;align-items:flex-end}
 .ib{width:7%}
}
@media (pointer:coarse) and (orientation:portrait){
 body{flex-direction:column;justify-content:flex-start}
 body.play:not(.help) .touch{position:static;width:100%;padding:3vh 5vw;justify-content:space-between;align-items:center;--b:clamp(56px,13vw,96px)}
 .touch button{background:rgba(20,17,15,.85)}
}
#bFs{left:calc(872/960*100% - 2.3%);top:12%}
.tc{display:none}
@media (pointer:coarse){.kb{display:none}.tc{display:inline}}
"""+s[b:]

# 2. HTML : sortir le bloc .touch du stage
a=s.index('<div class="touch" id="touch">'); b=s.index('<div class="ov" id="ovTitle">')
touch=s[a:b].rstrip()
s=s[:a]+s[b:]
rep('<script>\n(()=>{',touch+'\n\n<script>\n(()=>{')
# bouton plein écran
rep('<button class="ib" id="bHelp"','<button class="ib" id="bFs" aria-label="Plein écran"><svg viewBox="0 0 24 24" width="58%" height="58%" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5" stroke="currentColor" stroke-width="2.4" fill="none" stroke-linecap="round"/></svg></button>\n  <button class="ib" id="bHelp"')
# textes aide clavier / tactile
rep('(Espace, J ou bouton FRAPPE).','<span class="kb">(Espace ou J)</span><span class="tc">(bouton FRAPPE)</span>.')
rep('Flèches ou Z Q S D pour bouger. P ou Échap : pause.','<span class="kb">Flèches ou Z Q S D pour bouger. P ou Échap : pause.</span><span class="tc">Croix à gauche pour bouger, bouton FRAPPE à droite. II : pause.</span>')

# 3. JS
rep("const NB='\\u00A0';","const NB='\\u00A0';\nconst TOUCH=matchMedia('(pointer:coarse)').matches;")
rep("s:'Approche-toi, puis Espace (ou J, ou bouton FRAPPE)'","s:TOUCH?'Approche-toi avec la croix, puis touche FRAPPE':'Approche-toi, puis Espace (ou J)'")
rep("s:'Marche dessus : flèches ou Z Q S D (ou la croix tactile)'","s:TOUCH?'Marche dessus avec la croix de gauche':'Marche dessus avec les flèches (ou Z Q S D)'")
rep("txt('P ou Échap pour reprendre',480,312","txt(TOUCH?'Touche II pour reprendre':'P ou Échap pour reprendre',480,312") if "txt('P ou Échap pour reprendre',480,312" in s else None
s=s.replace("'P ou Échap pour reprendre'","(TOUCH?'Touche II pour reprendre':'P ou Échap pour reprendre')")
# cartes plus grandes sur petit écran
rep("lines:wrap(c.q,252,'700 17px Montserrat')});\n   S.spawnT=6.2;","big:cv.clientWidth<820,lines:wrap(c.q,cv.clientWidth<820?296:252,cv.clientWidth<820?'700 20px Montserrat':'700 17px Montserrat')});\n   S.spawnT=6.2;")
rep("const lh=22,w=280,h=e.lines.length*lh+16;","const lh=e.big?26:22,w=e.big?334:280,h=e.lines.length*lh+16;")
rep("e.lines.forEach((l,i)=>txt(l,x+w/2,y+25+i*lh,'700 17px Montserrat',BL,'center'));","e.lines.forEach((l,i)=>txt(l,x+w/2,y+(e.big?27:25)+i*lh,e.big?'700 20px Montserrat':'700 17px Montserrat',BL,'center'));")
# classes body : play / help
rep("function loopBody(ts){","function loopBody(ts){\n  document.body.classList.toggle('play',!!(running&&S&&S.mode!=='ended'));")
rep("document.getElementById('bHelp').onclick=()=>{","document.getElementById('bHelp').onclick=()=>{document.body.classList.add('help');")
rep("document.getElementById('bHelpOk').onclick=()=>{","document.getElementById('bHelpOk').onclick=()=>{document.body.classList.remove('help');")
# plein écran
rep("/* bouton ? Consigne */","""/* plein écran */
const bFs=document.getElementById('bFs'),de=document.documentElement;
if(!(de.requestFullscreen||de.webkitRequestFullscreen))bFs.classList.add('hide');
bFs.onclick=()=>{try{if(document.fullscreenElement||document.webkitFullscreenElement){(document.exitFullscreen||document.webkitExitFullscreen).call(document);}else{const p=(de.requestFullscreen||de.webkitRequestFullscreen).call(de);if(screen.orientation&&screen.orientation.lock)Promise.resolve(p).then(()=>screen.orientation.lock('landscape')).catch(()=>{});}}catch(e){}};
/* bouton ? Consigne */""")
open('template.html','w').write(s);print('ok')
