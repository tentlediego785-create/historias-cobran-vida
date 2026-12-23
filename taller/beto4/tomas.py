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
T=[(0,'inicio',0,.8),(W('a1','yo')-e,'dormido',0,.7),(W('a1','pero')-e,'mira1',.2,1),(W('a2')-e,'p48',.2,1),(W('a2','cuarenta',1)-e,'p49',.2,1),(W('a2','y',2)-e,'silencio',0,1),
(W('a3')-e,'phew',0,.6),(fin('a3')+.05,'toca',0,1),(W('n1')-e,'roberto',0,.6),(W('n1','ábreme')-e,'abreme',.2,1),(W('a4')-e,'afuera',0,.8),(W('a4','de')-e,'haunted',0,1),
(W('a5')-e,'corren',0,.4),(W('a5','yo')-e,'yoescondo',0,.7),(W('a5','el')-e,'cajagato',0,.8),(W('a5','y')-e,'fantasmas',0,.7),
(W('n2')-e,'entra',0,.6),(W('n2','qué')-e,'dedo',.2,1),(W('a6')-e,'mom',0,.6),(W('a6','yo')-e,'workeando',.2,.9),(W('n3')-e,'que',.1,1),
(W('a7')-e,'sale',0,.6),(W('f1')-e,'buu',0,1),(fin('f1')+.05,'seria',.3,.8),(W('n4')-e,'tapese',0,.5),(W('n4','se')-e,'resfriar',.2,.8),(W('a8')-e,'tapa',0,.7),(W('a8','con')-e,'blanket',.3,1),
(W('a9')-e,'heroe',0,.8),(W('a9','en')-e,'barre',0,.4),(W('a9','hace')-e,'frijoles',0,.6),(W('a9','y')-e,'plancha',0,.7),(W('m1')-e,'elegante',.1,.9),
(W('a10')-e,'butmom',0,.4),(W('a10','cómo')-e,'como',.2,.8),(W('n5')-e,'quien',0,.6),(W('n5','pidió')-e,'pidio',0,.7),(W('a11')-e,'fuistes',0,1),(W('n6')-e,'sedice',.2,.7),(W('n6','tú')-e,'fuiste',.4,1.1),(W('a12')-e,'maestro',0,1),
(W('a13')-e,'repente',0,.6),(W('a13','mi')-e,'mirada',0,.8),(W('a13','y')-e,'llora',.2,.9),(W('n7')-e,'papa',.3,1),(W('f2')-e,'mija',0,.9),
(W('a14')-e,'wait',0,.6),(W('a14','el')-e,'abuelo',0,.7),(W('a15')-e,'bro',0,.5),(W('a15','y')-e,'cobre',0,.7),(W('a15','le',1)-e,'sorry',0,.5),(W('a15','o')-e,'domingo',.2,.8),(W('a15','ustedes')-e,'ustedes',0,.8)]
T=[(max(0,x[0]),)+tuple(x[1:]) for x in T];FIN=[b[0] for b in T[1:]]+[TOT]
assert all(b>a for a,b in zip([x[0] for x in T],FIN)),[(x[1],b-x[0]) for x,b in zip(T,FIN) if b<=x[0]]
if __name__=='__main__':print(len(T),[(x[1],round(b-x[0],2)) for x,b in zip(T,FIN)])
