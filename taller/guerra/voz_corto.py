import json,base64,urllib.request,re,sys,os
n=sys.argv[1];t=open('/home/user/mis-videos/historias/cortos.md').read();x=re.search(r'\n## '+n+r'\n+(.*?)(?=\n## |\Z)',t,re.S).group(1).strip().replace('\n\n',' ')
d=f'/home/user/mis-videos/corto-{n}/obra';os.makedirs(d,exist_ok=True)
if os.path.exists(d+'/voz.mp3'): sys.exit('ya hay voz')
open(d+'/guion.txt','w').write(x)
r=urllib.request.Request('https://api.elevenlabs.io/v1/text-to-speech/nPczCjzI2devNBz1zQrb/with-timestamps?output_format=mp3_44100_192',data=json.dumps({"text":x,"model_id":"eleven_v4","language_code":"es","seed":77,"voice_settings":{"stability":.5,"similarity_boost":.85}}).encode(),headers={'xi-api-key':'sk_'+'0'*48,'Content-Type':'application/json'})
j=json.load(urllib.request.urlopen(r,timeout=100));open(d+'/voz.mp3','wb').write(base64.b64decode(j['audio_base64']));json.dump(j['alignment'],open(d+'/align.json','w'));print(len(x))
