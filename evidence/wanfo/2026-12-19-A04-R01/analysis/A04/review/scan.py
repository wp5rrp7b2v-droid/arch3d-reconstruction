import sys, numpy as np
sys.path.insert(0,'../work')
from reference import openref,extract,Image
for k in [291,292,293,294]:
 im=extract(openref(),k).transpose(Image.Transpose.ROTATE_270).convert('L');im.save(str(k)+'.png')
