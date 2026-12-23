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
T=[(0,'inicio',0,1),(W('a1','hay')-e,'escalera',0,1),(W('a1','pero')-e,'valiente',.2,.9),(W('a1','yo',1)-e,'subo',0,.8),
(W('a2')-e,'escalon',0,.6),(W('a2','y')-e,'puerta',0,1),(W('a2','otra')-e,'otravez',.3,1),
(W('a3')-e,'cajas',0,0),(W('a3','y')-e,'telas',0,.8),(W('a3','y',1)-e,'sombra',0,.8),(W('a3','con')-e,'horns',.3,1),
(W('a4')-e,'devil',0,1),(W('a4','yo')-e,'escoba',0,.6),(W('a4','cierro')-e,'cierra',.2,1),(W('a5')-e,'cuidado',0,.6),(W('a5','yo')-e,'karate',0,1),
(W('m1')-e,'sedice',0,1),(W('a6')-e,'abreojos',0,1),(W('a6','y')-e,'nodevil',0,.6),(W('a6','es',1)-e,'gato',0,.8),(W('a6','con')-e,'corbata',0,1),(W('a6','y',1)-e,'habla',.2,.9),
(W('m2')-e,'soymichi',0,.7),(W('m2','el')-e,'dueno',0,.7),(W('m2','los')-e,'rentaban',0,.7),(W('a7')-e,'but',0,.9),
(W('m3')-e,'sera',0,.6),(W('m3','si')-e,'frase',.2,1),(W('m3','sin')-e,'sin',.2,.9),(W('a8')-e,'easy',0,1),(W('m4')-e,'perdiste',.2,1),
(W('a9')-e,'wait',0,.8),(W('a9','yo')-e,'concentra',0,1),(W('a9','vivir')-e,'mira',0,1),(W('a9','en')-e,'esta',.4,1.2),
(W('m5')-e,'bien',0,.7),(W('m5','lo')-e,'lograste',.2,.8),(W('a10')-e,'yes',0,.6),(W('a10','thank')-e,'thank',.2,.9),(W('m6')-e,'suspira',0,1),
(W('a11')-e,'deal',0,.7),(W('a11','yo')-e,'vivo',0,.7),(W('a11','y')-e,'come',0,.7),(W('a11','with')-e,'tuna',0,1),
(W('a12')-e,'oye',0,.6),(W('a12','por')-e,'dospizzas',.1,.9),(W('m7')-e,'nopedi',0,.6),(W('m7','no',1)-e,'pulgares',0,.9),
(W('a13')-e,'miran',0,.6),(W('a13','quién')-e,'quien',.2,1.1),(W('a14')-e,'suena',0,.8),(W('a14','cuarenta')-e,'missed',.2,1),
(W('a15')-e,'worse',0,.8),(W('a15','es',1)-e,'mama',0,.6),(W('a16')-e,'cuatro',0,.6),(W('a16','contesto')-e,'contesto',.2,.9),(W('a16','me')-e,'dormido',0,.6),(W('a16','ustedes')-e,'ustedes',0,.8)]
T=[(max(0,x[0]),)+tuple(x[1:]) for x in T];FIN=[b[0] for b in T[1:]]+[TOT]
assert all(b>a for a,b in zip([x[0] for x in T],FIN)),[(x[1],b-x[0]) for x,b in zip(T,FIN) if b<=x[0]]
if __name__=='__main__':print(len(T),[(x[1],round(b-x[0],2)) for x,b in zip(T,FIN)])
