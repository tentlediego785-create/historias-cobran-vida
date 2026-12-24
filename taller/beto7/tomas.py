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
T=[(0,'inicio',0,.7),(W('a1','voy')-e,'abrir',0,.6),(W('a1','mi')-e,'propia',0,1),
(W('a2')-e,'agarro',0,.6),(W('a2','cavo')-e,'cavo',0,.5),(W('a2','hay')-e,'trampa',0,.9),
(W('a3')-e,'easy',0,.7),(W('a3','y')-e,'caigo7',0,.3),
(W('a4')-e,'help',0,.5),(W('a4','tírenme')-e,'ropa',0,.8),(W('c1')-e,'bueno7',0,.6),
(W('a5')-e,'tiran',0,.4),(W('a5','a')-e,'dress',0,1),(W('a6')-e,'subir',0,.7),
(W('n1')-e,'ay',0,.5),(W('n1','se')-e,'cuerda',.1,.8),
(W('a7')-e,'repente',0,.6),(W('a7','se')-e,'prende',0,.4),(W('a7','y',1)-e,'dice',0,1),
(W('c2')-e,'notumba',0,.6),(W('c2','era',1)-e,'negocio',0,.7),
(W('a8')-e,'business',0,.8),(W('a8','soy')-e,'jefe7',0,.6),
(W('a9')-e,'horno',0,.8),(W('a9','hay',1)-e,'mesas',0,.6),(W('a9','hay',2)-e,'clientes',0,.5),(W('a9','un',1)-e,'muertos',0,.5),
(W('a10')-e,'suena',0,.7),(W('a10','yo')-e,'bueno',0,.6),(W('o1')-e,'oye',0,.6),(W('o1','a')-e,'nombre',.2,1),
(W('a11')-e,'soybeto',0,.7),(W('o2')-e,'silueta',0,1),
(W('a12')-e,'abre',0,.8),(W('a12','y',1)-e,'soyyo',0,1),(W('a12','otro')-e,'otro',0,.5),
(W('o3')-e,'damas',0,.5),(W('o3','es')-e,'placer',0,.8),(W('a13')-e,'perfect',0,.8),
(W('n2')-e,'bonito',0,.7),(W('a14')-e,'hijo',0,.7),(W('n3')-e,'aver',0,.6),(W('n3','ferrocarril')-e,'digan',0,.4),
(W('o4')-e,'ferro',0,.9),(W('a15')-e,'fero',0,.8),(W('a15','fuhrowcarreel')-e,'fuh',.2,.8),(fin('a15')+.06,'grillos',0,.5),
(W('n4')-e,'este',0,.7),(W('o5')-e,'ahora',0,1.3),
(W('a16')-e,'bro',0,.7),(W('a16','tiene')-e,'rojos',0,1.2),(W('a16','quién')-e,'queda',0,.6),(W('a16','ustedes')-e,'ustedes',0,.8)]
T=[(max(0,x[0]),)+tuple(x[1:]) for x in T];FIN=[b[0] for b in T[1:]]+[TOT]
assert all(b>a for a,b in zip([x[0] for x in T],FIN)),[(x[1],b-x[0]) for x,b in zip(T,FIN) if b<=x[0]]
if __name__=='__main__':print(len(T),[(x[1],round(b-x[0],2)) for x,b in zip(T,FIN)])
