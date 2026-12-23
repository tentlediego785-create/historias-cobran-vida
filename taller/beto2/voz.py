import json,base64,urllib.request,os,subprocess
B='TX3LPaxmHKxFdv7VOQHJ';J='N2lVS1w4EtoT3dr4eOWO';F='pqHfZKP75CvOlQylNhV4';M='tbfu7H6JPPlpF9clW89V'
# (id, voz, texto, silencio despues)
L=[('a1',B,'[excited] Part two, bro. Alguien toca la puerta del sótano... y yo tengo la llave de gold.',.1),
('a2',B,'El ghost me dijo, nunca la abras. [mischievous] So, obviously... yo abrí.',.35),
('a3',B,'[nervous] Está super dark. Yo bajo las stairs, one by one. Y huele a, like... feet.',.15),
('a4',B,'[whispers] Hello? ¿Hay alguien there?',.55),
('d1',M,'[furious] ¡Veinte años! ¡Veinte años aquí encerrada!',.1),
('a5',B,'[scared] ¡Es una señora floating! ¡Con curlers, bro! ¡Y tiene una chancla en la mano!',.12),
('d2',M,'[angry] ¿Y tú quién eres? ¿Dónde está mi Chuy?',.15),
('a6',B,'[nervous] Um... yo soy Beto. Y Chuy... ya está morido.',.2),
('d3',M,'[annoyed] ¡Se dice, muerto! ¡Y eso ya lo sé, menso! ¡Yo también!',.15),
('a7',B,'So, la señora me explica everything.',.1),
('d4',M,'[dramatic] Chuy pidió la pizza sin queso, porque yo hago mi propio queso. Bajé por él... ¡y se me cerró la puerta!',.2),
('a8',B,'Yo prendo la light... ¡y hay queso everywhere! Cheese de veinte años, bro. [disgusted] ¡Por eso olía a feet!',.12),
('d5',M,'[shouting] ¡Chuy! ¡Ven acá!',.2),
('a9',B,'¡Y el ghost regresa! Volando, y super scared.',.12),
('f1',F,'[nervous] Mi amor... te juro que ya te iba a abrir.',.15),
('d6',M,'[angry] ¿En veinte años, Chuy?',.2),
('a10',B,'[shouting] ¡La chancla sale volando! ¡Chuy se agacha! ¡Y me pega a mí! [sad] ¡Pero yo no hice nothing, bro!',.2),
('a11',B,'Pero luego, ella le pone el queso a la pizza. Se la comen together, se dan un hug... ¡y brillan los dos!',.12),
('d7',M,'[warm] Gracias, mijo. Cuida la casa... y cómete el queso.',.25),
('a12',B,'[happy] So, ahora yo tengo una casa, y forty quesos. [nervous] And then... me llega otro order.',.15),
('a13',B,'[whispers] Dos pizzas. Para esta misma casa. Para el attic.',.5),
('a14',B,'[scared] Bro... alguien está upstairs. ¿Subo, o me voy corriendo? ¡Ustedes deciden!',1.3)]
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
