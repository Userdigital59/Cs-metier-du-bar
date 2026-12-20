import asyncio, json, sys
from playwright.async_api import async_playwright
URL='file:///home/claude/game/Last_Call_CS_Bar_M03_Vodka.html'
BOT='''
async (mode)=>{
 const G=window.__csbar; const out={shots:[]};
 const kd=(c)=>window.dispatchEvent(new KeyboardEvent('keydown',{code:c,bubbles:true}));
 const ku=(c)=>window.dispatchEvent(new KeyboardEvent('keyup',{code:c,bubbles:true}));
 const held={};
 const hold=(c,on)=>{ if(on&&!held[c]){kd(c);held[c]=1;} if(!on&&held[c]){ku(c);held[c]=0;} };
 let steps=0, seen=new Set(); let prev=null; out.dbg=[]; let nA=0;
 while(steps<80000){
  const S=G.S; if(!S||S.mode==='ended')break; if(S.mode==='tuto'&&S.tuto.done){G.update(0.5);G.update(0.5);G.update(0.5);G.update(0.5);continue;}
  const p=S.p; let tx=null,ty=null,atk=false;
  if(S.mode==='tuto'){
   const T=S.tuto;
   if(T.e&&T.e.st==='walk'){const e=T.e;ty=e.y;
     if(T.i===1){tx=e.x;} else {tx=Math.min(e.x-60,880);const d=e.x-p.x;if(d>20&&d<88&&Math.abs(p.y-ty)<18&&p.f>0&&p.cd<=0)atk=true;}}
   else if(T.ch&&T.ch.res<0){const o=T.ch.opts.find(o=>o.ok);tx=o.x-55;ty=o.y;if(Math.abs(p.x-tx)<12&&Math.abs(p.y-ty)<10&&p.f>0&&p.cd<=0)atk=true;}
   out.tutoSeen=(out.tutoSeen||0)+0; out.tmax=Math.max(out.tmax||0,T.i+(T.done?1:0));
  } else if(S.mode==='wave'){
   const e=S.en.filter(e=>e.st==='walk').sort((a,b)=>a.x-b.x)[0];
   if(e&&e.x<W_RIGHT){ ty=e.y;
     const wrong = mode==='wrong';
     const wantTouch = wrong ? !e.c.t : e.c.t;   // wrong bot inverts
     if(wantTouch){ tx=e.x; }
     else { tx=Math.min(e.x-60,880); const d=e.x-p.x; if(d>20&&d<88&&Math.abs(p.y-ty)<18&&p.f>0&&p.cd<=0) atk=true; }
   }
  } else if(S.mode==='choice'&&S.choice.res<0){
   const c=S.choice; let o=c.opts.find(o=>o.ok); if(mode==='wrong')o=c.opts.find(o=>!o.ok);
   tx=o.x-55;ty=o.y; if(Math.abs(p.x-tx)<12&&Math.abs(p.y-ty)<10&&p.f>0&&p.cd<=0) atk=true;
  }
  hold('ArrowLeft',tx!==null&&p.x-tx>6);
  hold('ArrowRight',tx!==null&&tx-p.x>6 || (tx!==null&&Math.abs(tx-p.x)<=6&&p.f<0));
  hold('ArrowUp',ty!==null&&p.y-ty>5);
  hold('ArrowDown',ty!==null&&ty-p.y>5);
  if(atk){kd('Space');ku('Space');}
  prev=JSON.stringify({m:S.mode,px:p.x,py:p.y,pf:p.f,cd:p.cd,atk:p.atk,tx,ty,e:S.en.map(e=>[Math.round(e.x),Math.round(e.y),e.st,e.c.t])});
  G.update(0.016); steps++;
  if(S.answers.length>nA){ if(!S.answers[S.answers.length-1].ok) out.dbg.push(prev); nA=S.answers.length; }
  const key=S.mode+':'+(S.choice?S.choice.kind+S.choice.q.slice(0,8):'')+':'+S.steps;
  if(S.fb && !seen.has('fb'+S.steps) && out.shots.length<7 && [1,5,13,15,18,19].includes(S.steps)){seen.add('fb'+S.steps);G.render();out.shots.push({n:S.steps,mode:S.mode,url:document.getElementById('cv').toDataURL('image/png')});}
 }
 const S=G.S;
 out.miss=S.answers.filter(a=>!a.ok).map(a=>a.q.slice(0,50));out.final={mode:S.mode,steps:S.steps,rep:S.rep,score:S.score,answers:S.answers.length,right:S.answers.filter(a=>a.ok).length,result:window.CSBAR_RESULT,loops:steps};
 return out;
}
'''.replace('W_RIGHT','1080')
async def run(mode):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1100,'height':640})
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.on('console',lambda m:errs.append('console:'+m.text) if m.type=='error' else None)
        await pg.goto(URL); await pg.wait_for_timeout(800)
        await pg.screenshot(path=f'shot_title.png')
        await pg.click('#bStart'); await pg.wait_for_timeout(1500); await pg.screenshot(path='shot_video.png'); await pg.click('#bSkip'); await pg.wait_for_timeout(300)
        await pg.screenshot(path=f'shot_brief.png')
        await pg.screenshot(path='shot_go.png'); await pg.click('#bGo'); await pg.wait_for_timeout(400); await pg.screenshot(path='shot_tuto1.png')
        out=await pg.evaluate(BOT,mode)
        import base64
        for i,s in enumerate(out['shots']):
            open(f'shot_{mode}_{i}_{s["n"]}.png','wb').write(base64.b64decode(s['url'].split(',')[1]))
        await pg.wait_for_timeout(2600)
        await pg.screenshot(path=f'shot_{mode}_end.png')
        print('tuto max',out.get('tmax'));print(out.get('dbg'));print(mode,out['final']['right'],out['final']['rep'],out.get('miss'),errs)
        await b.close()
asyncio.run(run(sys.argv[1]))
