# voces por personaje: python3 voz_dialogo.py dialogo.json carpeta_obra carpeta_tomas
# dialogo.json: {"voces":{"nar":["id",velocidad,estabilidad],...},"lineas":[["nar","texto",pausa_después],...]}
import sys,json,os,re,base64,hashlib,subprocess,urllib.request,concurrent.futures as cf,numpy as np
D=json.load(open(sys.argv[1]));O,K=sys.argv[2],sys.argv[3];SR=48000;os.makedirs(K,exist_ok=True)
H={'xi-api-key':'sk_'+'0'*48,'Content-Type':'application/json'}
def toma(l):
    q,txt,_=l;v,vel,est=D['voces'][q];f=K+'/'+hashlib.md5((v+txt+str(est)).encode()).hexdigest()[:10]
    if not os.path.exists(f+'.json'):
        r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{v}/with-timestamps?output_format=mp3_44100_192',data=json.dumps({"text":txt,"model_id":"eleven_v4","language_code":"es","seed":21,"voice_settings":{"stability":est,"similarity_boost":.85}}).encode(),headers=H)
        j=json.load(urllib.request.urlopen(r,timeout=90));open(f+'.mp3','wb').write(base64.b64decode(j['audio_base64']));json.dump(j['alignment'],open(f+'.json','w'))
    return f
with cf.ThreadPoolExecutor(4) as p:F=list(p.map(toma,D['lineas']))
def dec(f,af='anull'):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
out=[np.zeros(int(.06*SR))];pos=.06;C=[];S=[];E=[];Q=[]
for (q,txt,gap),f in zip(D['lineas'],F):
    vel=D['voces'][q][1];x=dec(f);n=480;r=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)]);on=r>max(.004,.02*r.max());ix=np.where(on)[0];a=max(0,ix[0]/100-.03);b=ix[-1]/100+.09
    cor=[(0,a),(b,len(x)/SR)];i=ix[0]
    while i<ix[-1]:
        if not on[i]:
            j=i
            while not on[j]:j+=1
            d=(j-i)/100
            if d>.38:m=(i+j)/200;cor.append((m-(d-.38)/2,m+(d-.38)/2))
            i=j
        else:i+=1
    k=np.ones(len(x),bool)
    for s,e in cor:k[int(s*SR):int(e*SR)]=False
    y=x[k];y.tofile(K+'/_.f32');af=f'atempo={vel}'+(',highpass=f=450,lowpass=f=2900,acrusher=bits=9:mix=.35' if q=='radio' else '')
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i',K+'/_.f32','-af',af,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).copy()
    v=np.abs(y)>.02;y*=.13/np.sqrt((y[v]**2).mean());y=np.tanh(y*1.1)/1.1
    nt=lambda t:pos+(t-sum(max(0,min(t,e)-s) for s,e in cor))/vel
    A=json.load(open(f+'.json'));tag=False
    for c,s,e in zip(A['characters'],A['character_start_times_seconds'],A['character_end_times_seconds']):
        if c=='[':tag=True
        if not tag:C.append(c);S.append(nt(s));E.append(nt(e))
        if c==']':tag=False
    fin=pos+len(y)/SR;Q.append([round(pos-.04,2),round(fin+.05,2),q]);C.append(' ');S.append(fin);E.append(fin+gap)
    out+=[y,np.zeros(int(gap*SR))];pos=fin+gap
np.concatenate(out).astype(np.float32).tofile(K+'/_.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i',K+'/_.f32','-b:a','256k',O+'/voz.mp3'],check=True)
json.dump(dict(characters=C,character_start_times_seconds=S,character_end_times_seconds=E),open(O+'/align.json','w'))
open(O+'/mapa.js','w').write('const MAPA={},QUIEN='+json.dumps(Q)+';')
for q in Q:print(q)
