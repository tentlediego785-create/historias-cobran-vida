# lista de tomas: (inicio, nombre, zoom0, zoom1). La usan escenas.py y montar.py
import json,os,re
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tiempos.json')));SG={s['id']:s for s in D['seg']};TOT=D['total']
def W(i,p=None,n=0):
    s=SG[i]
    if p is None:return s['t']
    q=[w for w in s['w'] if re.sub(r'\W','',w[0].lower())==p]
    return s['t']+q[n][1]
def fin(i):return SG[i]['t']+SG[i]['w'][-1][2]
T=[(0,'inicio',0,1),(W('a1','order')-.1,'cel',.3,1),(W('a2'),'sinqueso',0,.8),(W('a2','para'),'casa',0,1),(W('a2','ahí')-.05,'nadie',.2,1),
(W('j1')-.06,'jefe',0,1),(W('a3')-.05,'voy',.2,1),(W('a3','pero')-.08,'moto',.5,.1),(W('a4','y')-.05,'reja',0,1),(W('a4','super')-.08,'normal',.6,1),
(W('a5')-.05,'timbre',0,.8),(W('a5','nothing')-.1,'nada',0,.7),(W('a5','toco',1)-.05,'timbre2',.5,1),(W('a5','y')-.05,'luz',0,1),
(W('a6')-.05,'abre',0,1),(W('a6','solo')-.05,'billete',0,1),(W('a7')-.05,'miedo',0,.5),(W('a7','renta')-.55,'renta',.9,1),(W('a7','so')-.05,'entra',.6,0),
(W('a8')-.05,'detras',0,1),(W('f1')-.08,'voz',0,1),(W('a9')-.05,'voltea',0,.6),(W('a9','es')-.05,'bigote',.2,.2),(W('a9','está')-.25,'flota',1,0),
(W('a10')-.04,'grito1',0,1),(W('a10','él')-.05,'grito2',0,1),(W('a10','la')-.05,'grito3',0,1),(W('a10','okay')-.08,'pizzano',.2,.4),
(W('f2')-.08,'pedi',0,.6),(W('f2','y')-.05,'pedi2',0,1),(W('f2','me',1)-.1,'entendiste',.4,1),(W('a10b')-.05,'nosabo',.5,1),(W('f2b')-.05,'nose',.2,1),
(W('a11')-.05,'abrecaja',0,1),(W('a11','el')-.05,'come',0,.6),(W('a11','llora')-.05,'llora',.3,1),(W('a11','y')-.05,'brilla',1,0),
(W('a12')-.05,'despide',0,1),(W('a12','una')-.05,'llave',0,1),(W('f3')-.08,'tuya',0,.6),(W('f3','pero')-.1,'nunca',.4,1),
(W('a13')-.05,'oye',0,.7),(W('a13','alguien')-.05,'tocan',0,.5),(W('a13','from')-.05,'sotano',.4,1),
(W('a14')-.06,'quehago',0,.6),(W('a14','abro')-.05,'puerta',.3,1),(W('a14','agarro')-.1,'motofin',.3,1),(W('a14','ustedes')-.06,'ustedes',0,.8)]
T=[(max(0,x[0]),)+tuple(x[1:]) for x in T];FIN=[b[0] for b in T[1:]]+[TOT]
