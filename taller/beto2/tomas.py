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
T=[(0,'inicio',0,1),(W('a1','alguien')-e,'tocan',0,1),(W('a1','y')-e,'llave',0,1),
(W('a2')-e,'recuerdo',0,.6),(W('a2','so')-e,'picaro',.2,1),(W('a2','yo')-e,'abrepuerta',0,1),
(W('a3')-e,'baja',0,.6),(W('a3','one')-e,'pies',0,.5),(W('a3','y')-e,'huele',.2,1),(W('a4')-e,'ojos',0,1),
(W('d1')-.02,'lola1',0,1),(W('d1','veinte',1)-e,'lola2',.6,0),(W('a5')-e,'susto',0,1),(W('a5','con')-e,'curlers',0,.8),(W('a5','y')-e,'chancla',0,1),
(W('d2')-e,'quien',0,.5),(W('d2','dónde')-e,'dondechuy',.3,1),(W('a6')-e,'soy',0,.3),(W('a6','y')-e,'morido',.4,1),(W('d3')-e,'muerto',.3,1),(W('d3','y')-e,'yotambien',.6,0),
(W('a7')-e,'cuenta',0,1),(W('d4')-e,'pidio',0,.6),(W('d4','porque')-e,'propio',0,.8),(W('d4','bajé')-e,'bajo',0,.6),(W('d4','y')-e,'cerro',.3,.8),
(W('a8')-e,'prende',0,.5),(W('a8','y')-e,'quesos',0,0),(W('a8','por')-e,'feet',.3,1),(W('d5')-e,'grita',0,1),(W('a9')-e,'regresa',0,.4),(W('a9','y',1)-e,'tiembla',.2,.7),
(W('f1')-e,'amor',0,.8),(W('d6')-e,'veinte',.2,1),(W('a10')-e,'vuela',0,.5),(W('a10','chuy')-e,'agacha',0,.4),(W('a10','y')-e,'pega',0,.5),(W('a10','pero')-e,'nohice',.3,1),
(W('a11')-e,'pone',0,.8),(W('a11','se')-e,'comen',0,.6),(W('a11','se',1)-e,'hug',.2,.8),(W('a11','y')-e,'brillan',1,0),
(W('d7')-e,'gracias',0,.6),(W('d7','y')-e,'comete',.3,.9),(W('a12')-e,'duena',0,.8),(W('a12','y')-e,'forty',0,.8),(W('a12','and')-e,'suena',.2,.9),
(W('a13')-e,'cel2',.2,1),(W('a13','para')-e,'estacasa',0,.7),(W('a13','para',1)-e,'atico',.2,1),
(W('a14')-e,'arriba',.2,.8),(W('a14','alguien')-e,'escalera',0,1),(W('a14','subo')-e,'subo',.2,.7),(W('a14','me')-e,'corro',.3,1),(W('a14','ustedes')-e,'ustedes',0,.8)]
T=[(max(0,x[0]),)+tuple(x[1:]) for x in T];FIN=[b[0] for b in T[1:]]+[TOT]
assert all(b>a for a,b in zip([x[0] for x in T],FIN)),[(x[1],b-x[0]) for x,b in zip(T,FIN) if b<=x[0]]
if __name__=='__main__':print(len(T),[(x[1],round(b-x[0],2)) for x,b in zip(T,FIN)])
