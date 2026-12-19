import bpy, sys, os, math
from mathutils import Vector
from math import pi, radians, sin, cos
from bpy_extras.object_utils import world_to_camera_view
a=sys.argv[sys.argv.index('--')+1:]
mode,out,w,ns=a[:4]
w,ns=int(w),int(ns)
st=mode=='frame'
raw=mode=='base'
D=bpy.data
S=bpy.context.scene
hall=[o for o in S.objects if o.type=='MESH']
assert len(hall)==595
for o in hall:
    o.hide_render=bool(st and any(c.name.startswith(('TEMP_WALL','TEMP_ROOF_SHELL','C02_HIP_RIDGE')) for c in o.users_collection))
S.render.engine="CYCLES"
S.cycles.device='CPU'
S.cycles.samples=ns
S.cycles.use_denoising=False
S.cycles.max_bounces=3
S.cycles.use_light_tree=True
S.cycles.use_guiding=False
S.cycles.sample_clamp_direct=6.0
S.cycles.diffuse_bounces=2
S.cycles.glossy_bounces=1
S.cycles.sample_clamp_indirect=3.0
S.cycles.use_adaptive_sampling=True
S.cycles.adaptive_threshold=.020 if ns>=32 else .055
S.cycles.adaptive_min_samples=min(ns,8 if ns<32 else 16)
S.render.resolution_percentage=100
S.render.resolution_x=w
S.render.resolution_y=int(w*(.6666666667 if st else .625))
S.render.image_settings.file_format='PNG'
S.render.image_settings.color_mode='RGB'
S.render.image_settings.color_depth='8'
S.render.image_settings.compression=36
S.render.film_transparent=False
S.render.use_stamp=False
S.render.use_compositing=False
S.render.use_sequencer=False
S.view_settings.view_transform='AgX'
S.view_settings.look='AgX - Medium High Contrast'
S.view_settings.exposure=0.10
S.world=D.worlds.new("North light")
S.world.use_nodes=True
bg=S.world.node_tree.nodes['Background']
bg.inputs[0].default_value=(.73,.84,1,1)
bg.inputs[1].default_value=0.53
def sun(title,xyz,power,color,angle):
    data=D.lights.new(title,type='SUN')
    data.color=color; data.energy=power; data.angle=radians(angle)
    ob=D.objects.new(title,data)
    S.collection.objects.link(ob)
    ob.rotation_euler=(-Vector(xyz)).to_track_quat('-Z','Y').to_euler()
    ob.location=Vector(xyz)*1000
def area(title,xyz,power,color,width,aim=(0,0,3)):
    data=D.lights.new(title,type='AREA')
    data.color=color; data.energy=power*1e6; data.shape='DISK';data.size=width*1000
    ob=D.objects.new(title,data); S.collection.objects.link(ob);ob.location=Vector(xyz)*1000
    ob.rotation_euler=(Vector(aim)-Vector(xyz)).to_track_quat('-Z','Y').to_euler()
sun('Afternoon',(-11,-11,8.0),3.15,(1.0,.866,.705),10)
area('Warm return', (-10,7,12),1780,(1,.89,.69),10)
area('Front bounce', (3,-16,3.4),1420,(1,.93,.86),10)
area('East window', (10,7,8),980,(.80,.91,1),10)
def inp(n,k,v):
    if isinstance(v,bpy.types.NodeSocket): L.new(v,n.inputs[k])
    elif v is not None:n.inputs[k].default_value=v
def node(t, **kw):
    n=N.new('ShaderNode'+t)
    for k,v in kw.items():setattr(n,k,v)
    return n
def sh(t,*args,idx=0,**kw):
    n=node(t,**kw)
    for i,x in enumerate(args): inp(n,i,x)
    return n.outputs[idx]
def calc(op,*args):return sh('Math',*args,operation=op)
def mul(u,v):return calc('MULTIPLY',u,v)
def add(u,v):return calc('ADD',u,v)
def mix(t,a,b):return sh('MixRGB',t,a,b)
def rgb(h):
    h=h.strip('#')
    return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4))+(1,)
def multcolor(c,v):
    return sh("VectorMath",c,None,None,v,operation="SCALE")
def start(n,rough=.62,spec=.29):
    global N,L,B,M,P,T,G
    M=D.materials.new(n)
    M.use_nodes=True
    N=M.node_tree.nodes; L=M.node_tree.links
    B=N.get('Principled BSDF')
    inp(B,"Roughness",rough);inp(B,'Specular IOR Level',spec)
    G=node("NewGeometry")
    P=G.outputs['Position']
    T=node("TexCoord").outputs['Object']
def end(c,height=None,strength=.25,distance=6,bevel=0,metal=0):
    inp(B,"Base Color",c)
    if metal: inp(B,'Metallic',metal)
    norm=None
    if bevel:
        # Edge highlights are optical. No modifier or change to any vertex.
        norm=sh('Bevel',bevel,samples=3)
    if height is not None:
        bb=node("Bump")
        for k,v in (('Normal',norm),('Height',height),('Strength',strength),('Distance',distance)):inp(bb,k,v)
        norm=bb.outputs[0]
    if norm is not None: inp(B,"Normal",norm)
    return M
def noise(v,scale,detail=3,rough=.62,distort=0):
    n=node('TexNoise')
    for k,x in [('Vector',v),('Scale',scale),('Detail',detail),('Roughness',rough),('Distortion',distort)]:inp(n,k,x)
    return n.outputs['Fac']
def grain(u,v):return sh('VectorMath',u,v,operation='MULTIPLY')
def wood(palette,axis):
    lo,hi=palette
    start('Wood '+hi+str(axis),.53,.31)
    factors=[1.,1.,1.];factors[axis]=.071
    v=grain(T,factors)
    r=node('ObjectInfo').outputs['Random']
    fine=noise(v,.051,2,.55,.14)
    wide=noise(v,.011,3,.57,.21)
    t=add(add(mul(wide,.95),mul(fine,.48)),add(mul(r,.31),-.367))
    c=mix(t,rgb(lo),rgb(hi))
    return end(c,fine,.3,4,bevel=7)
def surface(tag,lo,hi,scale,r=.8,edge=0):
    start(tag,r,.25)
    n=noise(P,scale,5,.64)
    f=noise(P,.048,2)
    v=add(mul(n,1.12),add(mul(f,.39),-.25))
    return end(mix(v,rgb(lo),rgb(hi)),f,.32,5,bevel=edge)
def roofmat():
    start('Graphite tile | tonal study',.64,.205)
    p=node('SeparateXYZ');inp(p,0,P)
    x,y,z=p.outputs[:]
    gn=node('SeparateXYZ');inp(gn,0,G.outputs["True Normal"])
    # Slope direction by face, independent of the source normal winding
    side=calc('GREATER_THAN',calc('ABSOLUTE',gn.outputs[0]),.21)
    front=add(1,mul(-1,side))
    u=add(mul(front,x),mul(side,y))
    v=calc("ABSOLUTE",add(mul(front,y),mul(side,x)))
    # Graded channel, roll and lap. Colour and surface normal only.
    pitch=228.4
    t=add(.5,mul(u,1/pitch))
    s=mul(v,1/230.)
    d=mul(2,calc("ABSOLUTE",add(calc("FRACT",t),-.5)))
    crown=calc('POWER',calc('MAXIMUM',0,add(1,mul(mul(d,d),-6.45))),1.15)
    channel=mul(.23,calc('COSINE',mul(d,pi)))
    seam=calc('FRACT',s)
    joint=calc('POWER',seam,12.)
    per=sh('CombineXYZ',calc('FLOOR',t),calc('FLOOR',s),0.)
    rnd=sh("TexWhiteNoise",per)
    n=noise(P,.0024,4,.63);f=noise(P,.033,2,.58)
    tcol=add(add(mul(rnd,.31),mul(n,1.18)),add(mul(f,.45),-.5))
    c=mix(tcol,rgb("202327"),rgb("546063"))
    c=multcolor(c,add(add(1,mul(crown,.37)),mul(joint,-.46)))
    h=add(add(mul(crown,1.08),channel),add(mul(seam,.21),mul(f,.045)))
    return end(c,h,.83,36)
roof=roofmat()
fascia=surface("Edge",'232A30','455259',.004,.58,6)
plaster=surface("Ochre plaster",'642C22','924434',.0018,.87,8)
window=surface("Window dark",'191512','322B24',.009,.72,4)
woodcache={}
def getwood(o,pa):
    ax=max(range(3),key=lambda i:o.dimensions[i])
    k=pa,ax
    if k not in woodcache: woodcache[k]=wood(pa,ax)
    return woodcache[k]
if not raw:
    for o in hall:
        n=o.name
        for sl in o.material_slots:
            name=sl.name
            if name.startswith('Roof dark'): mat=roof
            elif name.startswith('Masonry'): mat=plaster
            elif name.startswith('Window opening'): mat=window
            elif name.startswith('C02 roof'): mat=fascia
            else:
                pa=('65391F','B17A4B')
                if name.startswith('Column'): pa=('48271B','955B37')
                elif name.startswith('Window frame'):pa=('653821','A67346')
                elif name.startswith('Gable'):pa=('43261B','865133')
                elif name.startswith('V003 / Rafter'):pa=('472B1E','8F6447')
                elif name.startswith('V003 / Dou'):pa=('814A2B','CD905C')
                elif name.startswith('C02 whole'):pa=('76462B','C78955')
                elif name in ('RECONSTRUCTED_SEATS_6','RETAINED_50','PURLINS_3','PROFILE_CORRECTED_4'):pa=('8F5430','C88E54')
                mat=getwood(o,pa)
            sl.link='OBJECT';sl.material=mat
base=surface("Travertine",'ACA08E','C4B7A4',.003,.7)
shadow=surface("Ink",'171819','413C36',.009,.62)
start("Edge of bronze",.32); bronze=end(rgb("BD965A"),metal=.77)
start('Graphite cyclorama',.91,.08)
pt=sh('VectorMath',P,(19000.,-9100.,0.),operation='ADD')
r=sh("VectorMath",pt,idx=1,operation="LENGTH")
h=calc('EXPONENT',mul(-1.,calc("POWER",mul(r,.000039),2.1)))
f=noise(P,.0016,4,.55)
h=add(h,mul(f,.075))
floor=end(mix(h,rgb('2C343B'),rgb('54565B')),f,.25,6)

def slab(name,w,d,z1,z2,m,edge=0):
    bpy.ops.mesh.primitive_cube_add(size=2,location=(0,0,(z1+z2)*.5))
    o=bpy.context.object; o.name=name; o.scale=(w*.5,d*.5,(z2-z1)*.5)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(m)
    if edge:
        b=o.modifiers.new('Mockup chamfer','BEVEL');b.width=edge;b.segments=4;b.harden_normals=True
        o.modifiers.new('Studio normals','WEIGHTED_NORMAL')
    return o
# Display furniture only
deck=slab('Exhibit | stone',15480,14720,-375,0,base,27)
foot=slab('Exhibit | recess',15160,14400,-580,-375,shadow,8)
line=slab('Exhibit | fillet',15452,14692,-406,-375,bronze,3)
slab('Studio floor',1000000,1000000,-650,-580.01,floor)
def cycwall():
    n=64
    cross=[(25000,-580)]
    for i in range(1,n+1):
        t=i/n*pi*.5
        cross.append((25000+12000*sin(t),-580+12000*(1-cos(t))))
    cross+=[(37000,100000)]
    verts=[(x,y,z) for y,z in cross for x in [-120000,120000]]
    faces=[(i,i+1,i+3,i+2) for i in range(0,len(verts)-2,2)]
    m=D.meshes.new('Sweep'); m.from_pydata(verts,[],faces);m.update()
    for p in m.polygons:p.use_smooth=True
    o=D.objects.new('Sweep',m);S.collection.objects.link(o);o.data.materials.append(floor)
    o.rotation_euler[2]=radians(24)
cycwall()
def camera(az,dist,zc,aim,occ,dy):
    loc=Vector((sin(radians(az))*dist,-cos(radians(az))*dist,zc))*1000
    data=D.cameras.new('Exhibition')
    data.type='PERSP';data.lens=62
    data.clip_end=2000000;data.clip_start=100
    cam=D.objects.new(data.name,data);S.collection.objects.link(cam);cam.location=loc
    cam.rotation_euler=(Vector((0,0,aim*1000))-loc).to_track_quat('-Z','Y').to_euler()
    S.camera=cam;bpy.context.view_layer.update()
    mtx=cam.matrix_world.inverted()
    proj=[]
    for o in [*hall,deck,foot]:
        if o.hide_render:continue
        tr=mtx@o.matrix_world
        for v in o.data.vertices:
            x,y,z=tr@v.co
            proj.append((x/-z,y/-z))
    u,v=zip(*proj)
    wd=(max(u)-min(u));ht=(max(v)-min(v))
    asp=S.render.resolution_y/S.render.resolution_x
    width=max(wd/occ,ht/(.833*asp))
    data.lens=data.sensor_width/width
    data.shift_x=(max(u)+min(u))*.5/width
    data.shift_y=(max(v)+min(v))*.5/width+dy*asp
    print('FRAME',wd/width,ht/width/asp,data.lens, len([o for o in hall if not o.hide_render]))
if len(a)>4: camera(*[float(t) for t in a[4:]])
elif st: camera(37,42,21,4,.82,.006)
else:camera(25,41,10,6,.86,.007)
S.render.filepath=os.path.abspath(out)
bpy.ops.render.render(write_still=True)
