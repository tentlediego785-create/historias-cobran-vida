# voces.py capN : una voz por frase; guarda obra/capN/*.mp3 y tiempos.json (inicio, fin y letras de cada frase)
import json,base64,urllib.request,sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor
N=sys.argv[1];A=os.path.dirname(os.path.abspath(__file__));O=sys.argv[2];os.makedirs(O,exist_ok=True)
# Reparto latino (voces publicas de ElevenLabs): Murdock, Lalo, Natalia, Emma, Isaak, Odran, Soraya
V=dict(narrador='OLmSqlYzB06EIKJRy5b0',coco='w1rsvPqUG3rlqfR8qlTU',fresa='zJtOCbdQjTZt7YZtkRDP',pina='tbfu7H6JPPlpF9clW89V',platano='JIfdwGbJNfJKbPNRYqP2',mango='HnC0hwQkrsAhaQN1Y2HD',manzana='TNI5EQSCUrYwvhb2wpzt',
# La herencia de Don Aguacate
limon='OLmSqlYzB06EIKJRy5b0',cereza='TNI5EQSCUrYwvhb2wpzt',kiwi='JIfdwGbJNfJKbPNRYqP2',naranja='zJtOCbdQjTZt7YZtkRDP',aguacate='w1rsvPqUG3rlqfR8qlTU',jitomate='HIkzxzvsigFIynXHHKhU',cebolla='tbfu7H6JPPlpF9clW89V',
# El bebe del bigote (Pasion Madura) habla como un senor
bebe='HIkzxzvsigFIynXHHKhU')
L=json.load(open(f'{A}/{N}.json'))
def voz(i):
    q,t,_=L[i];f=f'{O}/v{i:02}'
    if not os.path.exists(f+'.json'):
        r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{V[q]}/with-timestamps?output_format=mp3_44100_192',data=json.dumps(dict(text=t,model_id='eleven_v4',language_code='es',seed=77,voice_settings=dict(stability=.5,similarity_boost=.85))).encode(),headers={'xi-api-key':'x','Content-Type':'application/json'})
        j=json.load(urllib.request.urlopen(r,timeout=100));open(f+'.mp3','wb').write(base64.b64decode(j['audio_base64']));json.dump(j['alignment'],open(f+'.json','w'))
    return json.load(open(f+'.json'))
# Don Aguacate y el Padre Coco comparten voz: desde el cap 5 el Aguacate se baja con ffmpeg rubberband=pitch=0.89:formant=preserved (misma duracion)
with ThreadPoolExecutor(3) as p: R=list(p.map(voz,range(len(L))))
t=.4;S=[]
for i,(q,x,p) in enumerate(L):
    a=R[i];d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{O}/v{i:02}.mp3']))
    # quita las marcas [..] y el silencio del principio
    c=[];br=0
    for ch,s,e in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']):
        if ch=='[':br=1
        if not br:c.append([ch,s,e])
        if ch==']':br=0
    while c and c[0][0].isspace():c.pop(0)
    z=max(0,c[0][1]-.05);fin=min(d,c[-1][2]+.12)
    S.append(dict(q=q,ini=t,fin=t+fin-z,corte=z,letras=[[h,round(t+s-z,3),round(t+e-z,3)] for h,s,e in c]));print(i,q,round(t,2),round(t+fin-z,2));t+=fin-z+p
json.dump(dict(dur=t+.6,frases=S),open(f'{O}/tiempos.json','w'),ensure_ascii=False);print('total',t+.6)
