import numpy as np, json, base64, io, sys
from PIL import Image, ImageFilter
from scipy import ndimage
U='/mnt/user-data/uploads/'
def load(i): return Image.open(f'{U}{i}-image.jpg').convert('RGB')

def bg_mask(im, thr=240):
    a=np.asarray(im).astype(int)
    white=(a.min(axis=2)>=thr)
    lab,n=ndimage.label(white)   # 4-connectivity
    border=set(lab[0,:])|set(lab[-1,:])|set(lab[:,0])|set(lab[:,-1]); border.discard(0)
    return np.isin(lab,list(border))

def pockets(im,bg,thr=240,ero=2,greyfrac=.10):
    a=np.asarray(im).astype(int)
    white=(a.min(axis=2)>=thr)&~bg
    br=a.mean(axis=2); sat=(a.max(axis=2)-a.min(axis=2))/np.maximum(a.max(axis=2),1)
    grey=(br>=130)&(br<=228)&(sat<.15)
    thick=ndimage.binary_erosion(white,iterations=ero)
    lab,n=ndimage.label(white)
    keep_ids=np.unique(lab[thick]); keep_ids=keep_ids[keep_ids>0]
    out=bg.copy()
    objs=ndimage.find_objects(lab)
    for k in keep_ids:
        sl=objs[k-1]
        comp=(lab[sl]==k)
        ys0=max(0,sl[0].start-4); ys1=min(a.shape[0],sl[0].stop+4); xs0=max(0,sl[1].start-4); xs1=min(a.shape[1],sl[1].stop+4)
        full=np.zeros((ys1-ys0,xs1-xs0),bool); full[sl[0].start-ys0:sl[0].stop-ys0, sl[1].start-xs0:sl[1].stop-xs0]=comp
        ring=ndimage.binary_dilation(full,iterations=3)&~full
        g=grey[ys0:ys1,xs0:xs1]
        if ring.sum()>0 and g[ring].mean()>=greyfrac:
            out[ys0:ys1,xs0:xs1]|=ndimage.binary_dilation(full,iterations=1)&(a[ys0:ys1,xs0:xs1].min(axis=2)>=225)
    # passe 2 : slivers blancs encore enclos (ne touchent plus le fond)
    near=ndimage.binary_dilation(out,iterations=5)
    white2=(a.min(axis=2)>=thr)&~out
    lab2,n2=ndimage.label(white2)
    for k,sl in enumerate(ndimage.find_objects(lab2),1):
        comp=(lab2[sl]==k)
        if comp.sum()<60: continue
        ys0=max(0,sl[0].start-4); ys1=min(a.shape[0],sl[0].stop+4); xs0=max(0,sl[1].start-4); xs1=min(a.shape[1],sl[1].stop+4)
        full=np.zeros((ys1-ys0,xs1-xs0),bool); full[sl[0].start-ys0:sl[0].stop-ys0, sl[1].start-xs0:sl[1].stop-xs0]=comp
        if (full&near[ys0:ys1,xs0:xs1]).any(): continue
        ring=ndimage.binary_dilation(full,iterations=3)&~full
        g=grey[ys0:ys1,xs0:xs1]
        if ring.sum()>0 and g[ring].mean()>=.10:
            out[ys0:ys1,xs0:xs1]|=ndimage.binary_dilation(full,iterations=1)&(a[ys0:ys1,xs0:xs1].min(axis=2)>=225)
    return out

def cutout(i, scale, thr=240, with_pockets=False):
    im=load(i); bg=bg_mask(im,thr)
    if with_pockets: bg=pockets(im,bg,thr)
    subj=~bg
    # retirer les petits îlots de bruit (< 40 px)
    lab,n=ndimage.label(subj,structure=np.ones((3,3)))
    sizes=ndimage.sum(subj,lab,range(1,n+1))
    keep=np.zeros(n+1,bool); keep[1:]=sizes>=40
    subj=keep[lab]
    # bord doux
    m=Image.fromarray((subj*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    ys,xs=np.where(subj); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    pad=3
    box=(max(0,x0-pad),max(0,y0-pad),min(im.width,x1+pad),min(im.height,y1+pad))
    rgba=im.convert('RGBA'); rgba.putalpha(m)
    rgba=rgba.crop(box)
    sm=subj[box[1]:box[3],box[0]:box[2]]
    # ancre X = centroïde des 25 % de rangées du bas
    h=sm.shape[0]; low=sm[int(h*.75):,:]; cx=np.where(low)[1].mean()
    w2,h2=int(rgba.width*scale),int(rgba.height*scale)
    rgba=rgba.resize((w2,h2),Image.LANCZOS)
    return rgba,{'w':w2,'h':h2,'ax':round(cx*scale,1)}

def webp(img,q=82):
    b=io.BytesIO(); img.save(b,'WEBP',quality=q,method=6,alpha_quality=92); return b.getvalue()

assets={}; meta={}
def add_sprite(key,i,scale,thr=240,wp=False):
    img,m=cutout(i,scale,thr,wp); data=webp(img); assets[key]=data; meta[key]=m
    img.save(f'/home/claude/assets/out/{key}.png')
    print(f'{key:12s} {m} {len(data)//1024}Ko')
    return img,m

# héros (correspondance réelle : les noms de fichiers étaient décalés)
add_sprite('p_walk1','b899a06c',.4)
_,_m=cutout('6d65c53d',1.0)
add_sprite('p_walk2','6d65c53d',426/_m['h']*1.0 if False else 426/ cutout('6d65c53d',1.0)[0].height)
add_sprite('p_guard','2fe652dd',.4)
add_sprite('p_punch','6afccf58',.4)
add_sprite('p_hurt','352edaf9',.4)
add_sprite('p_win','703f144c',.4)
add_sprite('p_ko','72070805',.4)
# ennemi
add_sprite('e_walk','1a355c7e',.3)
add_sprite('e_walk2','ecc0a345',211/cutout('ecc0a345',1.0)[0].height)
add_sprite('e_ko','dd6cca70',.3)
# boss
add_sprite('b_idle','44efd146',.5,240,True)
add_sprite('b_atk','0899f27c',.5,240,True)
add_sprite('b_hit','4af50fb6',.5,240,True)
add_sprite('b_dead','1d2d7552',.5,240,True)
# verres, porte
add_sprite('g_neutral','54776dce',.22)
add_sprite('g_good','dbb6662f',.22)
add_sprite('door','2bde2404',.5)

# portrait HUD (tête du héros, d'après la pose de garde)
g=cutout('2fe652dd',1.0)[0]
a=np.asarray(g)[:,:,3]>40
H=a.shape[0]; top=a[:int(H*.18),:]; hx=np.where(top)[1].mean(); ys=np.where(a.any(axis=1))[0][0]
side=int(H*.30); x0=int(hx-side/2); y0=int(ys+H*.0)
crop=g.crop((x0,y0,x0+side,y0+side)).resize((128,128),Image.LANCZOS)
assets['portrait']=webp(crop,85); meta['portrait']={'w':128,'h':128,'ax':64}
crop.save('/home/claude/assets/out/portrait.png')

# décors opaques / clés
def key_top(i, tol=14):
    im=load(i); a=np.asarray(im).astype(int)
    ref=a[3:12,3:12].reshape(-1,3).mean(axis=0)
    near=(np.abs(a-ref).sum(axis=2)<=tol*3)
    lab,n=ndimage.label(near)
    top=set(lab[0,:])-{0}
    mask=np.isin(lab,list(top))
    return im,mask
# ciel (opaque)
sky=load('619c1470').resize((1280,720),Image.LANCZOS); assets['sky']=webp(sky,80); meta['sky']={'w':1280,'h':720}
# façades : on retire le noir du haut, on coupe sous les portes
im,mask=key_top('e0041eaa')
rgba=im.convert('RGBA'); al=Image.fromarray((~mask*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)); rgba.putalpha(al)
ys=np.where((~mask).any(axis=1))[0]; top=ys[0]
fac=rgba.crop((0,top,1344,650)); 
fac=fac.resize((int(fac.width*.75),int(fac.height*.75)),Image.LANCZOS); assets['facades']=webp(fac,80); meta['facades']={'w':fac.width,'h':fac.height}
print('facades top',top,fac.size)
# trottoir : on retire le noir du haut
im,mask=key_top('97c01eeb')
rgba=im.convert('RGBA'); al=Image.fromarray((~mask*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)); rgba.putalpha(al)
ys=np.where((~mask).any(axis=1))[0]; top=ys[0]
tro=rgba.crop((0,top,1344,min(756,top+330)))
tro=tro.resize((int(tro.width*.75),int(tro.height*.75)),Image.LANCZOS); assets['ground']=webp(tro,80); meta['ground']={'w':tro.width,'h':tro.height}
print('ground top',top,tro.size)
# écrans (intro / fins)
for key,i in [('intro','e3c7da3f'),('end_ok','aea7eb63'),('end_ko','ae60e99c')]:
    im=load(i).resize((1280,720),Image.LANCZOS); assets[key]=webp(im,76); meta[key]={'w':1280,'h':720}

tot=0
for k,v in assets.items():
    tot+=len(v)
print('TOTAL',tot//1024,'Ko')
js={k:'data:image/webp;base64,'+base64.b64encode(v).decode() for k,v in assets.items()}
json.dump({'img':js,'meta':meta},open('/home/claude/assets/assets.json','w'))
json.dump(meta,open('/home/claude/assets/meta.json','w'),indent=1)
