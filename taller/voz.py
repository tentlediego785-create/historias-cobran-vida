import json,base64,urllib.request,re,sys,os
from concurrent.futures import ThreadPoolExecutor as P
t=open('/home/user/mis-videos/historias/serie-1.md').read();ch=re.split(r'\n## Capítulo \d: [^\n]*\n+',t)[1:]
def f(n):
    d=f'/home/user/mis-videos/piedra-chismosa-cap{n}/obra';os.makedirs(d,exist_ok=True)
    if os.path.exists(d+'/voz.mp3'): return n,'ya'
    x=ch[n-1].strip().replace('\n\n',' ');open(d+'/guion.txt','w').write(x)
    r=urllib.request.Request('https://api.elevenlabs.io/v1/text-to-speech/pFZP5JQG7iQjIQuC4Bku/with-timestamps?output_format=mp3_44100_192',data=json.dumps({"text":x,"model_id":"eleven_v4","language_code":"es","seed":77,"voice_settings":{"stability":.5,"similarity_boost":.85}}).encode(),headers={'xi-api-key':'sk_'+'0'*48,'Content-Type':'application/json'})
    j=json.load(urllib.request.urlopen(r,timeout=170));open(d+'/voz.mp3','wb').write(base64.b64decode(j['audio_base64']));json.dump(j['alignment'],open(d+'/align.json','w'));return n,len(x)
with P(2) as p: print(list(p.map(f,[2,3,4,5])))
