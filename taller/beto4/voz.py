import json,base64,urllib.request,os,subprocess
B='TX3LPaxmHKxFdv7VOQHJ';J='N2lVS1w4EtoT3dr4eOWO';F='pqHfZKP75CvOlQylNhV4';G='OLmSqlYzB06EIKJRy5b0' ;N='TNI5EQSCUrYwvhb2wpzt' # don Michi = Murdock, mama = Soraya
# (id, voz, texto, silencio despues)
L=[('a1',B,'[whispers] Part four, bro. Yo me hago el dormido. Pero mi mamá... no para de llamar.',.15),
('a2',B,'[nervous] Cuarenta y ocho calls. Cuarenta y nine. Y luego... silencio.',.35),
('a3',B,'[relieved] Phew. I am safe, bro.',.9),
('n1',N,'[shouting] ¡Roberto! ¡Ábreme, que ya sé que estás despierto!',.15),
('a4',B,'[terrified] ¡Mi mamá está afuera! ¡De la haunted house!',.12),
('a5',B,'So, todos corremos a escondernos. Yo, el gato... ¡y hasta los ghosts!',.25),
('n2',N,'[angry] ¡Cuarenta y nueve llamadas, Roberto! ¿Qué, se te cayó el dedo?',.15),
('a6',B,'[nervous] Mom... yo estaba workeando.',.15),
('n3',N,'[confused, annoyed] ¿Que estabas qué?',.2),
('a7',B,'And then, el ghost sale para asustarla.',.1),
('f1',F,'[spooky, slow] ¡Buuuuu!',.35),
('n4',N,'[unimpressed] Tápese, señor. Se va a resfriar.',.2),
('a8',B,'[amazed] ¡Y el ghost se tapa, bro! ¡Con una blanket!',.12),
('a9',B,'[fast, excited] Mi mamá no le tiene miedo a nothing. En diez minutos, barre la casa, hace frijoles, ¡y le plancha la corbata al gato!',.15),
('m1',G,'[pleased] Qué señora tan elegante.',.15),
('a10',B,'[curious] But, mom... ¿cómo supiste que yo estaba aquí?',.15),
('n5',N,'[smug] ¿Y quién crees que pidió las dos pizzas?',.3),
('a11',B,'[shocked] ¡¿Tú fuistes?!',.15),
('n6',N,'[firm] Se dice... ¡tú fuiste!',.2),
('a12',B,'[sad] Bro... everybody es mi maestro de español.',.2),
('a13',B,'[whispers] Pero de repente, mi mamá mira al ghost. Y se pone a llorar.',.3),
('n7',N,'[emotional, trembling] ¿Papá?',.4),
('f2',F,'[crying, tender] ¡Mija!',.3),
('a14',B,'[shouting] ¡Wait! ¡El ghost es mi abuelo!',.2),
('a15',B,'[panicked] Bro... ¡y yo le cobré la pizza! ¿Le digo sorry... o le pido mi domingo? ¡Ustedes deciden!',1.3)]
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
