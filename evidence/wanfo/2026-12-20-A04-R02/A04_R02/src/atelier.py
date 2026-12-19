"""Blender 4.3+. Build globally oriented individual stocks from the tested triangles."""
import bpy, bmesh, math, json, os, sys
from mathutils import Vector, Euler
from pathlib import Path
from math import pi,atan,radians
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.name='万佛殿 · 明间两榀 | A04-R02 北补间候选'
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
angles={'X':(0,0,0),'Y':(0,0,-pi/2),'Z':(0,pi/2,0),'A':(-atan(21/47),0,-pi/2),'NA':(atan(21/47),0,-pi/2)}
for side in (0,1):
 for key,slope in {'r0':88/(115+48+(731 if side else 703)/15.3),'r1':61/115,'r2':82/120,'s0':28/58,'s1':37/62,'s2':.71,'e':.212}.items():
  angles[key+str(side)]=((1 if side else -1)*atan(slope),0,-pi/2)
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
 angle=angles[axis]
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
colls=[collection(n) for n in ['00  镜头与照明','01  柱、额与栌斗','02  第一跳与泥道瓜子栱','03  第二跳与泥道慢栱','04  瓜子栱与下栿','05  头昂与慢栱','06  二昂、令栱与耍头','07  替木、上栿与枋','08  撩风槫','09  上下六椽栿','10  六椽栿间隔架','11  四椽栿与隔架','12  下平槫与托脚','13  上平槫与平梁','14  驼峰、蜀柱、叉手及脊槫','15  檐椽 · 取样','16  中段椽 · 取样','17  脊段椽 · 取样','18  飞椽 · 候选']]
studies={i:collection(name) for i,name in enumerate(['19  南檐补间 · 斗子蜀柱及铺作','20  北檐补间 · 斗子蜀柱及铺作','21  跨间 · 额与各层枋','22  跨间 · 七道槫'])}
new_set={'NI_D4LW','NI_D4LE','NI_D5W','NI_D5E'}
mod_set={'X_NF03','X_NF06','X_NF08'}
joint_set={'X_NP02'}|{'X_NF0'+str(i) for i in range(1,9)}
new_dou=collection('23  R02 · 北补间新增四斗')
mod_rail=collection('24  R02 · 北檐三枋局部修形')
remain=collection('25  北檐补间 · 其余通长材')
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
 objs[k]=obj
 layer=studies[0] if k.startswith('I_') else studies[1] if k.startswith('NI_') else studies[3 if row['paint']=='purlin' else 2] if k.startswith('X_') else colls[row['tier']]
 if k in new_set:layer=new_dou;obj['R02']='新增 · 北明补上部斗位据图纸 13、19 推断'
 elif k in mod_set:layer=mod_rail;obj['R02']='原枋局部修改 · 枋栱关系假设'
 elif k in joint_set:layer=remain
 if k in ['I_D4LW','I_D4LE','I_D5E','I_D5W','X_F03','X_F06','X_F08']:obj['R01']='保留南补间已审外形，隐蔽做法待核'
 layer.objects.link(obj)
 mesh.materials.append(wood(row['paint'],row['ax']))
 if row['paint'] in ('gong','hua','ang','beam'):
  mesh.materials.append(wood('ochre',row['ax']))
  for p in mesh.polygons:
   if p.normal.z<-.25 and (row['paint']=='gong' or (row['paint']=='hua' and k.split('_')[-1].startswith('H')) or (row['paint']=='ang' and (p.center.y+center[1]<-72 or p.center.y+center[1]>772))):
    p.material_index=1
 for attr,val in [('ID',k),('序号',i+1),('对象',row['name']),('出处',row['ref']),('限定',row['note']),('核验状态','隐蔽做法假设' if k.split('_')[-1].lstrip('N') in ['P03','Y02'] else '取样轮廓' if row['tier']>=15 else '后檐同类试拟' if k.startswith('N') else '设计推定'),('下方指定件',' / '.join(row['parents'])),('位置','万佛殿 | 明间两榀 | 设计推定试作')]:
  obj[attr]=val
 obj.color=rgb('209e95' if k in new_set else 'be884c' if k in mod_set else palette[row['paint']][1])
s['基准']='X 东，Y 北（南檐 0，北檐 700），Z 向上，零点位于柱顶。1 BU=15.3 mm。'
s['范围']='明间东、西两榀，檐柱轴距290分。南北补间置中。本轮仅修北明补上部。南檐视觉审核结果保持。NF01、NF05 及北檐 NF03、NF06 合材、蜀柱及搭口为试拟。三、四跳合计按南703、北731毫米试配。局部槽口、椽排和柱脚为工作假设，未拟合变形。'
s['补间']='山西文物数字博物馆《万佛殿》、精细测绘报告图纸03、13、19及附件1-2至1-4。北檐上层被遮挡，四个斗位据同类图推断。无栌斗，头跳为半截，外二跳通里一跳。'
s['接触']='模型零间隙理想配合。网格无渲染倒角修改器。着色倒角仅用于 Cycles。'
s['来源']='刘畅、廖慧农、李树盛《山西平遥镇国寺万佛殿与天王殿精细测绘报告》'
# Named camera views; parallel projection. All evidence geometry is static.
def lamp(name,xyz,power,size,color):
 d=bpy.data.lights.new(name,'AREA');o=bpy.data.objects.new(name,d);colls[0].objects.link(o)
 o.location=xyz;o.rotation_euler=(Vector((0,350,85))-o.location).to_track_quat('-Z','Y').to_euler()
 d.shape='DISK';d.size=size;d.energy=power;d.color=color
 return o
lamp('主光', (440,-395,703),7180000,440,(1,.91,.8))
lamp('天窗',(-480,490,590),10400000,488,(1,.94,.88))
lamp('侧光',(390,900,220),4800000,430,(.86,.92,1))
lamp('室内散射',(-240,100,-98),1380000,320,(1,.93,.85))
lamp('地面漫反射',(320,290,-350),1780000,470,(1,.91,.79))
bpy.context.view_layer.update()
def cam(name,pos,ratio,select=None,pad=1.09):
 d=bpy.data.cameras.new(name);o=bpy.data.objects.new(name,d);colls[0].objects.link(o)
 d.type='ORTHO';d.clip_start=.5;d.clip_end=5000
 select=select or objs
 v=Vector(pos).normalized();rot=(-v).to_track_quat('-Z','Y');o.rotation_euler=rot.to_euler()
 coords=[(rot.inverted()@(objs[k].matrix_world@vert.co)) for k in select for vert in objs[k].data.vertices]
 lo=Vector([min(p[i]for p in coords)for i in range(3)]);hi=Vector([max(p[i]for p in coords)for i in range(3)])
 center=(hi+lo)/2
 o.location=(rot@center)+v*1750
 d.ortho_scale=max((hi-lo).x,(hi-lo).y*ratio)*pad
 d.passepartout_alpha=1.
 return o
def group(ids):return [k for k in order if k in ids]
def tier(i,j):return [k for k in order if i<=data[k]['tier']<=j]
front=[k for k in order if k.startswith('I_') or (k.startswith(('E_','W_','X_')) and data[k]['tier']<9 and k[2]!='N')]
center=[k for k in order if k.startswith('I_')]
c1=cam('01  明间全貌 · 东南向西北',(.94,-1,.46),1.42,pad=1.076)
c2=cam('02  南檐正投影 · 三朵铺作',(0,-1,0),1.98,[k for k in front if not k.endswith('P01')],1.11)
c3=cam('03  南补间 · 檐下',(.48,-1,-.26),1.3,center,1.17)
c4=cam('04  南补间 · 侧视',(1,0,0),.99,center,1.13)
c5=cam('05  南檐 · 斗栱仰视',(-.27,-1,-.48),1.82,[k for k in front if not k.endswith('P01')],1.10)
c6=cam('06  明间 · 去椽看两榀',(.79,-1,.51),1.37,tier(1,14),1.073)
c7=cam('07  七道槫 · 俯视',(.28,-.84,1.4),1.14,tier(8,14),1.1)
c8=cam('08  南北补间 · 内架',(-.68,.9,.26),1.51,tier(1,14),1.07)
c9=cam('09  补间 · 里转',(-.45,1,-.25),1.3,center,1.17)
rear=[k for k in order if k.startswith('NI_')]
study=cam('10  北补间上部 · 局部核对',(-.48,1,-.24),1.42,rear,1.15)
c11=cam('11  北檐明间 · 从北向南', (0,1,-.085),2.25,[k for k in order if (k.startswith(('NI_','X_NF','E_N','W_N')) and data[k]['tier']<9 and not k.endswith('P01'))],1.07)
c12=cam('12  北檐外立面 · 隐去柱头', (0,1,0),1.26,rear,1.12)
c13=cam('13  北檐明间 · 斜上方',(-.63,1,.49),1.42,pad=1.07)
s.camera=c13;s.render.resolution_x=2130;s.render.resolution_y=1500;s.cycles.samples=24
# Usable viewport with presentation lights hidden only in viewport.
for o in colls[0].objects:o.hide_set(True)
main=s.view_layers[0];main.name='01 · 两榀全架'
loc=s.view_layers.new('02 · 北补间（长材保留全长）')
for g in loc.layer_collection.children:
 if g.name not in (colls[0].name,studies[1].name,new_dou.name,mod_rail.name,remain.name):g.exclude=True
loc.use=False
for o in colls[0].objects:o.hide_set(True,view_layer=loc)
if bpy.context.window:bpy.context.window.view_layer=loc
for screen in bpy.data.screens:
 for a in screen.areas:
  if a.type=='VIEW_3D':
   v=a.spaces.active;v.clip_end=5000;v.clip_start=.1;v.overlay.show_overlays=False
   v.region_3d.view_location=(0,700,80);v.region_3d.view_distance=237;v.region_3d.view_rotation=study.rotation_euler.to_quaternion();v.region_3d.view_perspective='ORTHO'
   v.shading.type='SOLID';v.shading.color_type='OBJECT';v.shading.show_cavity=True;v.shading.cavity_type='WORLD';v.shading.show_shadows=True
bpy.context.view_layer.update()
bpy.data.texts.new('说明 · READ ME').write('万佛殿   |   明间两榀   |   A04-R02 北檐候选，待视觉审核\n\n'+s['来源']+'\n'+s['基准']+'\n'+s['范围']+'\n'+s['接触']+'\n\n本文件的序号为一条理想几何装配路径，不表示历史施工次序。可在大纲视图中按组隐藏，单件属性中查阅来源和限制。P03 方销、Y02 分件纯属候选，椽为取样。A02 指构件时为二昂。E_ 东缝，W_ 西缝，X_ 跨间材，I_ 南补间，NI_ 北补间。后缀中的 N 表示北侧。北檐 NF03、NF06 的局部栱形及 NF08 枋底让口为试拟。NI_D4LW / LE 与 NI_D5W / E 为本次新增斗。视图层可选全架或北补间。默认视图层保留通长材全长。正面从北向南，左东右西。每朵里转三只顶斗的上承关系待核。06 号相机配合隐藏 15—18 组检查。\n\n'+ '\n'.join(f"{i+1:02d}  {k}  {data[k]['name']}   {data[k]['ref']}   {data[k]['note']}" for i,k in enumerate(order)))
bpy.ops.wm.save_as_mainfile(filepath=str(Path('../Wanfo_A04_R02.blend').resolve()),compress=True)
