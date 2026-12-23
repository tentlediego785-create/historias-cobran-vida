# lista de tomas: (inicio, nombre, zoom0, zoom1). La usan escenas.py y montar.py
import json,os,re
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tiempos.json')));SG={s['id']:s for s in D['seg']};TOT=D['total']
def W(i,p=None,n=0):
    s=SG[i]
    if p is None:return s['t']
    q=[w for w in s['w'] if re.sub(r'\W','',w[0].lower())==p]
    return s['t']+q[n][1]
def fin(i):return SG[i]['t']+SG[i]['w'][-1][2]
e=.05
T=[(0,'inicio',0,.8),(W('a1','el')-e,'abuelo',0,.6),(W('a1','so')-e,'perdon',0,.8),(W('a1','y')-e,'pide',.2,.9),
(W('f1')-e,'toma1',0,.7),(W('a2')-e,'peso',0,1),(W('a2','thank')-e,'thank',.2,.8),
(W('a3')-e,'repente',0,.6),(W('a3','alguien')-e,'patea',0,.8),(W('a3','es')-e,'esboss',0,1),
(W('j1')-e,'grita',0,.8),(W('j1','y')-e,'noche',.2,1),(W('a4')-e,'sorry',0,.7),(W('a4','esta')-e,'ghosts',.2,.9),
(W('j2')-e,'risa',0,.5),(W('j2','a')-e,'nada',.2,.8),
(W('a5')-e,'saleabu',0,.4),(W('a5','sale',1)-e,'salelola',0,.4),(W('a5','habla')-e,'salegato',0,.4),(W('a5','and')-e,'nothing',.3,.6),(W('m1')-e,'respeto',.1,.9),
(W('a6')-e,'mira',0,.8),(W('a6','y')-e,'red',0,1),(W('f2')-e,'conozco',0,.7),(W('f2','en')-e,'dosmil',0,.6),
(W('a7')-e,'what',0,1),(W('a7','el')-e,'gasp',0,.7),(W('f3')-e,'donde',0,1.2),(W('j3')-e,'este',0,.6),(W('j3','no')-e,'nosabo',.3,1),
(W('a8')-e,'sedice',0,1),(fin('a8')+.08,'pasmo',0,.5),(W('a9')-e,'lodije',0,1),(W('a9','lo',1)-e,'bien',0,.5),
(W('n1')-e,'orgullo',0,.7),(W('n1','ya')-e,'aplaude',0,.6),(W('j4')-e,'estabien',0,.5),(W('j4','me')-e,'comi',0,.8),(W('j4','es')-e,'hambre',.2,.8),
(W('d1')-e,'veinte',0,1),(W('a10')-e,'lolachan',0,.6),(W('a10','mi')-e,'mamachan',0,.6),(W('a10','double')-e,'doble',0,.8),(W('a10','bro')-e,'corre',0,.4),
(W('a11')-e,'boss',0,.8),(W('a11','y')-e,'reparte',0,.5),(W('j5')-e,'pedido',0,.6),(W('a12')-e,'easy',0,.6),(W('a12','ticket')-e,'ticket',.1,1),(W('a12','para')-e,'panteon',0,.8),(W('a12','a')-e,'medianoche',.2,.9),
(W('a13')-e,'bro',0,.6),(W('a13','quién')-e,'quien',0,1),(W('a13','voy')-e,'voy',.1,.7),(W('a13','ustedes')-e,'ustedes',0,.8)]
T=[(max(0,x[0]),)+tuple(x[1:]) for x in T];FIN=[b[0] for b in T[1:]]+[TOT]
assert all(b>a for a,b in zip([x[0] for x in T],FIN)),[(x[1],b-x[0]) for x,b in zip(T,FIN) if b<=x[0]]
if __name__=='__main__':print(len(T),[(x[1],round(b-x[0],2)) for x,b in zip(T,FIN)])
