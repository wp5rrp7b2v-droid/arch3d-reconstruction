import json,numpy as np
from PIL import Image
from scipy.signal import find_peaks
from scipy.ndimage import gaussian_filter1d
figs=json.load(open('../src/pick.json'))
figs['10']=[[[952.5,1284],[2526,1283]],[[740,1031],[1213,833],[1471,698],[1741,512],[2010,697],[2268,833],[2739,1030]]]
for fi in ('10','11','12'):
 heads,seed=figs[fi]
 im=np.array(Image.open(str(281+int(fi))+'.png')).astype(float);s=np.linalg.norm(np.diff(heads,axis=0))/700
 for side,(x,y) in enumerate(heads):
  for a,b in [(x,y),(seed[-side][0],y)]:
   u=gaussian_filter1d(255-im[:,round(a)-6:round(a)+7].mean(axis=1),.72)
   peaks=find_peaks(u,prominence=31,distance=4)[0]
   print(fi,'SN'[side],a,[(int(q),round(float((y-q)/s),1)) for q in peaks[::-1] if -1<(y-q)/s<135])
