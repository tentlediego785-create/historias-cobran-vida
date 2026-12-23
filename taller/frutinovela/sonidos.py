# sonidos.py carpeta : musica y efectos (ElevenLabs), una sola vez; se reutilizan en todos los capitulos
import json,urllib.request,sys,os
from concurrent.futures import ThreadPoolExecutor
O=sys.argv[1];os.makedirs(O,exist_ok=True)
X=dict(
comedia1=('music',dict(prompt='Original instrumental background music for a funny animated short-form comedy skit: playful pizzicato strings, tiptoeing bouncy bass, light marimba and clarinet, finger snaps, small quirky percussion, mischievous cheeky mood, B flat major, 129 BPM, steady loop, sparse so dialogue sits on top, no vocals',music_length_ms=72000)),
amor=('music',dict(prompt='Instrumental score for a Latin American telenovela wedding scene: romantic nylon guitar, warm strings, soft church organ, tender, slightly comedic, no vocals',music_length_ms=24000)),
drama=('music',dict(prompt='Instrumental score for an over-the-top Latin American telenovela confrontation: tense tremolo strings, dramatic piano, timpani, passionate violin melody, slightly comedic, no vocals',music_length_ms=52000)),
portazo=('sound-generation',dict(text='Heavy wooden church doors bursting open violently, reverb',duration_seconds=2)),
jadeo=('sound-generation',dict(text='Small crowd gasping in shock all together, indoor church',duration_seconds=2)),
trueno=('sound-generation',dict(text='Loud close thunder crack with rumble',duration_seconds=3.5)),
golpe=('sound-generation',dict(text='Dramatic telenovela orchestral sting, three short brass and timpani hits, dun dun duuun',duration_seconds=3)),
sting=('sound-generation',dict(text='Single dramatic orchestral hit with timpani and low brass',duration_seconds=2)),
recuerdo=('sound-generation',dict(text='Dreamy flashback transition, harp glissando with shimmer whoosh',duration_seconds=2)),
zoom=('sound-generation',dict(text='Fast short cinematic whoosh',duration_seconds=.6)))
def h(n):
    f=f'{O}/{n}.mp3'
    if os.path.exists(f):return n,'ya'
    p,d=X[n];r=urllib.request.Request(f'https://api.elevenlabs.io/v1/{p}?output_format=mp3_44100_192',data=json.dumps(d).encode(),headers={'xi-api-key':'x','Content-Type':'application/json'})
    try:b=urllib.request.urlopen(r,timeout=280).read()
    except urllib.error.HTTPError as e:return n,e.read()[:300]
    open(f,'wb').write(b);return n,len(b)
with ThreadPoolExecutor(3) as p:
    for r in p.map(h,X):print(*r,flush=True)
