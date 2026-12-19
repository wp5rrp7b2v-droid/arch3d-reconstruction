from first import *
from contacts import near
from scipy.spatial import cKDTree
mm=np.load('audit/near_0.01.npy')
U=connected_components(mm,directed=False)[1]
rr=json.loads(Path('audit/proven.json').read_text())
def members(prefix):return [n for n in names if n.startswith(prefix)]
def box(n):return M[n].reshape(-1,3)
def dims(n):return np.ptp(box(n),axis=0)
def center(n):return (M[n].min((0,1))+M[n].max((0,1)))/2
def test():
 assert len(rr)==len(set(tuple(sorted(x[:2]))for x in rr))==713
 assert list(np.bincount(U))==[291,276]+[4]*6+[1]*4
 L=connected_components(np.load('audit/near_1.0.npy'),directed=False)[1]
 assert (U==L).all()
 for n in members('TMP_COLUMN_'):assert U[names.index(n)]==0 and abs(M[n][:,:,2].max()-3534.3)<.01
 assert len(members('TMP_COLUMN_'))==12
 assert all(U[names.index(n)]==1 for n in members('V003_RAFTER_')+members('V003_PURLIN_')+[C02])
 assert all(U[i]==0 and D[n]['registry_physical_instance_binding'].startswith('UNRESOLVED')for i,n in enumerate(names)if D[n].get('approval')=='D-285')
 for n in members('V003_TIE_TO_EAVE_'):
    assert [names[j].startswith('V003_ER_ANG_')for j in np.where(mm[names.index(n)]>0)[0]]==[True]
 print('16 links only touch an ER ANG',len(members('V003_TIE_TO_EAVE_')))
 y=[x for x in rr if D[x[0]].get('approval') or D[x[1]].get('approval')]
 assert len(y)==58 and len(set(n for r in y for n in r[:2] if n.startswith('C02_BENT_')))==6
 print('local hit',len(set(n for r in y for n in r[:2] if D[n].get('approval')=='D-285')))
 for e in [1.0,81.38]:
    assert not any(near(names[i],names[j],e) for i,j in zip(*np.where((pairs.min(axis=2)>=-e)&(U[:,None]==0)&(U[None,:]==1))))
 for s in 'SNWE':
    for j in range(3):
        suf=f'_{s}_{j}'
        b,d,h,l,up=['V003_INFILL_'+q+suf for q in ['BEAM_BASE','DOU','HUA','LING','UPPER_TIE']]
        assert len([n for n in members('V003_INFILL_') if n.endswith(suf)])==5
        assert D[h]['v003_master_signature']==D['V003_HUA1_2_0_0_-1']['v003_master_signature']
        x,y=center(l)[:2]
        assert abs(zcuts(up,x,y)[0]-zcuts(l,x,y)[1]-81.4)<.002
        assert np.argmax(dims(l))==0 and np.argmax(dims(h))==(1 if s in 'NS' else 0)
        if s in 'NS':
            assert U[names.index(b)] in range(2,8)
            assert set([b,d,h,l])=={n for i,n in enumerate(names) if U[i]==U[names.index(b)]}
        else:
            assert abs(zcuts('V003_OUTER_BENT_LOWER_'+s,x,y)[1]-zcuts(l,x,y)[0]-27)<.001
            assert zcuts('V003_OUTER_BENT_LOWER_'+s,x,y)[0]<zcuts(h,x,y)[0]
 for i in 'EW':
    x=2218.5 if i=='E' else -2218.5
    for s in [-1,1]:
        q=f'C02_{i}_PING_SUPPORT_{s}'
        assert not any(mm[names.index(q)])
        y=1320*s
        a0=zcuts('C02_BENT_'+i+'_FOUR_CHUANFU',x,y);b0=zcuts(q,x,y);c0=zcuts('C02_BENT_'+i+'_PINGLIANG',x,y)
        assert np.allclose([b0[0]-a0[1],c0[0]-b0[1]],[25,20],atol=.001)
    d,e=zcuts('C02_'+i+'_SHUZHU',x,0)
    assert np.allclose([d-zcuts('C02_BENT_'+i+'_PINGLIANG',x,0)[1],zcuts('V003_PURLIN_03',x,0)[0]-e],[10,17.5],atol=.001)
    for k,w in [('LOWER_SIX',305),('UPPER_SIX',285)]:assert np.allclose(dims('C02_BENT_'+i+'_'+k+'_CHUANFU')[[0,2]],w,atol=.002)
 ha=[n for n in names if 'HUAGONG' in (D[n].get('v003_origin_master') or D[n].get('c02_master_source') or '')]
 assert len(ha)==52
 for n in ha:
    pp=box(n);xy=pp[:,:2]
    if n.startswith('C02_CORNER_'):
       s=np.sign(xy.mean(0));th=np.ptp(xy@np.array([-s[1],s[0]])/2**.5)
    else:th=dims(n)[:2].min()
    assert np.allclose([th,dims(n)[2]],[214.2,153],atol=.001)
 for n in members('V003_SMALL_DOU')+members('V003_INFILL_DOU_')+members('V003_PURLIN_'):
    assert len(np.unique(box(n),axis=0))==8
 for k in members('V003_PURLIN_'):assert np.allclose(dims(k)[1:],185,atol=.002)
 for n in [k for k in names if k.startswith('TMP_') and k.endswith(('WINDOW_0','WINDOW_2'))]:
    wa=n.replace('WINDOW','WALL')
    assert np.all(abs(center(n)[[0,2]]-center(wa)[[0,2]])+dims(n)[[0,2]]/2<dims(wa)[[0,2]]/2)
    assert len(np.unique(box(wa),axis=0))==8
    assert abs(abs(center(n)[1]-center(wa)[1])-(dims(wa)[1]+dims(n)[1])/2-13)<.01
 print('all assertions passed')
if __name__=='__main__':test()
