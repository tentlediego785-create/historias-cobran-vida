# voces_escena.py capN carpeta_voces carpeta_escenas : junta las frases de cada escena en un audio (para que el video de IA mueva los labios con el) y guarda esc.json
# Las escenas (que frases van juntas) estan en capN_escenas.json.
import json,subprocess,sys,os,numpy as np
N,O,V=sys.argv[1:4];O+='/';V+='/';A=os.path.dirname(os.path.abspath(__file__));T=json.load(open(O+'tiempos.json'));F=T['frases'];SR=48000
def lee(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
G=json.load(open(f'{A}/{N}_escenas.json'))
GAP=.35;LEAD=.25;off=0;S=[]
for k,g in enumerate(G):
    t=LEAD;b=[]
    for i in g:
        f=F[i];d=f['fin']-f['ini'];b.append((i,t,d));t+=d+GAP
    need=t-GAP+.25;D=max(4,int(np.ceil(need)));x=np.zeros(int(D*SR),np.float32)
    for i,t0,d in b:
        a=lee(f'{O}v{i:02}.mp3');c=int(F[i]['corte']*SR);a=a[c:c+int(d*SR)];n=int(t0*SR);x[n:n+len(a)]+=a[:len(x)-n]
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-b:a','192k',f'{V}a{k}.mp3'],input=x.tobytes());S.append(dict(k=k,D=D,fin=need,b=b));print(k,D,round(need,2),[(i,round(t,2),round(t+d,2)) for i,t,d in b])
json.dump(S,open(V+'esc.json','w'));print(sum(s['D'] for s in S))
