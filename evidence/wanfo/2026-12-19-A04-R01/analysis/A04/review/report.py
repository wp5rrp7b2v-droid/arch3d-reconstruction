from paper import *
import shapely as sh
d=json.load(open('review.json'));Z=d['profiles']
def pic(path,x,y,w,h,box=None):
 f=Image.open(path)
 if box:f=f.crop(box)
 a,b=f.size;s=min(w/a,h/b);x+=(w-a*s)/2;y+=(h-b*s)/2
 c.drawImage(ImageReader(f),x,H-y-b*s,a*s,b*s)
 return x,y,s
def outline(x,y,w,h,fc=R):
 c.saveState();c.setStrokeColor(col(fc));c.setLineWidth(2.3);c.roundRect(x,H-y-h,w,h,6,fill=0,stroke=1);c.restoreState()
def lab(x,y,t,clr=T):text(x,y,t,18,clr,1,'mid')
def projected(k):
 r=S[k];v=np.array(r['v']);t=v[np.array(r['f'])][:,:,[0,2]]
 g=sh.polygons(t);return sh.union_all(g[sh.area(g)>1e-7],grid_size=.00001)
header(1,'补间正立面    /    待修正','补间上两排斗位与图纸不符','只看侧面会把左右并排的斗叠在一起。改从正面逐排核对，下四排斗位相符，上两排各少两个可见位置。')
lab(245,255,'图纸 19   ·   补间正立面',I);lab(749,255,'A04   ·   仅显示斗的正投影',I)
# Clip original scan symmetrically around x=312. One fen = 4.094 original pixels.
x0,y0,sc=pic('front.png',54,288,382,437,(67,85,557,615))
def loc(x,z):return 749+x*4.09375*sc,y0+(580-85-(z-26)*4.09375)*sc
ox=x0+245*sc
for j,(h,t) in enumerate(zip([131,110,89,68,47,26],[120,220,302,390,471,554])):
 y=loc(0,h+5.5)[1];row=d['model_rows']['I'][str(h)];count=len(d['front19'][str(t)])
 clr=R if j<2 else T
 text(497,y+6,f'{count} 对 {len(row)}',19,clr,1,'mid')
 for xp in row:
  k=next(k for k in S if k.startswith('I_D') and min(a[2]for a in S[k]['v'])==h and np.mean([min(a[0] for a in S[k]['v']),max(a[0] for a in S[k]['v'])])==xp)
  p=c.beginPath()
  for ring in sh.get_parts(sh.boundary(projected(k))):
   for i,(x,z) in enumerate(ring.coords):
    u,v=loc(x,z);(p.moveTo if not i else p.lineTo)(u,H-v)
   p.close()
  c.setFillColor(col(T));c.drawPath(p,fill=1,stroke=0,fillMode=0)
 if j<2:
  for sign in [-1,1]:
   dx=sign*(23 if j==0 else 46)*4.09375*sc
   for xx in (ox+dx,749+dx):outline(xx-31,y-22,62,44)
text(54,766,'红框标出原图可见、模型同层未见的斗位。青色轮廓取自重开后的南檐网格，北檐结果相同。',18,K,limit=890)
line(54,798,946,798)
badge(54,846,'另看图纸 13 的明间中轴')
a,b,q=pic('294.png',54,879,379,223,(1542,819,1922,1043))
outline(a+119*q,b+20*q,141*q,39*q)
lines(470,913,['剖面最上排可见三处斗形，与图纸 19 相互印证。','A04 最高一层仅有中轴一只斗。次高层已有五只斗，','其中三只在正面投影重叠，正面只能看到三个横向位置。','因此不能直接按四个空位新增四件。'],19,I,36,470)
rect(54,1130,892,100,D)
text(73,1168,'审核判断    补间正面暂不通过',22,R,1)
text(73,1206,'需查明上两层栱、枋、斗的进深位置及承接方式。下四排相符仅指投影位置，未验证暗榫。',18,I,limit=847)
page()
header(2,'柱头逐层核对','到下六椽栿底这一层，偏差已经出现','三幅图都用前后檐柱顶定位。下图选南端柱头，按同一比例并排，未移动上部图线去贴合模型。')
for j,fi in enumerate([10,11,12]):
 r=Z[str(fi)];xx=264+273*j;s=r['scale'];x,y=r['pillar_pixels'][0]
 lab(xx,256,['图纸 10   横剖面','图纸 11   东缝','图纸 12   西缝'][j],I)
 scale=3.48;w=225
 lo,hi=round(x-32*s),round(x+32*s);top,bot=round(y-128*s),round(y+8*s)
 left=xx-(x-lo)*scale/s;up=745-(y-top)*scale/s
 c.drawImage(ImageReader(Image.open(str(fi+281)+'.png').crop((lo,top,hi,bot))),left,H-up-(bot-top)*scale/s,(hi-lo)*scale/s,(bot-top)*scale/s)
 for ii,z in enumerate([12,54,75,96,117]):
  yy=745-z*scale;dy=745-r['fen'][0][ii]*scale
  line(xx-109,yy,xx+105,yy,T,1.75,5)
  line(xx-32,dy,xx+32,dy,R,2.7)
  if not j:text(125,yy+6,['斗口底','下栿底','中枋底','上枋底','承梁枋底'][ii],17,I,1,'right')
 line(xx-109,745,xx+109,745,I,1.25)
text(125,751,'柱顶',17,I,1,'right')
line(123,816,180,816,T,2,5);text(189,821,'模型归整线',18,T,1)
line(374,816,431,816,R,3);text(440,821,'图上读数',18,R,1)
text(944,821,'以下为模型高出图线的毫米数',17,K,0,'right')
for j,(label,vals) in enumerate([('南端栌斗口底',[Z[k]['diff_mm'][0][0]for k in Z]),('南端下栿底',[Z[k]['diff_mm'][0][1]for k in Z]),('北端下栿底',[Z[k]['diff_mm'][1][1]for k in Z]),('七槫平均',[np.mean(Z[k]['roof_mm']) for k in Z])]):
 yy=878+j*51
 if j%2==1:rect(54,yy-30,892,48,'#eeece5')
 text(63,yy,label,18,I,1)
 for i,k in enumerate(('10','11','12')):
  val=np.mean(Z[k]['roof_mm']) if j==3 else Z[k]['diff_mm'][int(j==2)][int(j!=0)]
  lab(264+273*i,yy,f'{val:+.1f}',R if val>30 else I)
line(54,1073,946,1073)
lines(54,1115,['斗口底与模型很接近。到下六椽栿底，东、西缝已分别相差约 46、60 毫米，南北两端读数相近。','两条线之间的构件受点云遮挡，暂时只能定位到这一段，不能归因于某一只斗或某一道栱。','图线来自同一报告。读数保留一位小数供复算，每像素约 5.4 至 6.8 毫米，细小差值不宜作实物判断。'],19,K,41)
page()
header(3,'七槫与验收范围','暂时保留原屋面坡度','用南端下六椽栿底所在横枋层的差值预测上方七道槫的偏差。计算只改变比较基准，未修改任何构件。')
badge(54,261,'七道槫的相对高度是否逐段偏离')
text(54,304,'每格单位为毫米，正值表示模型偏高。第二行扣除同缝南端下栿底的差值，全程没有用槫心反调基准。',18,K,limit=886)
for i,h0 in enumerate(['南檐','下平','上平','脊槫','上平','下平','北檐']):lab(264+105*i,362,h0,I)
for j,k in enumerate(['11','12']):
 r=Z[k]
 for t,field in enumerate(['roof_mm','offset_test_mm']):
  y=419+141*j+54*t
  if t:rect(54,y-34,892,50,P)
  text(68,y,('东缝' if j==0 else '西缝')+('  扣除后' if t else '  原差值'),18,T if t else I,1)
  for i,v in enumerate(r[field]):lab(264+i*105,y,f'{v:+.1f}',T if t else I)
lines(54,686,['扣除后，东缝最大绝对残差约 7.0 毫米，西缝约 5.7 毫米，均约一个原图像素。图纸 10 的七槫平均','只高约 8 毫米。报告第 92 页给出的三级归整高差为 88、61、82 分，模型南北两坡逐段吻合。'],19,I,33)
line(54,755,946,755)
badge(54,805,'通过的范围与仍待确认的问题')
lines(54,850,['•  重开交付包中的 Blender 文件，719 件均可回到柱脚，1,334 处指定接触全部重现。','•  柱距按图纸 13 取 4,437 毫米，较表 2-4 均值小 44.3 毫米。两榀进深取 10,710 毫米。','•  补间头跳收短、二跳伸向殿内的方向可保留。上两层横向斗位与图纸不符，里转顶斗上承仍缺证。'],19,I,37)
rect(54,962,892,113,D);text(74,1003,'下一项仅建议复原一朵南檐补间的上两层',22,R,1)
lines(74,1042,['先让正面、侧面、俯视三向能互相解释，并逐件查清上承与下承。通过后再考虑北檐复用。'],18,I,28,851)
lines(54,1123,['复核对象    Wanfo_A04_Kit.zip 内模型。74 份文件的 SHA-256 与清单一致。未改动模型或正式基线。','图版依据    刘畅、廖慧农、李树盛《山西平遥镇国寺万佛殿与天王殿精细测绘报告》图纸 10 至 13、19。','复算方法    每图以两柱顶间距对应 700 分，1 分取 15.3 毫米。用图线圆环拟合槫心，灰色点云不作读数。','读线位置    图纸 10、11、12 南柱顶及下栿底的原图行号依次为 1284 / 1163、1313 / 1179、1429 / 1286。'],16,K,31,886)
page();c.save()
