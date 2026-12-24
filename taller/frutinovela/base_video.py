# base_video.py : capitulos con escenas de video de IA. Coloca las frases en la linea de tiempo segun esc.json (OBRA=voces, ESC=escenas)
import json,os
_T=json.load(open(os.environ['OBRA']+'/tiempos.json'))['frases'];ESC=json.load(open(os.environ['ESC']+'/esc.json'));F=[None]*len(_T);PLANOS=[];t=0
for s in ESC:
    s['dur']=min(s['D'],s['fin']+s.get('cola',.12))
    for i,a,d in s['b']:
        f=_T[i];q=t+a-f['ini'];F[i]=dict(f,ini=t+a,fin=t+a+d,letras=[[l,x+q,y+q] for l,x,y in f['letras']])
    PLANOS.append(dict(t0=t,t1=t+s['dur'],z=(1,1),capas=()));t+=s['dur']
DUR=t;FPS=24;I=lambda i:F[i]['ini'];E=lambda i:F[i]['fin']
def pal(i,w):
    s=''.join(l[0] for l in F[i]['letras']).lower();return F[i]['letras'][s.index(w)][1]
