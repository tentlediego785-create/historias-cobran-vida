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
T=[(0,'inicio',0,.8),(W('a1','son')-e,'entrada',0,.7),(W('a1','traigo')-e,'cien',0,.6),(W('a1','al')-e,'alpanteon',.2,.9),
(W('a2')-e,'hola',0,.7),(W('a2','y')-e,'repente',0,.6),(W('a2','se')-e,'tierra',0,1),
(W('a3')-e,'mano1',0,.6),(W('a3','sale',1)-e,'mano2',0,.6),(W('a3','skeletons')-e,'salen',0,.7),(W('a3','everywhere')-e,'everywhere',0,.9),
(W('j1')-e,'renuncio',0,.8),(W('a4')-e,'corre',0,.4),(W('a4','coward')-e,'coward',.2,.8),
(W('c1')-e,'quien',0,1),(W('a5')-e,'yo',0,.8),(W('c2')-e,'porfin',0,.5),(W('c2','que')-e,'fiesta',0,.7),
(W('a6')-e,'what',0,.8),(W('a6','es')-e,'party',0,.6),(W('a6','hay',2)-e,'guitarra',0,.8),
(W('c3')-e,'come',0,.6),(W('a7')-e,'cae',0,.7),(W('a7','no')-e,'stomach',.2,.8),
(W('a8')-e,'bailar',0,.6),(W('a8','y')-e,'cool',0,.7),(W('a8','me',1)-e,'caigo',0,.5),(W('a8','enfrente')-e,'enfrente',0,.8),
(W('a9')-e,'perdon',0,.6),(W('a9','es')-e,'embarazado',.1,1),(fin('a9')+.12,'grillos',0,.5),(W('c4')-e,'queembar',0,1),(W('a10')-e,'si',0,.7),
(W('c5')-e,'bebe',0,.7),(W('a11')-e,'lloran',0,.6),(W('a11','me')-e,'flores',0,.5),(W('a11','me',1)-e,'biberon',0,.6),(W('a11','y',1)-e,'why',.2,1),
(W('n1')-e,'abuela',0,.8),(W('a12')-e,'mimama',0,.8),(W('n2')-e,'mijo',0,.5),(W('n2','se')-e,'pena',0,.8),
(W('a13')-e,'oh',0,1),(W('c6')-e,'pastel',0,.8),
(W('a14')-e,'propina',0,.6),(W('a14','y')-e,'meda',0,.6),(W('a14','una')-e,'pala',.1,.7),(W('c7')-e,'lugar',0,1.2),
(W('a15')-e,'bro',0,.6),(W('a15','esa')-e,'tumba',0,1),(W('a15','la')-e,'voy',.1,.7),(W('a15','ustedes')-e,'ustedes',0,.8)]
T=[(max(0,x[0]),)+tuple(x[1:]) for x in T];FIN=[b[0] for b in T[1:]]+[TOT]
assert all(b>a for a,b in zip([x[0] for x in T],FIN)),[(x[1],b-x[0]) for x,b in zip(T,FIN) if b<=x[0]]
if __name__=='__main__':print(len(T),[(x[1],round(b-x[0],2)) for x,b in zip(T,FIN)])
