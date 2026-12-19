from pathlib import Path
s=Path('dev/v0.py').read_text()
s=s.replace('4.25,(1.0,.815,.635),7.5','3.55,(1.0,.866,.705),10').replace('(-11,-9,9)','(-13,-12,9.0)').replace('=.68\n','=0.56\n').replace('(3,10,14),1450,(1,.88,.68),9','(-6,10,13),1900,(1,.91,.78),13').replace('(6,-17,5),730,(1,.87,.74),10','(4,-15,4),900,(1,.93,.81),12')
s=s.replace("def inp(n,k,v):", """area('East window', (10,5,9),700,(.75,.87,1),8)
def inp(n,k,v):""")
s=s.replace('.54,.36)','.66,.235)').replace('mul(crown,.85)','mul(crown,1.12)').replace('1/204.','1/230.').replace('seam,.13','seam,.21').replace('202833','202428').replace('606B6E','505D62').replace('mul(rnd,.38)','mul(rnd,.31)').replace('mul(n,1.08)','mul(n,1.18)').replace('843626','733026').replace('B96245','A64E39').replace('52261A','48271B').replace('995732','955B37').replace('8D5432','653821').replace('C18C5D','A67346').replace('AAA193','918675').replace('D0C9B8','B1A692')
s=s.replace('15880,15120,-338','15480,14720,-375').replace('15560,14800,-525,-338','15160,14400,-580,-375').replace('15852,15092,-364,-338','15452,14692,-406,-375').replace('-650,-525.01','-650,-580.01')
s=s.replace("floor=surface(\"Gallery\",'A19E98','B1ABA2',.00023,.9)", """start('Graphite cyclorama',.91,.08)
pt=sh('VectorMath',P,(11400.,-3700.,0.),operation='ADD')
r=sh("VectorMath",pt,idx=1,operation="LENGTH")
h=calc('EXPONENT',mul(-1.,calc("POWER",mul(r,.000054),2.1)))
f=noise(P,.0016,4,.55)
h=add(h,mul(f,.075))
floor=end(mix(h,rgb('212931'),rgb('5E6264')),f,.25,6)
""")
s=s.replace('def camera(az,dist,zc,aim,occ,dy):',"""def cycwall():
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
def camera(az,dist,zc,aim,occ,dy):""")
Path('dev/render.py').write_text(s)
