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
T=[(0,'inicio',0,.7),(W('a1','hay')-e,'dosbetos',0,.6),(W('a1','y')-e,'original',0,.7),
(W('a2')-e,'newyear',0,.6),(W('a2','y')-e,'prueba',0,.6),
(W('n1')-e,'lasdoce',0,.6),(W('n1','solo')-e,'soloqueda',0,.8),(W('c1')-e,'traigan',0,.8),
(W('a3')-e,'easy',0,.7),(W('a4')-e,'traigo',0,.4),(W('a4','doce')-e,'huevos',0,.8),(W('a4','twelve')-e,'eggs',0,.6),
(W('n2')-e,'risa',0,.6),(W('n2','no')-e,'nohuevos',0,.5),(W('a5')-e,'wait',0,.8),
(W('o1')-e,'permitame',0,.5),(W('o1','doce')-e,'uvas',0,.9),(W('a6')-e,'presumido',0,.7),
(W('a7')-e,'reloj',0,.6),(W('a7','él')-e,'comeuva',0,.5),(W('a7','yo')-e,'comehuevo',0,.6),(W('a7','con')-e,'shell',.1,.8),
(W('a8')-e,'otro',0,.5),(W('a8','ya')-e,'nopuedo',0,.7),
(W('c2')-e,'tres',0,.4),(W('c2','dos')-e,'dos',0,.4),(W('c2','uno')-e,'uno',0,.5),
(W('a9')-e,'feliz',0,.5),(fin('a9')+.08,'grillos',0,.6),
(W('n3')-e,'ano',0,.6),(W('n3','se')-e,'sedice',.1,.8),(W('o2')-e,'querida',0,.7),
(W('n4')-e,'muybonito',0,.6),(W('n4','pero')-e,'falta',0,1.1),
(W('a10')-e,'ohno',0,.8),(W('a10','se')-e,'quita',0,.5),(W('a11')-e,'agacho',0,.4),
(W('o3')-e,'disculpe',0,.6),(W('o3','es')-e,'vuela',0,.5),(fin('o3')+.02,'pega',0,.4),
(W('a12')-e,'pum',0,.5),(W('a12','y')-e,'puff',0,.4),(W('n5')-e,'agacha',0,.7),(W('n5','este')-e,'este',0,.6),
(W('a13')-e,'gane',0,.6),(W('a13','soy')-e,'unico',0,.6),
(W('a14')-e,'suena',0,.6),(W('a14','bueno')-e,'bueno',0,.4),
(W('n6')-e,'mijo',0,.6),(W('n6','estoy')-e,'encasa',0,1.),(W('n6','dónde')-e,'andas',0,.7),
(W('a15')-e,'bro',0,.7),(W('a15','quién')-e,'ella',0,1.2),(W('n7')-e,'quepasa',0,.9),(W('n7','mijo')-e,'rojos',0,1.),
(W('a16')-e,'ojos',0,.7),(W('a16','corro')-e,'corro',0,.6),(W('a16','ustedes')-e,'ustedes',0,.7)]
T=[(max(0,x[0]),)+tuple(x[1:]) for x in T];FIN=[b[0] for b in T[1:]]+[TOT]
assert all(b>a for a,b in zip([x[0] for x in T],FIN)),[(x[1],b-x[0]) for x,b in zip(T,FIN) if b<=x[0]]
if __name__=='__main__':print(len(T),[(x[1],round(b-x[0],2)) for x,b in zip(T,FIN)])
