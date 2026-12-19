from geom import *
from collections import Counter,defaultdict
from scipy.sparse.csgraph import connected_components
import re
from itertools import combinations
from pathlib import Path
names=list(M)
C02='TMP_XIESHAN_STITCHED_SURFACE_V002'
A=np.array([t.min((0,1)) for t in M.values()])
B=np.array([t.max((0,1)) for t in M.values()])
def kind(n):
  if n.startswith(('east:', 'west:')):return '局部组'+n.split(':')[-1].split('_FRONT')[0].split('_REAR')[0]
  if n.startswith('C02_CORNER_') and 'GUIDE' not in n:return 'CORNER'+n[-1]
  if n.startswith('V003_INFILL_'):return n[5:-4]
  if n.startswith('V003_RAFTER_'):return 'rafter'
  if n.startswith('V003_TIE_TO'):return '柱头上接'
  if n.startswith('V003_HIP'):return 'hip'
  if n.startswith('C02_HIP'):return 'hip decoration'
  if n.startswith('C02_EAVE'):return 'edge'
  if n.startswith('C02_CORNER_EAVE'):return 'angle'
  if n.startswith('TMP_'):return D[n].get('mvp_role')
  return re.sub('^-*V003_|[-_0-9]+$', '',n)
pairs=np.minimum(B[:,None,:],B[None,:,:])-np.maximum(A[:,None,:],A[None,:,:])
def comp(mat,disp=1):
    cnt,L=connected_components(mat,directed=False)
    print('components',cnt,Counter(Counter(L).values()))
    for k in sorted(range(cnt),key=lambda k:-sum(L==k))[:disp]:
        print(k,sum(L==k),Counter([kind(n) for i,n in enumerate(names) if L[i]==k]).most_common(14))
    return L
if __name__=="__main__":
    print('pairs',len(names),len(names)*(len(names)-1)//2)
    for e in [.0,.01,1.,20.,85.]:
        mat=np.min(pairs,axis=2)>=-e
        print(e,np.triu(mat,1).sum())
        L=comp(mat,3 if e==.01 else 0)
        if e==.01:
            print('singletons',[(k,v) for k,v in Counter(kind(names[i]) for i,x in enumerate(L) if sum(L==x)==1).items()])
            for n in ['C02_E_SHUZHU','V003_INFILL_BEAM_BASE_S_0','V003_INFILL_LING_E_0','V003_TIE_TO_EAVE_1_0_0_-1','V003_SIDE_RING_E','C02_CORNER_EAVE_GUIDE_WS','C02_W_PING_SUPPORT_1','V003_PURLIN_00','UPPER_PURLIN_FRONT','V003_OUTER_BENT_LOWER_E']:
                i=names.index(n); print(n,'group',L[i],Counter(kind(names[j])for j in np.where(mat[i])[0] if i!=j))
