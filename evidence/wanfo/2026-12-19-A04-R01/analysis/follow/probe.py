from summary import *
test()
meta=json.loads(Path('audit/mesh.json').read_text())
extra={'坐标': '项目基准 RULE-P3-3-RECONSTRUCTED-DESIGN-DATUM-001 的正 Y 为南、负 Y 为北。仅限模型坐标，未作历史方向主张。','位置':'下列尺寸和中心坐标均以 mm 计','标签抽样':{},'令栱':{},'临时短木':[]}
for d,sign in [('N',1),('S',-1)]:
 for s,ct in [('V003_RAFTER_',68),('V003_INFILL_',15),('V003_FRONT_BACK_RING_',1)]:
    r=[n for n in members(s)if ('_'+d+'_' in n or n.endswith('_'+d))]
    assert len(r)==ct and all(sign*center(n)[1]>0 for n in r)
    extra['标签抽样'][s+d]={k:float(round(center(k)[1],3))for k in r}
for end,sign in [('FRONT',1),('REAR',-1)]:
 ns=[n for n in names if D[n].get('approval')=='D-285' and n.endswith(end)]
 assert len(ns)==23 and all(sign*center(n)[1]>0 for n in ns)
 extra['标签抽样']['D-285_'+end]={k:float(round(center(k)[1],3)) for k in ns}
assert np.isclose(center('TMP_FRONT_DOOR_HEADER')[1],-5395)
extra['标签抽样']['TMP_FRONT_DOOR_HEADER']=-5395
for k,d in zip(['east:LINGGONG_FRONT','east:LINGGONG_REAR','west:LINGGONG_FRONT','west:LINGGONG_REAR'],[[1016,149,213],[995,150,217],[1001,152,212],None]):
 if d:assert np.allclose(d,dims(k),atol=.01)
 extra['令栱'][k]={'外包长厚高':dims(k).round(2).tolist(),'报告332页长厚广':d or '未及'}
rings=members('V003_FRONT_BACK_RING_')+members('V003_SIDE_RING_')
ps=members('V003_PURLIN_')
assert len(ps)==7 and len(rings)==4
for n in members('V003_TIE_TO_EAVE_'):
 i=names.index(n); x,y,z=center(n)
 above=[names[j] for j in np.where((U==1)&(pairs[i,:,:2].min(1)>=-.01)&(B[:,2]>B[i,2]))[0]]
 assert not set(above).intersection(ps+rings)
 j=np.nonzero(mm[i])[0][0]; c=names[j]
 axis=1 if n.endswith(('_0_1','_0_-1')) else 0
 link=[r for r in rings if np.sign(center(r)[axis])==np.sign([x,y][axis]) and abs(center(r)[axis])>4000][0]
 offset=-pairs[i,names.index(link),axis]; assert np.isclose(offset,427.5,atol=.01)
 if axis:
    p='V003_PURLIN_06' if y>0 else 'V003_PURLIN_00'
    g=-pairs[i,names.index(p),1];assert np.isclose(g,618.5,atol=.01)
 drop=zcuts(n,x,y)[0]-zcuts(c,x,y)[1]
 rec={'名称':n,'中心坐标':center(n).round(3).tolist(),'唯一相交或接触网格':c,'中心线上离二昂上表面净距':round(float(drop),3),'同侧临时横木':link,'平面投影净距':round(float(offset),3),'正负Y侧到外檐临时槫的平面投影净距':round(float(g),3)if axis else None,'上方平面外包框有重合的屋顶组候选件':above}
 extra['临时短木'].append(rec)
print('centre offsets',Counter(k['中心线上离二昂上表面净距'] for k in extra['临时短木']))
for n in members('V003_TIE_TO_EAVE_'):
 print(n,len([x for x in rr if n in x[:2]]))
h=[float(center(n)[1])for n in ['V003_PURLIN_04','UPPER_PURLIN_FRONT','V003_PURLIN_02','UPPER_PURLIN_REAR']]
assert np.allclose(h,[3213,1836,-3213,-1836])
extra['上平槫绝对离脊水平距离']={'临时':3213,'局部保留':1836,'差值':1377}
meta['补查']=extra
Path('follow/mesh.json').write_text(json.dumps(meta,ensure_ascii=False,indent=1))
