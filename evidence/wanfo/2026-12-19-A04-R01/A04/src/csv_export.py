"""Human-readable BOM, direct contacts and verification of the shared span."""
import csv,json,numpy as np
from pathlib import Path
T=json.load(open('reopen.json'))
C=json.load(open('reopen_check.json'))
V=json.load(open('reopen_verified.json'))
r={k:i for i,k in enumerate(C['order'],1)}
def zone(k):
 if k[:2]=='X_':return '明间横向'
 if k[:2]=='E_':return '东缝'
 if k[:2]=='W_':return '西缝'
 if k.startswith('NI_'):return '北补间'
 if k.startswith('I_'):return '南补间'
 return '北坡' if k.startswith('N') else '南坡'
def save(name,header,rows):
 with open('../'+name+'.csv','w',encoding='utf-8-sig',newline='') as stream:
  w=csv.writer(stream);w.writerow(header);w.writerows(rows)
parts=[]
for k in C['order']:
 d=T[k];a=np.array(d['v'])*15.3
 parts.append([r[k],k,zone(k),d['name'],*np.round(np.r_[np.ptp(a,axis=0),a.min(0),a.max(0)],3),' / '.join(d['parents']),d['ref'],d['note']])
save('parts',['装配序','ID','位置','构件','X尺寸 mm','Y尺寸 mm','Z尺寸 mm','X最小 mm','Y最小 mm','Z最小 mm','X最大 mm','Y最大 mm','Z最大 mm','指定下承','依据','限定'],parts)
ct=[(a,b,ar,g,c)for a,b,ar,g,c in C['contacts'] if ar>=100]
rows=[[a,T[a]['name'],b,T[b]['name'],ar,g,'指定' if c=='design' else '附带']for a,b,ar,g,c in sorted(ct,key=lambda x:(r[x[0]],r[x[1]]))]
save('contacts',['下面 ID','下面构件','上面 ID','上面构件','水平投影面积 mm²','最小竖向间隔 mm','类别'],rows)
assert len(parts)==V['objects'] and len(rows)==V['found']
