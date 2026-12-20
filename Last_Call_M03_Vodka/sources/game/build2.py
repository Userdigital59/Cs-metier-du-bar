import base64,re,os,shutil,json
s=open('template.html').read()
f7=base64.b64encode(open('/home/claude/fonts/package/files/montserrat-latin-700-normal.woff2','rb').read()).decode()
f9=base64.b64encode(open('/home/claude/fonts/package/files/montserrat-latin-900-normal.woff2','rb').read()).decode()
s=s.replace('__F700__',f7).replace('__F900__',f9)
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
vid='data:video/mp4;base64,'+b64('/home/claude/intro/full.mp4')
g='data:audio/mpeg;base64,'+b64('/home/claude/audio/game.mp3'); m='data:audio/mpeg;base64,'+b64('/home/claude/audio/menu.mp3')
def sub(s,vsrc,gsrc,msrc):
    s=re.sub(r"const INTRO_SRC='[^']*';","const INTRO_SRC='"+vsrc+"';",s,count=1)
    s=re.sub(r"const MUS=\{.*?\};\n","const MUS="+json.dumps({'game':gsrc,'menu':msrc})+";\n",s,count=1,flags=re.S)
    return s
one=sub(s,vid,g,m)
open('Last_Call_CS_Bar_M03_Vodka.html','w').write(one)
open('check.js','w').write(re.findall(r'<script>(.*?)</script>',one,re.S)[-1])
# version SCORM : médias séparés
shutil.rmtree('scorm_src',ignore_errors=True);os.makedirs('scorm_src/assets')
shutil.copy('/home/claude/intro/full.mp4','scorm_src/assets/intro.mp4');shutil.copy('/home/claude/audio/game.mp3','scorm_src/assets/game.mp3');shutil.copy('/home/claude/audio/menu.mp3','scorm_src/assets/menu.mp3')
open('scorm_src/index.html','w').write(sub(s,'assets/intro.mp4','assets/game.mp3','assets/menu.mp3'))
print(len(one)//1024,'Ko seul /',os.path.getsize('scorm_src/index.html')//1024,'Ko index')
