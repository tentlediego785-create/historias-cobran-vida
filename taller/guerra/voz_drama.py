# voz con etiquetas de actuación ([whispers]…): quita las etiquetas de los tiempos, recorta silencios largos y acelera un poco
# uso: python3 voz_drama.py voz.mp3 align.json carpeta velocidad silencio_maximo
import sys,json,subprocess,numpy as np
mp3,al,o,VEL,MAX=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5]);SR=48000
a=json.load(open(al));L=[];tag=False
for c,s,e in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']):
    if c=='[':tag=True
    if not tag:L.append([c,s,e])
    if c==']':tag=False
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',mp3,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
# tramos en silencio medidos en el sonido, no en las marcas
n=SR//100;r=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)]);q=r<.006;cor=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]:j+=1
        d=(j-i)/100;lim=.12 if i==0 else MAX
        if d>lim:m=(i+j)/200;k=(d-lim)/2;cor.append((max(0,m-k),m+k))
        i=j
    else:i+=1
k=np.ones(len(x),bool)
for s,e in cor:k[int(s*SR):int(e*SR)]=False
y=x[k].copy()
def nt(t):return (t-sum(max(0,min(t,e)-s) for s,e in cor))/VEL
y.tofile('/tmp/_v.f32');subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','/tmp/_v.f32','-af',f'atempo={VEL}','-b:a','256k',o+'/voz.mp3'],check=True)
json.dump(dict(characters=[l[0] for l in L],character_start_times_seconds=[nt(l[1]) for l in L],character_end_times_seconds=[nt(l[2]) for l in L]),open(o+'/align.json','w'))
print('cortes',[(round(s,2),round(e,2)) for s,e in cor])
