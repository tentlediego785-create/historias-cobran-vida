import json,base64,urllib.request,os,subprocess
B='TX3LPaxmHKxFdv7VOQHJ';J='N2lVS1w4EtoT3dr4eOWO';F='pqHfZKP75CvOlQylNhV4';G='OLmSqlYzB06EIKJRy5b0' ;N='TNI5EQSCUrYwvhb2wpzt' # don Michi = Murdock, mama = Soraya
M='tbfu7H6JPPlpF9clW89V' # dona Lola = Emma
C='JBFqnCBsd6RMkjVDRZzb' # senor Calaca = George
O='onwK4e9ZLuTAKqWW03F9' # el otro Beto = Daniel
# (id, voz, texto, silencio despues)
L=[('a1',B,'[nervous] Part seven, bro. Voy a abrir la tumba. Mi propia tumba.',.15),
('a2',B,'[determined] Agarro la pala. Cavo, y cavo, y cavo... [confused] y hay una puerta.',.25),
('a3',B,'[confident] Yo digo: easy. [screaming] ¡Y me caigo!',.45),
('a4',B,'[panicked, shouting] ¡Help! ¡Una ropa! ¡Tírenme una ropa!',.2),
('c1',C,'[confused, slow] ¿Ropa? Bueno...',.35),
('a5',B,'[annoyed] Y me tiran un vestido. A dress, bro.',.2),
('a6',B,'[shouting, frustrated] ¡No! ¡Ropa! ¡Para subir!',.15),
('n1',N,'[laughing] Ay, mijo. ¡Se dice cuerda!',.35),
('a7',B,'[whispering] Y de repente... se prende una luz. [amazed] Y dice: Beto\'s Pizza.',.3),
('c2',C,'[warm, proud] No era tu tumba, muchacho. ¡Era tu negocio!',.2),
('a8',B,'[crying with joy] ¿Mi propio business? ¡Soy el jefe, bro!',.2),
('a9',B,'[excited] Hay un horno. Hay mesas. Hay clientes... [hesitant] un poquito muertos.',.2),
('a10',B,'[proud] Y suena el teléfono. Yo digo: ¡Bueno! ¡Beto\'s Pizza!',.3),
('o1',O,'[calm, elegant] Buenas noches. Una pizza, por favor. A nombre de Beto.',.3),
('a11',B,'[confused] ¿Beto? No, no. Yo soy Beto.',.4),
('o2',O,'[calm, sinister, slow] No. Beto... soy yo.',.4),
('a12',B,'[scared, whispering] Y se abre la puerta... [screaming] ¡Y soy yo! ¡Otro yo!',.3),
('o3',O,'[charming, elegant] Damas y caballeros, es un verdadero placer saludarlos.',.25),
('a13',B,'[horrified, shouting] ¡Habla perfect español!',.15),
('n2',N,'[moved, delighted] ¡Ay, qué bonito habla mi hijo!',.2),
('a14',B,'[offended, shouting] ¡Mamá! ¡Tu hijo soy yo!',.2),
('n3',N,'[suspicious, stern] A ver. Digan: ferrocarril.',.3),
('o4',O,'[calm, proud, rolling the r] Ferrocarril.',.3),
('a15',B,'[nervous, struggling] Fe... fero... [defeated] fuh-row-car-reel.',.6),
('n4',N,'[shouting, joyful] ¡Este es mi Beto!',.3),
('o5',O,'[whispering, sinister, slow] Ahora... tu vida es mía.',.35),
('a16',B,'[terrified, whispering] Bro... tiene los ojos rojos. [urgent] ¿Quién se queda? ¿Él, o yo? ¡Ustedes deciden!',1.3)]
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
