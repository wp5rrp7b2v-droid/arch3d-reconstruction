from pathlib import Path
import fitz,glob
import numpy as np
p=fitz.open(glob.glob('sources/*/*.pdf')[0])
for page in [11,12,13]:
 pg=p[280+page];img=pg.get_images()[0]
 px=fitz.Pixmap(p,img[0])
 # use native-resolution pixels of scanned sheets for measurements
 ar=np.rot90(np.frombuffer(px.samples,dtype=np.uint8).reshape(px.height,px.width,px.n),-1,axes=(0,1))
 gray=ar[:,:,:3].astype('f').mean(-1)
 print(page,gray.shape)
 np.save("pilot/sheet%d.npy"%page,gray)
