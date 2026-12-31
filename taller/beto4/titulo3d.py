# titulos 3D con textura para las portadas: python titulo3d.py carpeta 1,2,3,4 [escala]
import sys
import os;sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','beto'))
from lib import *
o=sys.argv[1];K_=float(sys.argv[3]) if len(sys.argv)>3 else 1
w=bpy.data.worlds.new('w');SC.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.38,.5,1);w.node_tree.nodes['Background'].inputs[1].default_value=.42
cd=bpy.data.cameras.new('c');CM=bpy.data.objects.new('c',cd);SC.collection.objects.link(CM);SC.camera=CM;CM.location=(0,-8,-.9);CM.rotation_euler=(math.pi/2+.11,0,0);cd.lens=50
TX={'8':(('LA CHANCLA DE','AÑO NUEVO'),dict(h='ffc21a',h2='ff9a12',borde='0a3a6a',luz='ff5fb0')),'7':(('EL OTRO','BETO'),dict(h='ff3a2a',h2='c8102a',borde='1a1030',luz='38c8ff')),'6':(('LA FIESTA DEL','PANTEÓN'),dict(h='a8ff2a',h2='38d86a',borde='4a1a8c',luz='c06bff')),'5':(('¿DÓNDE ESTÁ MI','PIZZA?'),dict(h='ffb40a',h2='ff7a12',borde='7a0f0a',luz='ff5a3a')),'1':(('LA CASA','EMBRUJADA'),dict(h='22b4ff',h2='a8ecff',borde='3a1c9c',luz='a06bff')),'2':(('LA DOÑA DEL','SÓTANO'),dict(h='ffab00',h2='ffc81e',borde='8a2a08',luz='ff8a2a')),
 '3':(('EL GATO CON','CORBATA'),dict(h='ff7a0a',h2='8f3204',borde='16307a',luz='5fa0ff')),'4':(('LLEGÓ MI','MAMÁ'),dict(h='ff1f74',h2='ff5a9c',borde='0a5a5c',luz='40e0d0'))}
def vor(m,color,esc,umbral=.18): # hoyos de queso
    n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;co=n.new('ShaderNodeTexCoord');v=n.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=esc;l.new(co.outputs['Object'],v.inputs['Vector']);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=umbral;r.color_ramp.elements[1].position=umbral+.03;l.new(v.outputs['Distance'],r.inputs[0]);mx=n.new('ShaderNodeMixRGB');l.new(r.outputs[0],mx.inputs[0]);mx.inputs[1].default_value=rgb(color);l.new(src,mx.inputs[2]);l.new(mx.outputs[0],b.inputs['Base Color']);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.9;bp.inputs['Distance'].default_value=.06;l.new(r.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
for q in sys.argv[2].split(','):
    for ob in list(bpy.data.objects):
        if ob is not CM:bpy.data.objects.remove(ob)
    coleccion('t');li,e=TX[q];r=random.Random(int(q)+4)
    if q=='3':m=mat(e['h'],.35,coat=.6,tex='rayas',esc=1.3,h2=e['h2'],bump=.3)
    elif q=='1':m=mat(e['h'],.12,em=.12,coat=1.,tex='ruido',esc=2.5,h2=e['h2'],bump=.25)
    else:m=mat(e['h'],.28,coat=.7,tex='ruido',esc=3,h2=e['h2'],bump=.15)
    if q=='2':vor(m,'b85f00',2.6)
    bo=mat(e['borde'],.3,.2,coat=.6);y=0
    for k,(t,W_,zc) in enumerate(((li[0],3.75 if len(li[0])>8 else 3.1,.62),(li[1],5.1 if len(li[1])>5 else 4.5,-.45))):
        ob=texto(t,1,(0,0,0),m,ex=.11);d=ob.data;d.bevel_depth=.028;d.bevel_resolution=4;d.space_character=(1.1 if q in'5678' else .98);bpy.context.view_layer.update();s=min(W_/ob.dimensions.x,(.98 if k else .62)/ob.dimensions.y*1.05)
        ob.scale=(s,s*(1.06),s);ob.location=(0,-.16*k,zc);b2=texto(t,1,(0,.12,zc),bo,ex=.12);b2.data.offset=.05;b2.data.bevel_depth=.02;b2.data.space_character=(1.1 if q in'5678' else .98);b2.scale=ob.scale;b2.location=(0,.12-.16*k,zc-.02)
        if q in'125678': # chorritos
            bpy.context.view_layer.update();ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh();P=[ob.matrix_world@v.co for v in me.vertices];z0=min(p.z for p in P if p.z>zc-.6);xs=sorted({round(p.x,2) for p in P if p.z<z0+.05});ev.to_mesh_clear();ult=-9
            for x in xs:
                if x-ult>.27 and r.random()<.55:ult=x;L=r.uniform(.06,.30);ra=r.uniform(.035,.055);capsula(ra*1.15,L,m,ra*.8,loc=(x,-.16*k-.09,z0-L+.05),seg=16)
    if q=='4':
        fl=mat('fff3dc',.4,coat=.4);am=mat('ffc62e',.4,coat=.4)
        for x,z,s in((-2.25,.55,.26),(2.25,.62,.30),(-2.35,-.75,.20),(2.35,-.78,.22)):
            [esfera(s*.5,(x+s*.55*math.cos(i*1.2566+.3),-.3,z+s*.55*math.sin(i*1.2566+.3)),fl,esc=(1,.4,1)) for i in range(5)];esfera(s*.36,(x,-.42,z),am,esc=(1,.6,1))
    if q=='3':
        for x in(-1,1): # bigotes de gato
            for i in(-1,0,1):tubo([(x*2.2,-.1,-.45+i*.12),(x*2.45,-.2,-.42+i*.22),(x*2.72,-.15,-.42+i*.34)],.018,mat('fff6e6',.4),rs=[1,.8,.2])
    luz('AREA',(-2.5,-5,4),330,'fff3e2',2.,(0,0,0));luz('AREA',(3,-4,-3),70,e['luz'],2,(0,0,-.3),sombra=False);luz('AREA',(0,3,3.5),380,e['luz'],3,(0,0,0),sombra=False)
    SC.render.engine='BLENDER_EEVEE';SC.view_settings.view_transform='AgX';SC.view_settings.look='AgX - Punchy';SC.view_settings.exposure=.5;SC.render.film_transparent=True;SC.render.resolution_x=int(1080*K_);SC.render.resolution_y=int(520*K_);SC.eevee.taa_render_samples=48 if K_>.9 else 8;I=SC.render.image_settings;I.file_format='PNG';I.color_mode='RGBA';SC.render.filepath=f'{o}/t{q}.png';bpy.ops.render.render(write_still=True)
sys.stdout.flush();os._exit(0)
