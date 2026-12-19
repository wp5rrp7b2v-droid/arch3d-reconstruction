import numpy as np
from scipy.signal import find_peaks
S=3226/1650
for page in [11,12]:
 im=np.load(f"pilot/sheet{page}.npy")
 for xi in ([355.5,1297.] if page==11 else [276,1296.]):
  cy=674 if page==11 else 731
  print(page,xi,cy)
  def peaks(v,i,n):
   ix=find_peaks(v,distance=3,prominence=15)[0];ix=ix[np.argsort(v[ix])[::-1][:n]]
   print([(int(j+i),round((j+i)/S,1).item(),int(v[j])) for j in ix])
  x=int(xi*S);y=int(cy*S)
  for off in [(4,70),(-82,-66),(5,19),(48,69)]:peaks(255-im[y+int(off[0]*S):y+int(off[1]*S),x-60:x+60].mean(0),x-60,7)
  peaks(255-im[y-24:y+24,x-32:x+32].mean(1),y-24,3)
