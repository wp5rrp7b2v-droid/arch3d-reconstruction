"""Human-readable positions and contacts for the complete reopened assembly and a short delta."""
from common import *
import csv
D=read('reopen');J=read('reopen_check');A=read('R01_back');C=read('R01_back_check')
def table(f,head,rows):
 with open('../'+f+'.csv','w',encoding='utf-8-sig',newline='') as out:
  w=csv.writer(out);w.writerow(head);w.writerows(rows)
def label(k):return '新增' if k in add else '北檐中段修形' if k in edits else '沿用'
pos=[]
for i,k in enumerate(J['order'],1):
 t=D[k];lo,hi=dims(t)
 pos.append([i,k,t['name'],label(k),*np.round(lo,6),*np.round(hi,6),' / '.join(t['parents']),t['ref'],t['note']])
table('parts',['几何装配序号','构件ID','名称','R02变化','西界_分','南界_分','下界_分','东界_分','北界_分','上界_分','指定下承件','出处','限定'],pos)
G=edges(C)
ct=[]
for a,b,area,g,kind in J['contacts']:
 if area<100:continue
 val=G.get((a,b),[None])[0]
 t='新增' if val is None else '局部减小' if abs(area-val)>1 else '保留'
 ct.append([a,b,area,g,'指定'if kind=='design'else'附加',val,t])
head=['下件','上件','R02接触投影_mm2','最小竖向间距_mm','关系','R01接触投影_mm2','变化']
table('contacts',head,ct)
table('delta_contacts',head,[r for r in ct if r[-1]!='保留'])
assert len(pos)==727 and len(ct)==1470 and sum(t[-1]=='新增' for t in ct)==8
l=[]
for z,j in locs(D).items():
 for x,y in j:
  k,=[k for k,v in D.items() if k.startswith('NI_D') and proj(v,[0,1])==[x,700-y] and round(dims(v)[0,2])==z]
  l.append([k,label(k),x,700-y,z,' / '.join(i for i,q in edges(J) if q==k),' / '.join(q for i,q in edges(J) if i==k)or '待核'])
table('north_dou',['斗ID','R02变化','斗心X_分','斗心Y_分','斗底Z_分','实接下件','实接上件'],l)
