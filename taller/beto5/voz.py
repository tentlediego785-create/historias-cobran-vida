import json,base64,urllib.request,os,subprocess
B='TX3LPaxmHKxFdv7VOQHJ';J='N2lVS1w4EtoT3dr4eOWO';F='pqHfZKP75CvOlQylNhV4';G='OLmSqlYzB06EIKJRy5b0' ;N='TNI5EQSCUrYwvhb2wpzt' # don Michi = Murdock, mama = Soraya
M='tbfu7H6JPPlpF9clW89V' # dona Lola = Emma
# (id, voz, texto, silencio despues)
L=[('a1',B,'[excited] Part five, bro. El ghost es mi abuelo. So... yo le digo sorry, y le pido mi domingo.',.15),
('f1',F,'[tender] Toma, mijo. No te lo gastes todo.',.2),
('a2',B,'[disappointed] Un peso, bro. Del ochenta y seis. [flat] Thank you, abuelo.',.3),
('a3',B,'[nervous] Pero de repente, alguien patea la puerta. ¡Es mi boss!',.12),
('j1',J,'[furious, shouting] ¡Beto! ¡Te mandé a entregar una pizza! ¡Y llevas toda la noche!',.15),
('a4',B,'[nervous] Sorry, boss. Es que esta casa está, like... llena de ghosts.',.15),
('j2',J,'[laughs, mocking] ¿Fantasmas? A mí no me asusta nada.',.2),
('a5',B,'[fast] Sale mi abuelo. Nothing. Sale Doña Lola. Nothing. ¡Habla el gato, bro! ¡And nothing!',.12),
('m1',G,'[offended] Qué falta de respeto.',.25),
('a6',B,'[suspicious] Pero mi abuelo lo mira, like, super close. Y se pone red.',.2),
('f2',F,'[angry, slow] Yo te conozco. Tú eras el repartidor... en el dos mil seis.',.25),
('a7',B,'[shocked] ¡¿What?! ¡El boss era el delivery guy!',.15),
('f3',F,'[furious] ¿Dónde... está... mi pizza?',.35),
('j3',J,'[very nervous, stuttering] Este... yo... no sabo.',.35),
('a8',B,'[shouting] ¡Se dice, no sé!',.6),
('a9',B,'[amazed, quiet] Bro... lo dije bien. [shouting, excited] ¡Lo dije bien!',.15),
('n1',N,'[crying with joy] ¡Mi hijo ya habla español!',.2),
('j4',J,'[ashamed] Está bien. Me la comí yo. Es que tenía hambre.',.25),
('d1',M,'[furious, shouting] ¡Veinte años esperando esa pizza!',.12),
('a10',B,'[excited] Doña Lola saca su chancla. Mi mamá saca la suya. ¡Double chancla, bro!',.45),
('a11',B,'[proud] So, now el boss soy yo. Y Bruno reparte las pizzas.',.15),
('j5',J,'[tired, humble] Llegó un pedido... jefe.',.2),
('a12',B,'[confident] Easy. Yo leo el ticket. [nervous] Cien pizzas. Para el panteón. A medianoche.',.35),
('a13',B,'[scared, whispering] Bro... ¿quién pide cien pizzas en un cemetery? [urgent] ¿Voy, o renuncio? ¡Ustedes deciden!',1.3)]
VEL=1.08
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
