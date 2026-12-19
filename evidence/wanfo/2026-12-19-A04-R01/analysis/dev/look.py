import bpy,collections
D=bpy.data
o=D.objects['TMP_XIESHAN_STITCHED_SURFACE_V002'];m=o.data
print('roof',collections.Counter(f.material_index for f in m.polygons))
for f in m.polygons:
    if f.index%39==0 or f.index in [0,1,24,50,199,399,599,799,943]:
        print(f.index,f.material_index,list(round(k,1) for k in f.center),list(round(k,3) for k in f.normal))
print('roof vertices', [list(round(k,1) for k in v.co) for v in m.vertices if (abs(v.co.x)<.1 or abs(v.co.y)<.1 or abs(v.co.x-v.co.y-382.5)<80) and v.co.y>=-.1 and v.co.x>=-.1][:85])
for o in (D.objects.get(k) for k in ['TMP_COLUMN_0_0','TMP_SIDE_WALL_1_1','V003_RAFTER_N_16_6808','C02_BENT_W_FOUR_CHUANFU','V003_FRONT_BACK_RING_S','east:LINGGONG_FRONT']):
    print(o.name, o.dimensions[:],o.scale[:],o.rotation_euler[:],o.location[:])
print('mats',[(m.name,list(round(x,3) for x in m.diffuse_color)) for m in D.materials])
