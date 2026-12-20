import base64,re
s=open('template.html').read()
def rep(a,b):
    global s
    assert a in s,'MISSING: '+a[:70]
    s=s.replace(a,b,1)
vid='data:video/mp4;base64,'+base64.b64encode(open('/home/claude/intro/full.mp4','rb').read()).decode()
# 1. supprime l'ancien briefing HTML et l'ancien bloc vidéo
a=s.index('<div class="ov hide" id="ovVideo"'); b=s.index('<div class="ov hide" id="ovEnd">')
s=s[:a]+'''<div class="ov hide" id="ovVideo" style="padding:0;background:#000;gap:0;overflow:hidden">
  <video id="vIntro" playsinline preload="auto" aria-label="Introduction : mise en situation et consignes" style="width:100%;height:100%;object-fit:cover"></video>
  <button class="btn ghost" id="bSkip" style="position:absolute;right:2cqw;bottom:2cqw;background:rgba(20,17,15,.6)">Passer</button>
  <button class="btn hide" id="bGo" style="position:absolute;left:50%;transform:translateX(-50%);bottom:2.4cqw">Lancer le service</button>
 </div>

 '''+s[b:]
# 2. nouvelle logique JS
a=s.index("const INTRO_SRC='"); b=s.index("document.getElementById('bGo').onclick=launch;")
s=s[:a]+"""const INTRO_SRC='__VID__';
const vI=document.getElementById('vIntro'),bSkip=document.getElementById('bSkip'),bGo=document.getElementById('bGo');
function showGo(){bGo.classList.remove('hide');bSkip.classList.add('hide');bGo.focus();}
function playIntro(){
 document.getElementById('ovVideo').classList.remove('hide');
 if(!vI.getAttribute('src'))vI.src=INTRO_SRC;
 vI.muted=false;vI.volume=1;
 vI.onended=()=>{showGo();music('menu');};
 vI.onerror=()=>{showGo();music('menu');};
 vI.ontimeupdate=()=>{if(vI.duration&&vI.currentTime>=vI.duration-5.4)showGo();};
 if(RM){vI.onloadedmetadata=()=>{vI.currentTime=Math.max(0,vI.duration-.2);showGo();music('menu');};return;}
 try{vI.currentTime=0;}catch(e){}
 const p=vI.play();if(p&&p.catch)p.catch(()=>{vI.muted=true;const q=vI.play();if(q&&q.catch)q.catch(()=>{showGo();music('menu');});});
 bSkip.focus();
}
bSkip.onclick=()=>{vI.muted=true;if(vI.duration)vI.currentTime=Math.max(0,vI.duration-5.2);showGo();music('menu');};
bS.onclick=()=>{initAudio();document.getElementById('ovTitle').classList.add('hide');playIntro();};
function launch(){try{vI.pause();}catch(e){}music('game');document.getElementById('ovVideo').classList.add('hide');document.getElementById('ovEnd').classList.add('hide');newGame();running=true;next();}
""".replace('__VID__',vid)+s[b:]
open('template.html','w').write(s)
print(len(s)//1024,'Ko')
