"""Source constrained test profiles. Not reconstructed joinery."""
import json, math, sys
from pathlib import Path
F=15.3
B=json.load(open('../A14/actual.json'))
assert len(B)==1695
# FIG 09 underside plan: diag between NW column and west six-rafter frame. Manual screen image coordinates.
# crop plan290_NW.png: column 141,159 / neighbor x 292,159 / neighbor y 141,310 / end ~282,302.
# use average of 141 / 143 pixel displacement / 151-pixel 230-fen bay.
t_end=-((141+143)/2)/151*230
# rounded 216 fen, end registry only; outer start at column centre, not a confirmed historic endpoint.
t_min=-216
z_low=max(p[2] for p in B['NW_B2']['v'])
h_low=325/F
gap=21
z_up=z_low+h_low+gap
# cross section in Appendix 1-6 PDF p343 (printed 328): 325x188/204 max; 325x186/200 max.
def bar(k,name,z,w,maximum):
    h=325/F; w_fen=w/F
    def pos(t,u,dz):return [-375-t-u/math.sqrt(2),700+t-u/math.sqrt(2),z+dz]
    v=[pos(t,u,dz) for dz in (0,h) for t,u in [(t_min,-w_fen/2),(0,-w_fen/2),(0,w_fen/2),(t_min,w_fen/2)]]
    f=[[0,2,1],[0,3,2],[4,5,6],[4,6,7],[0,1,5],[0,5,4],[1,2,6],[1,6,5],[2,3,7],[2,7,6],[3,0,4],[3,4,7]]
    return dict(name=name,ref='测绘报告 PDF p81/83/84/289/290/343 (图2-42、附件1-6 内西北缝)',note='实测主截面，水平直杆及试验标高；端界工作读图、暗口未知。递角栿/隐衬角栿与上下材对应待核。禁止作为正式构件。',v=v,f=f,parents=[],tier=18,trial=True,height_mm=325,width_mm=w,max_width_mm=maximum,t_range=[t_min,0],z_bottom=z)
tag=sys.argv[1]
D=dict(B)
if tag in ('lower','pair'): D['A15R01_LOWER_GAUGE']=bar('A15R01_LOWER_GAUGE','西北角45°下斜乳栿 · 截面试装',z_low,188,204)
if tag in ('upper','pair'): D['A15R01_UPPER_GAUGE']=bar('A15R01_UPPER_GAUGE','西北角45°上斜乳栿 · 截面试装',z_up,186,200)
Path(tag+'.json').write_text(json.dumps(D,ensure_ascii=False))
Path('params.json').write_text(json.dumps(dict(source='报告PDF p343，内西北缝 45°斜乳栿上下实测高均325，宽188/186，最大厚204/200；p83间距一材一栔、垫单材栱；p84图2-42有刻槽',scale_mm_per_fen=F,plan_crop=dict(column=[141,159],neighbor_x=[292,159],neighbor_y=[141,310],end=[282,302],axis_span_fen=230,raw_t_end=t_end,trial_t_end=t_min,trial_t_start=0),vertical_reference=dict(lower_bottom_fen=z_low,lower_bottom_ref='NW_B2 top, existing A14 second diagonal gong; p81 lower 6-rafter beam at second jump only an analogue, not measured corner seat',upper_bottom_fen=z_up,clear_gap_fen=gap,gap_basis='1材1栔=21分工作换算，未证实际西北标高',lower_top_fen=z_low+h_low),limitation='无实际端榫、放置角构件名上下对应尚不明，实际标高未证；不是建造完整斜乳栿或角梁。'),ensure_ascii=False,indent=2))
print('SOURCE_GAUGE',tag,len(D),'t',t_min,'z',z_low,z_up)
