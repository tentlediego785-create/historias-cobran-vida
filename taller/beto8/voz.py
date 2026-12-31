import json,base64,urllib.request,os,subprocess
B='TX3LPaxmHKxFdv7VOQHJ';J='N2lVS1w4EtoT3dr4eOWO';F='pqHfZKP75CvOlQylNhV4';G='OLmSqlYzB06EIKJRy5b0' ;N='TNI5EQSCUrYwvhb2wpzt' # don Michi = Murdock, mama = Soraya
M='tbfu7H6JPPlpF9clW89V' # dona Lola = Emma
C='JBFqnCBsd6RMkjVDRZzb' # senor Calaca = George
O='onwK4e9ZLuTAKqWW03F9' # el otro Beto = Daniel
# (id, voz, texto, silencio despues)
L=[('a1',B,'[nervous] Part eight, bro. Hay dos Betos. Y yo soy el original.',.15),
('a2',B,'[excited] Pero hoy es New Year! Y mi mamá nos pone una prueba.',.2),
('n1',N,'[stern] A las doce... solo se queda un Beto.',.25),
('c1',C,'[solemn, slow] Traigan doce uvas.',.2),
('a3',B,'[confident] ¿Doce uvas? Easy, bro.',.2),
('a4',B,'[proud] Y traigo... ¡doce huevos! Twelve eggs.',.3),
('n2',N,'[laughing] ¡Uvas, mijo! ¡No huevos!',.2),
('a5',B,'[confused] Wait... ¿las uvas no son eggs?',.3),
('o1',O,'[charming, elegant] Permítame, señora. Doce uvas... doce deseos.',.2),
('a6',B,'[annoyed, jealous] ¡Ay, sí! ¡Qué presumido, bro!',.25),
('a7',B,'[urgent] ¡Y suena el reloj! Él come una uva. [disgusted] Yo... me como un huevo. Con todo y shell.',.25),
('a8',B,'[struggling, mouth full] Otro. Y otro. [weak] Ya no puedo, bro.',.25),
('c2',C,'[excited, shouting] ¡Tres! ¡Dos! ¡Uno!',.15),
('a9',B,'[shouting with joy] ¡Feliz... ano... nuevo!',1.0),
('n3',N,'[horrified, shouting] ¡Año, mijo! ¡Se dice año!',.25),
('o2',O,'[smug, elegant] Feliz año nuevo, querida madre.',.25),
('n4',N,'[suspicious, slow] Muy bonito. [stern] Pero falta... la última prueba.',.3),
('a10',B,'[terrified, whispering] Oh, no. Se quita la chancla.',.25),
('a11',B,'[screaming] ¡Yo me agacho!',.3),
('o3',O,'[confused, elegant] Disculpe... ¿qué es una chancla?',.75),
('a12',B,'[amazed, shouting] ¡Pum! ¡En la cara! ¡Y hace puff!',.25),
('n5',N,'[proud, warm] Mi hijo siempre se agacha. ¡Este es mi Beto!',.25),
('a13',B,'[crying with joy] ¡Gané, bro! ¡Soy el único Beto!',.25),
('a14',B,'[curious] Y suena el teléfono. ¿Bueno?',.35),
('n6',N,'[worried, tender] ¿Mijo? Soy tu mamá. Estoy en la casa. ¿Dónde andas?',.5),
('a15',B,'[terrified, whispering] Bro... si mi mamá está en la casa... ¿quién es ella?',.4),
('n7',N,'[sinister, whispering, slow] ¿Qué pasa... mijo?',.35),
('a16',B,'[terrified, shouting] ¡Ojos rojos! [urgent] ¿Corro, o la abrazo? ¡Ustedes deciden!',1.3)]
VEL=1.12
if __name__=='__main__':
    t=.15;out=[];fl=[]
    for i,v,x,g in L:
        p=f'v/{i}.mp3'
        if not os.path.exists(p):
            r=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{v}/with-timestamps?output_format=mp3_44100_192',data=json.dumps({"text":x,"model_id":"eleven_v4",**({} if v==B else {"language_code":"es"}),"seed":21,"voice_settings":{"stability":.5,"similarity_boost":.8}}).encode(),headers={'xi-api-key':'sk_'+'0'*48,'Content-Type':'application/json'})
            j=json.load(urllib.request.urlopen(r,timeout=200));open(p,'wb').write(base64.b64decode(j['audio_base64']));json.dump(j['alignment'],open(f'v/{i}.json','w'))
        subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-af',f'atempo={VEL}','-ar','48000','-ac','1',f'v/{i}.wav'],check=True)
        d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'v/{i}.wav']))
        a=json.load(open(f'v/{i}.json'));w=[];ch=[];cur='';tag=False
        for c,s,e in zip(a['characters'],[q/VEL for q in a['character_start_times_seconds']],[q/VEL for q in a['character_end_times_seconds']]):
            if c=='[':tag=True
            if not tag:
                if c==' ':
                    if cur:w.append([cur,s0,e0]);cur=''
                else:
                    if not cur:s0=s
                    cur+=c;e0=e;ch.append([c.lower(),s,e])
            if c==']':tag=False
        if cur:w.append([cur,s0,e0])
        out.append(dict(id=i,t=t,d=d,w=w,ch=ch));t+=d+g;print(i,round(out[-1]['t'],2),round(d,2),w[0][1],w[-1][2])
    json.dump(dict(total=t,seg=out),open('tiempos.json','w'),ensure_ascii=False);print('total',t)
