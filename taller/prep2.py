import json,subprocess,numpy as np
def words(f,off=0):
    a=json.load(open(f));W=[];cur=None
    for ch,x,y in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']):
        if ch.isspace(): cur=None;continue
        if cur is None: cur=[ch,x+off,y+off];W.append(cur)
        else: cur[0]+=ch;cur[2]=y+off
    return W
subprocess.run('ffmpeg -v error -y -i voz.mp3 -ar 48000 -ac 1 voztot.wav'.split(),check=True)
W=words('align.json')
G=[];g=[]
for w in W:
    if g and (len(' '.join(q[0] for q in g+[w]))>15 or len(g)>=3): G.append(g);g=[]
    g.append(w)
    if w[0][-1] in '.,!?…:': G.append(g);g=[]
S=[[' '.join(q[0] for q in g).replace('...','…'),g[0][1],g[-1][2]] for g in G]
for i in range(len(S)-1): S[i][2]=S[i+1][1] if S[i+1][1]-S[i][2]<.5 else S[i][2]+.15
p=np.frombuffer(subprocess.run('ffmpeg -v error -i voztot.wav -ac 1 -ar 16000 -f s16le -'.split(),capture_output=True).stdout,np.int16)/32768
n=16000//30;e=[float(np.sqrt((p[i*n:(i+1)*n]**2).mean())) for i in range(len(p)//n)];m=np.percentile(e,92)
open('datos.js','w').write('const W=%s,SUB=%s,ENV=%s;'%(json.dumps(W,ensure_ascii=False),json.dumps(S,ensure_ascii=False),json.dumps([round(min(1,v/m),2) for v in e])))
