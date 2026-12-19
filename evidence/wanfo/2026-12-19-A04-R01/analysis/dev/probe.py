import bpy, collections,mathutils,os
from mathutils import Vector
D=bpy.data; S=bpy.context.scene
print(D.texts[0].as_string())
print('SCENE', list(S.items()))
print('Scene total',len(S.objects))
print('Visibility',[(l.name,l.exclude) for l in bpy.context.view_layer.layer_collection.children])
print('World',S.world, 'color',S.view_settings.view_transform)
print('render',[(o.name,o.hide_render,o.hide_viewport,o.hide_get()) for o in D.objects if o.type=="MESH"][:5])
def bbox(ol):
    b=[o.matrix_world@Vector(v) for o in ol for v in o.bound_box]
    return [(round(min(c),2),round(max(c),2)) for c in zip(*b)]
with open('dev/objs','w') as f:
    for c in D.collections:
        objs=[o for o in c.objects if o.type=='MESH']
        if not objs:continue
        print('>>>',c.name,len(objs),'hidden',sum(o.hide_render for o in objs),'hidden viewport',sum(o.hide_get() for o in objs),bbox(objs))
        print('>>>',c.name,file=f)
        for o in objs:
            print(o.name, ['V','X'][o.hide_render], [s.name for s in o.material_slots],len(o.data.vertices),bbox([o]),file=f)
print('mods',collections.Counter(m.type for o in D.objects for m in o.modifiers))
print('ROOF DETAILS')
for o in D.collections['TEMP_ROOF_SHELL_NOT_APPROVED'].objects:print(o.name,len(o.data.vertices),len(o.data.polygons),list(o.items()),o.matrix_world)
print('RENDERTEST')
S.render.engine='CYCLES'
S.cycles.samples=2
S.cycles.use_denoising=False
S.camera=D.objects['C02_EXTERIOR_CAM']; S.camera.data.ortho_scale=27200
for o in S.objects:
    if o.type=='MESH':o.hide_render=False
S.world=D.worlds.new("White");S.world.color=(0.82,0.82,0.82)
S.render.resolution_percentage=35
S.render.filepath=os.path.abspath('dev/check.png')
bpy.ops.render.render(write_still=True)
