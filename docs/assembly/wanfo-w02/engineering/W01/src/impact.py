from audit import *
seats={}
for j in ['NW_XF05','NW_YF05']:
 g=face(K[0],105,-1).intersection(face(j,105,1));xy=sh.get_coordinates(g);t=((xy[:,1]-700)-(xy[:,0]+375))/2
 area=g.area*F**2
 a0=next(c[2] for c in ledger if c[:2]==[j,K[0]])
 assert abs(a0-area)<.01 and t.max()<-8.65
 seats[j]={'t':[t.min(),t.max()],'area_mm2':area,'z':105,'after_cut_t_minus8_65_mm2':0}
dump('seat_impact.json',seats)
for n,counts in [('r01_pair',[14,11]),('core',[11,11]),('endplane',[13])]:
 r=json.load(open(P/(n+'.json')))
 assert [len(a['overlaps'])for a in r.values()]==counts
 assert len(list(r.values())[0]['residual']['all']['parts'])==2
assert len(ledger)==17
print('W01 AUDIT REPRODUCED / NO CANDIDATE APPROVED')
