import json,base64,urllib.request,os,subprocess
B='TX3LPaxmHKxFdv7VOQHJ';J='N2lVS1w4EtoT3dr4eOWO';F='pqHfZKP75CvOlQylNhV4'
# (id, voz, texto, silencio despues)
L=[('a1',B,'[excited] Bro, son las tres de la mañana, y me llegó el order más weird de mi life.',.1),
('a2',B,'One pizza, sin cheese, para la casa del final de la street. Pero, like... ¡ahí no vive nobody desde hace veinte años!',.15),
('j1',J,'[annoyed] Beto, si no vas tú, no cobras.',.1),
('a3',B,'[resigned] Okay... yo voy. No sabo por qué, pero yo voy.',.2),
('a4',B,'Llego en mi moto, y la gate se abre sola. [sarcastic] Super normal, bro.',.12),
('a5',B,'Toco el doorbell. Nothing. Toco otra vez... y se prende una light allá arriba.',.15),
('a6',B,'[whispers] La puerta se abre, y no hay nobody. Solo un billete de quinientos en el floor.',.1),
('a7',B,'Yo estoy scared. ¡Pero yo también tengo que pagar la renta! So... yo entro.',.12),
('a8',B,'[nervous] And then, yo escucho una voz behind me.',.3),
('f1',F,'[mysterious] Llegas veinte años tarde, muchacho.',.25),
('a9',B,'[scared] Yo volteo, like, slowly. Es un señor con mustache, en bata y chanclas... ¡y está floating, bro!',.1),
('a10',B,'[shouting] ¡Yo grito! ¡Él grita! ¡La pizza grita! [normal] Okay, la pizza no.',.2),
('f2',F,'[sad] Pedí esa pizza en el dos mil seis, y no me puedo ir hasta que me la coma. ¿Me entendiste?',.3),
('a10b',B,'[confused] Um... no sabo.',.15),
('f2b',F,'[angry] ¡Se dice, no sé!',.25),
('a11',B,'So, yo abro la box. El señor se come un slice, llora de happy, ¡y empieza a brillar!',.1),
('a12',B,'And before de desaparecer, me da una llave, like, de gold.',.15),
('f3',F,'[warm] La casa ahora es tuya. [serious] Pero nunca abras el sótano.',.2),
('a13',B,'[whispers] And right then... alguien toca la puerta. From the basement.',.8),
('a14',B,'[urgent] What do I do, bro? ¿Abro la puerta, o agarro mi moto y me voy? ¡Ustedes deciden!',1.3)]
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
