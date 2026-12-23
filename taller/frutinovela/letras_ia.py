# letras_ia.py : solo subtitulos, una palabra a la vez (blancas con borde negro). Letra: Lilita One (licencia OFL)
import os
from PIL import ImageFont
_F={};_P=[]
def fu(t):
    if t not in _F:_F[t]=ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lilita.ttf'),t)
    return _F[t]
def palabras(M):
    if not _P:
        W=[w for g,_,_ in M.SUB for w in g]
        for i,(c,a,b) in enumerate(W):
            c=c.strip('¡¿…') or c;f=W[i+1][1] if i+1<len(W) else b+.3;_P.append((c.replace('...','').rstrip('.,'),a-.03,min(f-.03,b+.35)))
    return _P
def letras(im,t,M,C):
    W,H=im.size;dos=len(next((p for p in C.PLANOS if t<p['t1']),C.PLANOS[-1])['capas'])>1
    for c,a,b in palabras(M):
        if a<=t<b and c:
            T=118
            while fu(T).getlength(c)>W-160:T-=4
            M.texto(im,(W/2,960 if dos else 1335),c,fu(int(T*(.8+.2*M.pop(t,a,.12)))),(255,255,255,255),10,(0,0,0,255),6);break
