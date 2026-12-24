from common import *
import sys
A=json.load(open('../A12/stock_reopen.json'))
assert len(A)==1593
assert checksum('../deliver/Wanfo_A12.blend')=='9411b28ff1398bbb3f78aba2a24fdb10b66999acb7a7e96e7900726c0c1ac0c7'
# NE template has native northern pitch and east gable slope (same interface as west).
# West corner base must sit on the independently constructed A09 western pillar and two ties.
def label(k):
 if k.startswith('Q_'):return 'NW_'+k[2:]
 return {'EN_COL':'L9_NC','EN_P02':'L9_NT','G_TIE':'L9_WT'}[k]
T={}
for k,a in A.items():
 if not k.startswith('Q_'):continue
 d=a.copy()
 v=np.array(a['v'],float);v[:,0]=-v[:,0]
 d['v']=v.tolist();d['f']=[f[::-1] for f in a['f']]
 d['parents']=[label(p) for p in a['parents']]
 d['name']=a['name'].replace('东北','西北').replace('东山','西山').replace('向东','向西')
 d.update(note='西北角试配：共用已视觉审核的转角工作形制；实测分段差、暗口、分材及内昂尾未确认。',ref='图纸03、05；附件1-3、1-4、1-8西北角；A11-R03 '+k,prototype=k,paint='corner')
 if k=='Q_D00':
  # Adopt the existing west-corner foot instead of the east-column seat.
  b=A['SW_D00'];v=np.array(b['v'],float);v[:,1]=700-v[:,1]
  d['v']=v.tolist();d['f']=[f[::-1] for f in b['f']]
  d['parents']=['L9_NC','L9_NT','L9_WT']
  d['note']='采用已审西角栌斗底部构造，沿西北角柱及两道阑额实接口试落，不改旧件。'
 T[label(k)]=d
assert len(T)==102
if sys.argv[1]=='pilot':
 # Lower tier through first hand of the cross-assembly. Dependency-closed subset.
 ids=['D00','X1','D1XP','D1XN','Y1','D1YP','D1YN','B1','D1BP','D1BN','C1','X2','D2XP','D2XN','Y2','D2YP','D2YN','B2','D2BP','D2BN','C2']
 T={k:v for k,v in T.items() if k[3:] in ids}
for k,d in T.items(): assert set(d['parents'])<=set(A)|set(T),(k,d['parents'])
output(sys.argv[1],{**A,**T},True)
