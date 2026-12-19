"""R02. Read original north bay. Manual pixel picks are in local, unscaled scan windows.
03 is a location and lower-level control only. 13 is a section, not a second field survey.
In the model, X increases eastwards and north is Y=700. For the exterior presentation, rotate by 180 degrees.
"""
from common import *
from form import F
# Centres of flanking columns, central dou and paired stations. Sections normalized by column span.
def px(axis,centre,picks):
 s=(axis[1]-axis[0])/290.
 return dict(column_axes_px=axis,centre_px=centre,px_per_fen=s,rows_px=picks,rows_fen={k:[round((x-centre)/s,3)for x in v] for k,v in picks.items()})
def compare13(H,old):
 c=px([273.5,899.5],587,{110:[487,537,587,636,686.5],131:[537,587,636.5]})
 c.update(crop='mid13.png',y_bands_px={110:[306,326],131:[253,277]})
 for title,model in [('previous',old),('candidate',H)]:
  q={}
  for h,xs in c['rows_fen'].items():
   target=sorted(set(x for x,y in model[h]))
   unmatched=[p for p in xs if min(abs(p-x)for x in target)>=2]
   q[h]=dict(stations=target,missing=unmatched,error_to_nearest_fen=[round(min(abs(p-x)for x in target),3) for p in xs])
   if title=='candidate':assert not unmatched and len(target)==len(xs)
   else:assert len(unmatched)==2
  c[title]=q
 return c
if __name__=='__main__':
 d=read('R01');assert len(d)==723
 for f,x in [('R01_check','391f382c7f09cc677030d8de7d4c03d124b8cc7bc548ca6a161e2e8eb0950680'),('R01_back_check','06ff7f4395445e056c20c670060fa1cd9e97904550735f135974c56bd088a7f4')]:
  assert checksum(f+'.json')==x
 axis=[centre(d[k])[0] for k in ('W_NP01','E_NP01')];assert axis==[-145,145]
 assert all(round(centre(d[k])[1])==700 for k in ('NI_G','NI_P','NI_D4C','NI_D5C'))
 assert [round(centre(d[k])[1])for k in ('NI_D4B','NI_D4A')]==[652,748]
 c=px([67.5,586.5],327.5,{47:[286.5,327.5,369],68:[244.5,327.5,411]})
 c.update(crop='north03.png',y_bands_px={47:[115,129],68:[77,90]},upper='Upper two rows hidden by tile eaves. Do not extrapolate.')
 old=locs(d);c['abs_error_fen']={}
 for h,z in c['rows_fen'].items():
  t=sorted(set(x for x,y in old[h]))
  err=abs(np.array(t)-z);assert max(err)<2
  c['abs_error_fen'][h]=np.round(err,3).tolist()
 def span(k,ax):return float(dims(d[k])[1,ax]-dims(d[k])[0,ax])
 assert span('NI_G',0)==span('NI_L',0)==58
 assert span('NI_H1',0)==span('NI_Y',0)==10
 h2=centre(d['NI_D2A'])[1]-700;assert h2==48
 # Inferred half-exposed projection from the crossing 10-fen piece. Individual measurements are not upper-member surveys.
 vals=[('瓜子栱半露长',364,(span('NI_G',0)-10)/2,(65-10)/2),('慢栱半露长',730,(105-10)/2,(107-10)/2),('令栱按半露长解释',371,(span('NI_L',0)-10)/2,None),('一二总出跳 R',735,h2,None),('一二总出跳 L',739,h2,None)]
 audit=[]
 for title,v,r,alt in vals:
  val=round(r*F,2);diff=round(val-v,2)
  assert abs(diff)<F and (alt is None or abs(diff)<abs(alt*F-v))
  audit.append(dict(label=title,observed_mm=v,trial_fen=r,trial_mm=val,trial_minus_observed_mm=diff,other_mm=round(alt*F,2)if alt else None))
 output('north_check',dict(scale_ok=True,table=audit,elevation03=c,unit_mm=F,scope='One central intercolumnar bracket, north eaves. Upper geometry is inferred.',
 section_mm=dict(Hua1=[223,155],Hua2=[209,158],Gua=[201,None],Man=[219,None],Ling=[220,155],Yacao=[209,156]),section_trial_mm=[round(14*F,2),10*F],section_limit='Measure of individual members, not a section of the two upper returns. Kept normalized.',
 full_depth_mm=700*F,first_and_second_jump_R_L_mm=[735,739],first_and_second_jump_south_R_L_mm=[727,726],source_pdf='94c2fedef64fd81ce225e04da4757d33ada34b9413b01baaf023fa72baed3472'))
 print('Northern dimensional class and elevation control PASS',c['abs_error_fen'])
