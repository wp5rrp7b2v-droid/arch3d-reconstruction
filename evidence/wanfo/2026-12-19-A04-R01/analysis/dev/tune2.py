from pathlib import Path
s=Path("dev/v1.py").read_text()
s=s.replace('(.67,.80,1,1)','(.73,.84,1,1)').replace('=0.56','=0.53')
s=s.replace('(-13,-12,9.0),3.55','(-11,-11,8.0),3.15').replace('(-6,10,13),1900,(1,.91,.78),13','(-10,7,12),1780,(1,.89,.69),10').replace('(4,-15,4),900,(1,.93,.81),12','(3,-16,3.4),1420,(1,.93,.86),10').replace('(10,5,9),700,(.75,.87,1),8','(10,7,8),980,(.80,.91,1),10')
s=s.replace('.66,.235)', '.64,.205)').replace('mul(crown,1.12)','mul(crown,1.08)').replace('mul(.35,calc','mul(.23,calc').replace('mul(crown,.14)','mul(crown,.37)').replace('202428','202327').replace('505D62','546063').replace('add(1,mul(mul(d,d),-6.45))),.66)','add(1,mul(mul(d,d),-6.45))),1.15)').replace('mul(joint,-.44)','mul(joint,-.46)').replace('h,.85,40','h,.83,36')
s=s.replace('(.75 if st else .625)','(.70 if st else .625)').replace('733026','642C22').replace('A64E39','924434').replace('1.43)','1.12)').replace('mul(f,.47),-.45','mul(f,.39),-.25').replace('212931','2C343B').replace('5E6264','54565B').replace('11400.,-3700.','19000.,-9100.').replace('mul(r,.000054)','mul(r,.000039)').replace("S.cycles.glossy_bounces=2","S.cycles.glossy_bounces=1")
s=s.replace('S.cycles.max_bounces=4','S.cycles.max_bounces=3\nS.cycles.use_light_tree=True\nS.cycles.use_guiding=False\nS.cycles.sample_clamp_direct=6.0')
s=s.replace('S.cycles.diffuse_bounces=3','S.cycles.diffuse_bounces=2')
Path('dev/render.py').write_text(s)
