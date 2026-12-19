"""Single southern infill. Keep every member of A04. Integration of carved fields is a working hypothesis."""
from common import *
from form import bracket,box,F
from shape19 import upper
import copy,sys
D=read('A04');pilot=sys.argv[1]=='pilot'
if not pilot:
 assert read('pilot_verified')['pass'] and read('pilot_verified')['source']==checksum('pilot.json')
dim=read('measurements')['inference']['needed_if_preserving_A04']
evidence='《精细测绘报告》图纸19正、侧、俯、仰，图纸13作正面旁证。'
trial={};changes={}
for j,h in enumerate(['110','131']):
 for i,(x,y) in enumerate(dim[h]):
  src='I_D4C' if j==0 else 'I_D5C';k=add[j*2+i]
  low,high=edits[j:j+2]
  assert src in D[high]['parents'] and D[src]['parents']==[low]
  d=copy.deepcopy(D[src]);D[k]=d
  d.update(name='南补 · '+('次顶层远端' if j==0 else '顶层')+('西' if i==0 else '东')+'散斗',
   note='斗位取图示投影交集，沿用同排中斗的尺寸和开口。实物分件、暗槽和下料方式未证。',ref=evidence)
  d['v']=(np.array(d['v'])+[x,y,0]).tolist()
  D[high]['parents'].append(k)
  trial[k]=round((solid(d)^solid(D[high])).volume()*F**3,4)
assert all(trial[k]>1e5 for k in add[2:]) and all(abs(trial[k])<.01 for k in add[:2])
for k,l,kind,z in [('X_F03',105,'M',96),('X_F06',58,'G',117)]:
 d=D[k];a=solid(d)
 # Match the established F01,F05 integral-field trial. Do not put a second stock in the same volume.
 t=upper(l,z)
 cut=box(-l/2,l/2,-6,6,z-1,z+14.5)-t
 b=a-cut;save(d,b)
 d['note']+=' R01 仅南檐中段按'+str(l)+'分取栱形，上缘平直，卷杀参照图纸19。沿用 A04 的枋栱同材假设。图示未能判定实物是否一材。'
 d['ref']+='。'+evidence
 changes[k]=dict(profile=l,removed_fen3=a.volume()-b.volume())
d=D['X_F08'];a=solid(d);b=a-box(-31.5,31.5,-6,6,130,138);save(d,b)
changes['X_F08']=dict(previous_rebate_halfspan=8.5,trial_halfspan=31.5,seat=138,removed_fen3=a.volume()-b.volume())
d['ref']+='。'+evidence
d['note']+=' R01 仅将南檐补间枋底原中斗处让位横向扩至三斗，顶面和两端不动。连续让口为候选。'
output('delta',dict(insertion_only_clash_mm3=trial,fields=changes))
if pilot:
 D={k:d for k,d in D.items() if local(k)}
 prior={k:[p for p in d['parents'] if p not in D]for k,d in D.items()}
 for k,d in D.items():d['parents']=[p for p in d['parents'] if p in D]
 output('pilot_excluded',{k:v for k,v in prior.items() if v})
else:
 p=read('pilot')
 for k,d in p.items():assert all(d[t]==D[k][t] for t in ['v','f'])
print('Insertion only (mm3)',trial,'  Proposed members',len(D))
output('pilot' if pilot else 'stock',D,True)
