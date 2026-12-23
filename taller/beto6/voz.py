import json,base64,urllib.request,os,subprocess
B='TX3LPaxmHKxFdv7VOQHJ';J='N2lVS1w4EtoT3dr4eOWO';F='pqHfZKP75CvOlQylNhV4';G='OLmSqlYzB06EIKJRy5b0' ;N='TNI5EQSCUrYwvhb2wpzt' # don Michi = Murdock, mama = Soraya
M='tbfu7H6JPPlpF9clW89V' # dona Lola = Emma
C='JBFqnCBsd6RMkjVDRZzb' # senor Calaca = George
# (id, voz, texto, silencio despues)
L=[('a1',B,'[nervous] Part six, bro. Son las doce de la noche. Traigo one hundred pizzas... al panteón.',.15),
('a2',B,'[whispering] Yo digo: ¿Hola? ¿Delivery? [scared] Y de repente... se mueve la tierra.',.3),
('a3',B,'[shouting, scared] ¡Sale una mano! ¡Sale otra mano! ¡Skeletons, bro! ¡Everywhere!',.15),
('j1',J,'[terrified, shouting] ¡Yo renuncio!',.12),
('a4',B,'[annoyed] Y Bruno se va corriendo. Coward.',.25),
('c1',C,'[deep, slow, menacing] ¿Quién trajo... las pizzas?',.3),
('a5',B,'[trembling, quiet] Yo... señor Calaca.',.4),
('c2',C,'[overjoyed, shouting] ¡Por fin! ¡Que empiece la fiesta!',.15),
('a6',B,'[amazed, excited] Wait, what? ¡Es un party, bro! Hay luces, hay música, ¡hay un skeleton con guitarra!',.15),
('c3',C,'[delighted] ¡Mmm! ¡Qué rica pizza!',.35),
('a7',B,'[confused] Pero se le cae toda, bro. No tiene stomach.',.2),
('a8',B,'[excited] Me sacan a bailar. Y yo, like, super cool... [disappointed] me caigo. Enfrente de todos.',.3),
('a9',B,'[embarrassed] So... yo digo: Perdón. Es que estoy muy... embarazado.',.7),
('c4',C,'[shocked, slow] ¿Embarazado?',.25),
('a10',B,'[confident] Sí, señor. Super embarazado.',.25),
('c5',C,'[shouting, overjoyed] ¡Va a tener un bebé!',.15),
('a11',B,'[confused] Y todos lloran. Me dan flores. Me dan un biberón. Y yo, like... ¿why?',.2),
('n1',N,'[shouting, crying with joy] ¡¿Voy a ser abuela?!',.12),
('a12',B,'[panicked] ¡Mi mamá! ¡¿How did you llegar?!',.2),
('n2',N,'[tender, laughing] Ay, mijo. Se dice: me da pena.',.35),
('a13',B,'[flat, realizing] Oh. So... no hay baby.',.25),
('c6',C,'[sad, disappointed] Ya habíamos comprado el pastel.',.25),
('a14',B,'[normal] Anyway, pido mi propina. Y el señor Calaca me da... [confused] una pala.',.25),
('c7',C,'[sinister, slow, whispering] Ya te apartamos tu lugar... Beto.',.35),
('a15',B,'[terrified, whispering] Bro... esa tumba tiene mi nombre. [urgent] ¿La abro, o me voy? ¡Ustedes deciden!',1.3)]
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
