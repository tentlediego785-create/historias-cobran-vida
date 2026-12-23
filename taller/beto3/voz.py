import json,base64,urllib.request,os,subprocess
B='TX3LPaxmHKxFdv7VOQHJ';J='N2lVS1w4EtoT3dr4eOWO';F='pqHfZKP75CvOlQylNhV4';G='OLmSqlYzB06EIKJRy5b0' # don Michi = Murdock
# (id, voz, texto, silencio despues)
L=[('a1',B,'[nervous] Part three, bro. Hay alguien en el attic. Pero yo soy muy valiente... so, yo subo.',.15),
('a2',B,'[whispers] Las stairs hacen, like, creak. Y la puerta... se abre sola. Otra vez.',.2),
('a3',B,'Está lleno de boxes y spider webs. Y en la window... hay una sombra. ¡Con horns!',.12),
('a4',B,'[scared] ¡Es el devil, bro! Yo agarro una broom, cierro los eyes, y grito.',.1),
('a5',B,'[shouting] ¡Cuidado! ¡Yo sabo karate!',.45),
('m1',G,'[calm, unimpressed] Se dice... yo sé karate.',.3),
('a6',B,'[confused] Yo abro los eyes. Y no es el devil. [excited] ¡Es un gato! ¡Con corbata, bro! ¡Y habla mejor que yo!',.15),
('m2',G,'[proud] Soy don Michi, el dueño de esta casa. Los fantasmas solo me rentaban.',.15),
('a7',B,'[worried] But... la señora me dijo que la casa es mía.',.12),
('m3',G,'[amused] Será tuya, si dices una sola frase en español. Sin inglés.',.15),
('a8',B,'[confident] Easy.',.45),
('m4',G,'[deadpan] Ya perdiste.',.15),
('a9',B,'¡Wait, wait! ¡Otra vez! [concentrating, slow] Yo... quiero... vivir... en esta... casa.',.3),
('m5',G,'[surprised] Muy bien, muchacho. Lo lograste.',.12),
('a10',B,'[excited] ¡Yes! ¡Thank you, bro!',.4),
('m6',G,'[sighs] Y la perdiste otra vez.',.2),
('a11',B,'Al final, hacemos un deal. Yo vivo aquí for free, y él se come mis pizzas. With extra tuna.',.15),
('a12',B,'[curious] Pero... oye, Michi. ¿Por qué pediste dos pizzas?',.2),
('m7',G,'[serious] Yo no pedí nada. No tengo pulgares.',.45),
('a13',B,'[scared] So... ¿quién pidió las pizzas?',.3),
('a14',B,'[whispers] And then, mi phone empieza a sonar. Cuarenta y siete missed calls.',.2),
('a15',B,'[terrified] No es un ghost. Es worse, bro. [shouting] ¡Es mi mamá!',.2),
('a16',B,'[panicked] Son las cuatro de la mañana. ¿Contesto... o me hago el dormido? ¡Ustedes deciden!',1.3)]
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
