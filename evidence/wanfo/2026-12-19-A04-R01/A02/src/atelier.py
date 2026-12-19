"""Blender 4.3+. Build globally oriented individual stocks from the tested triangles."""
import bpy, bmesh, math, json, os, sys
from mathutils import Vector, Euler
from pathlib import Path
from math import pi,atan,radians
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.name='万佛殿 · 南东头 | A02 局部试验'
s.unit_settings.system='METRIC';s.unit_settings.scale_length=0.0153;s.unit_settings.length_unit='MILLIMETERS'
s.render.engine='CYCLES';s.cycles.samples=12;s.cycles.use_denoising=False;s.cycles.max_bounces=5;s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=2
s.cycles.transparent_max_bounces=2;s.cycles.sample_clamp_indirect=3
s.render.image_settings.file_format='PNG';s.render.resolution_percentage=100
s.render.film_transparent=False
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.world=bpy.data.worlds.new('天光 · 棉纸')
s.world.use_nodes=True
w=s.world.node_tree;L=w.links.new
bg=w.nodes.get('Background');bg.inputs[0].default_value=(.96,.935,.875,1);bg.inputs[1].default_value=.57
camBG=w.nodes.new('ShaderNodeBackground');camBG.inputs[0].default_value=(1,.967,.90,1);camBG.inputs[1].default_value=2.95;camBG.location=(-200,-180)
lp=w.nodes.new('ShaderNodeLightPath');lp.location=(-620,380)
mix=w.nodes.new('ShaderNodeMixShader');mix.location=(40,180);wo=w.nodes.get('World Output');wo.location=(290,200)
L(lp.outputs['Is Camera Ray'],mix.inputs[0]);L(bg.outputs[0],mix.inputs[1]);L(camBG.outputs[0],mix.inputs[2]);L(mix.outputs[0],wo.inputs[0])
def rgb(hex):
 t=bytes.fromhex(hex);return tuple(pow(((v/255)+.055)/1.055,2.4) for v in t)+(1,)
palette={
 'block':['432119','853F30','B17953'],'hua':['521F16','803629','B07652'],'gong':['49201B','834336','AC714D'],
 'dark':['361E1A','662F27','AD633F'],'beam':['42231B','874630','AA724F'],'pin':['6A3418','C67C2F','FFE4AD'],
 'purlin':['532B20','87432F','B97A50'],'raf':['50281C','783A2A','BB7851'],'post':['5E3527','976049','D3A067'],
 'ang':['231915','693027','99513B'],'ochre':['805839','BC925C','D7B879']}
names={'block':'斗 · 赤褐','gong':'栱 · 赭','hua':'华栱 · 朱','ang':'昂 · 深栗','post':'柱 · 素木','dark':'枋 · 绛','pin':'方销 · 黄','raf':'椽 · 朱','purlin':'槫 · 茶','beam':'栿 · 栗','ochre':'卷杀底 · 浅赭'}
mats={}
def wood(kind,axis):
 key=(kind,axis)
 if key in mats:return mats[key]
 m=bpy.data.materials.new(names[kind]+' '+axis);m.use_nodes=True;mats[key]=m
 cols=palette[kind]
 m.diffuse_color=rgb(cols[1]);nt=m.node_tree;nodes=nt.nodes;link=nt.links.new;nodes.clear()
 def node(typ,x,y):
    n=nodes.new('ShaderNode'+typ);n.location=(x,y);return n
 out=node('OutputMaterial',900,200)
 bs=node('BsdfPrincipled',580,200);bs.inputs['Roughness'].default_value=.61;bs.inputs['Specular IOR Level'].default_value=.26
 link(bs.outputs[0],out.inputs[0])
 tc=node('TexCoord',-1600,100);ob=node('ObjectInfo',-1600,-185)
 mp=node('Mapping',-1340,185)
 # Longitudinal grain follows the rakes of the angled timbers, not the world axes.
 angle={'X':(0,0,0),'Y':(0,0,-pi/2),'Z':(0,pi/2,0),'A':(-atan(21/47),0,-pi/2),'R':(-atan(1346/3214),0,-pi/2)}[axis]
 mp.inputs['Rotation'].default_value=angle
 mp.inputs['Scale'].default_value=(.022,.215,.348)
 link(tc.outputs['Object'],mp.inputs['Vector'])
 off=node('VectorMath',-1090,185);off.operation='ADD';link(mp.outputs[0],off.inputs[0])
 shift=node('Math',-1310,-200);shift.operation='MULTIPLY';shift.inputs[1].default_value=83.;link(ob.outputs['Random'],shift.inputs[0]);link(shift.outputs[0],off.inputs[1])
 def noise(x,y,scale,detail,dist):
    q=node('TexNoise',x,y);q.inputs['Scale'].default_value=scale;q.inputs['Detail'].default_value=detail;q.inputs['Roughness'].default_value=.58;q.inputs['Distortion'].default_value=dist;link(off.outputs[0],q.inputs[0]);return q
 a=noise(-808,571,.56,4.1,.29);b=noise(-808,211,4.7,3.1,.72);c=noise(-808,-180,13.2,1.7,.24)
 def blend(x,y,i,j,w):
    q=node('MixRGB',x,y);q.inputs[0].default_value=w;link(i,q.inputs[1]);link(j,q.inputs[2]);return q.outputs[0]
 field=blend(-530,412,a.outputs[0],b.outputs[0],.46)
 field=blend(-280,343,field,c.outputs[0],.17)
 r=node('ValToRGB',0,390);r.color_ramp.interpolation='EASE'
 e=r.color_ramp.elements;e[0].position=.33;e[0].color=rgb(cols[0]);e[1].position=.70;e[1].color=rgb(cols[2]);e.new(.52).color=rgb(cols[1])
 link(field,r.inputs[0]);link(r.outputs[0],bs.inputs['Base Color'])
 bump=node('Bump',276,-110);bump.inputs['Strength'].default_value=.34;bump.inputs['Distance'].default_value=.05
 link(blend(-320,-107,b.outputs[0],c.outputs[0],.33),bump.inputs['Height'])
 bevel=node('Bevel',32,-310);bevel.inputs['Radius'].default_value=.19;bevel.samples=4
 link(bevel.outputs[0],bump.inputs['Normal']);link(bump.outputs[0],bs.inputs['Normal'])
 return m
def collection(name):
 c=bpy.data.collections.new(name);s.collection.children.link(c);return c
colls=[collection(n) for n in ['00  镜头与照明','01  柱、额与栌斗','02  第一跳与泥道瓜子栱','03  第二跳与泥道慢栱','04  瓜子栱与下栿','05  头昂与慢栱','06  二昂、令栱与耍头','07  替木、上栿与枋','08  撩风槫','09  檐椽取样 · 示意']]
data=json.loads(Path('stock.json').read_text());check=json.loads(Path('stock_check.json').read_text());order=check['order'];objs={}
for i,k in enumerate(order):
 row=data[k];vs=row['v'];fs=row['f']
 center=tuple(round((max(t[j] for t in vs)+min(t[j] for t in vs))*.5) for j in range(3))
 mesh=bpy.data.meshes.new(k+' | study')
 mesh.from_pydata([tuple(x[j]-center[j] for j in range(3))for x in vs],[],fs)
 if mesh.validate(verbose=True):raise RuntimeError('invalid '+k)
 mesh.update();mesh.set_sharp_from_angle(angle=radians(26))
 for pol in mesh.polygons:pol.use_smooth=True
 obj=bpy.data.objects.new(f'{i+1:02d}  {k}  '+row['name'],mesh);obj.location=center
 objs[k]=obj;colls[row['tier']].objects.link(obj)
 mesh.materials.append(wood(row['paint'],row['ax']))
 if row['paint'] in ('gong','hua','ang','beam'):
  mesh.materials.append(wood('ochre',row['ax']))
  for p in mesh.polygons:
   if p.normal.z<-.25 and (row['paint']=='gong' or (row['paint']=='hua' and k.startswith('H')) or (row['paint']=='ang' and p.center.y+center[1]<-72)):
    p.material_index=1
 for attr,val in [('ID',k),('序号',i+1),('对象',row['name']),('出处',row['ref']),('限定',row['note']),('核验状态','隐蔽做法假设' if k in ['P03','Y02'] else 'R侧输入，非实物认定' if '703' in row['note'] else '设计推定'),('下方指定件',' / '.join(row['parents'])),('位置','万佛殿 | 南东头 | 设计推定试作')]:
  obj[attr]=val
 obj.color=rgb(palette[row['paint']][1])
s['基准']='X 东，Y 北（殿内），Z 向上，零点位于柱顶。1 BU=15.3 mm。'
s['范围']='南东头单柱试验。第三、四跳合计按R侧703毫米输入。未复原不对称、沉降或修补。'
s['接触']='模型零间隙理想配合。网格无渲染倒角修改器。着色倒角仅用于 Cycles。'
s['来源']='刘畅、廖慧农、李树盛《山西平遥镇国寺万佛殿与天王殿精细测绘报告》'
# Named camera views; parallel projection. All evidence geometry is static.
def lamp(name,xyz,power,size,color):
 d=bpy.data.lights.new(name,'AREA');o=bpy.data.objects.new(name,d);colls[0].objects.link(o)
 o.location=xyz;o.rotation_euler=(Vector((0,-18,62))-o.location).to_track_quat('-Z','Y').to_euler()
 d.shape='DISK';d.size=size;d.energy=power;d.color=color
 return o
lamp('主光', (149,-309,318),1450000,168,(1,.91,.78))
lamp('天窗',(-210,128,242),2200000,157,(1,.92,.82))
lamp('侧光',(335,155,100),611000,268,(.77,.88,1))
lamp('反光',(-125,-214,-56),187000,215,(1,.93,.85))
lamp('地面漫反射',(155,-87,-200),424000,254,(1,.93,.82))
bpy.context.view_layer.update()
def cam(name,pos,ratio,select=None,pad=1.09):
 d=bpy.data.cameras.new(name);o=bpy.data.objects.new(name,d);colls[0].objects.link(o)
 d.type='ORTHO';d.clip_start=.5;d.clip_end=5000
 select=select or objs
 v=Vector(pos).normalized();rot=(-v).to_track_quat('-Z','Y');o.rotation_euler=rot.to_euler()
 coords=[(rot.inverted()@(objs[k].matrix_world@vert.co)) for k in select for vert in objs[k].data.vertices]
 lo=Vector([min(p[i]for p in coords)for i in range(3)]);hi=Vector([max(p[i]for p in coords)for i in range(3)])
 center=(hi+lo)/2
 o.location=(rot@center)+v*770
 d.ortho_scale=max((hi-lo).x,(hi-lo).y*ratio)*pad
 d.passepartout_alpha=1.
 return o
c1=cam('01  东南仰视',(1,-.61,-.255),1.18,pad=1.084)
c2=cam('02  正南',(0,-1,0),1,pad=1.11)
c3=cam('03  东侧正投影',(1,0,0),1.08)
c4=cam('04  室内向外',(-1,.85,-.26),1.18)
c5=cam('05  下昂近景',(1,-.52,-.24),1.36,['A01','A02','Y01','H02','L01','T01'],.86)
c6=cam('06  柱头向上拆看',(.85,-.96,.78),1.32,order[:18],1.095)
from mathutils import Matrix
q=json.loads(Path('camera.json').read_text())
camdata=bpy.data.cameras.new('07  图2-27 近似机位')
c7=bpy.data.objects.new(camdata.name,camdata);colls[0].objects.link(c7)
c7.location=q['pos'];c7.rotation_euler=Matrix(q['rot']).to_euler()
camdata.clip_start=.1;camdata.clip_end=5000;camdata.type='PERSP';camdata.sensor_fit='HORIZONTAL';camdata.sensor_width=36
cw,ch=q['native_size'];camdata.lens=36*q['f']/cw
camdata.shift_x=(cw*.5-q['center'][0])/cw;camdata.shift_y=(q['center'][1]-ch*.5)/cw
c8=cam('08  下昂与外侧支承剖视',(1,-.4,.27),1.32,['A01','A02','D20S','G02S','M02S','L01','Y01','D50S','Y02','D40S','D30S'],1.12)
c9=cam('09  外檐背侧',(-.85,-.64,.36),1.18)
s.camera=c1;s.render.resolution_x=1770;s.render.resolution_y=1500;s.cycles.samples=24
# Usable viewport with presentation lights hidden only in viewport.
for o in colls[0].objects:o.hide_set(True)
for screen in bpy.data.screens:
 for a in screen.areas:
  if a.type=='VIEW_3D':
   v=a.spaces.active;v.clip_end=5000;v.clip_start=.1;v.overlay.show_overlays=False
   v.region_3d.view_location=(0,-12,66);v.region_3d.view_distance=442;v.region_3d.view_rotation=c1.rotation_euler.to_quaternion();v.region_3d.view_perspective='ORTHO'
   v.shading.type='SOLID';v.shading.color_type='MATERIAL';v.shading.show_cavity=True;v.shading.cavity_type='WORLD';v.shading.show_shadows=True
bpy.context.view_layer.update()
bpy.data.texts.new('说明 · READ ME').write('万佛殿   |   南东头   |   A02\n\n'+s['来源']+'\n'+s['基准']+'\n'+s['范围']+'\n'+s['接触']+'\n\n本文件的序号为一条理想几何装配路径，不表示历史施工次序。可在大纲视图中按组隐藏，单件属性中查阅来源和限制。P03 方销、Y02 分件纯属候选，椽为取样。A02 指构件时为二昂。相机 07 近似匹配报告图2-27。\n\n'+ '\n'.join(f"{i+1:02d}  {k}  {data[k]['name']}   {data[k]['ref']}   {data[k]['note']}" for i,k in enumerate(order)))
bpy.ops.wm.save_as_mainfile(filepath=str(Path('Wanfo_A02.blend').resolve()),compress=True)
