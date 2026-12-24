# acopla.py escenas_hd salida plan.json : corta/alarga las escenas de video y mueve nuestras frases a donde el personaje abre la boca.
# plan: {"escena": {"tramos":[[desde,hasta,lentitud,recorte opcional w:h:x:y en 992x1728]...], "voces":{"frase":segundo}, "fin":seg}} (segundos ya en el tiempo de salida). Sin plan, la escena pasa igual
import json,sys,subprocess,shutil,os
A,B,P=sys.argv[1:4];P=json.load(open(P));E=json.load(open(A+'/esc.json'));os.makedirs(B,exist_ok=True)
for e in E:
    k=str(e['k']);p=P.get(k,{});s,d=f'{A}/t{k}.mp4',f'{B}/t{k}.mp4'
    if 'tramos' in p:
        f='';n=len(p['tramos'])
        for i,(a,b,z,*c) in enumerate(p['tramos']):f+=f'[0:v]trim={a}:{b},setpts={z}*(PTS-STARTPTS)'+(f',crop={c[0]},scale=992:1728:flags=lanczos,setsar=1' if c else ',setsar=1')+(',minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1:scd=none' if z!=1 else ',fps=24')+f'[v{i}];'
        f+=''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}[o]'
        subprocess.run(['ffmpeg','-v','error','-y','-i',s,'-filter_complex',f,'-map','[o]','-crf','12','-preset','fast','-pix_fmt','yuv420p',d],check=True);e['D']=sum((b-a)*z for a,b,z,*_ in p['tramos'])
    else:shutil.copy(s,d)
    e['b']=[(i,p.get('voces',{}).get(str(i),t),x) for i,t,x in e['b']];e['fin']=p.get('fin',max(t+x for _,t,x in e['b'])+.2)
json.dump(E,open(B+'/esc.json','w'));print([(e['k'],round(e['D'],2),round(e['fin'],2)) for e in E])
