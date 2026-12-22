# voz.py N CARPETA : voz de Brian con marcas de tiempo
import json,base64,urllib.request,re,sys,os
n=int(sys.argv[1]);d=sys.argv[2];g=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../guiones/cortos.md')
x=re.split(r'\n## Corto \d: [^\n]*\n+',open(g).read())[n].strip().replace('\n\n',' ');os.makedirs(d,exist_ok=True)
if os.path.exists(d+'/voz.mp3'): sys.exit('ya hay voz')
r=urllib.request.Request('https://api.elevenlabs.io/v1/text-to-speech/nPczCjzI2devNBz1zQrb/with-timestamps?output_format=mp3_44100_192',data=json.dumps({"text":x,"model_id":"eleven_v4","language_code":"es","seed":77,"voice_settings":{"stability":.5,"similarity_boost":.85}}).encode(),headers={'xi-api-key':'sk_'+'0'*48,'Content-Type':'application/json'})
j=json.load(urllib.request.urlopen(r,timeout=170));open(d+'/voz.mp3','wb').write(base64.b64decode(j['audio_base64']));json.dump(j['alignment'],open(d+'/align.json','w'));print(len(x))
