import numpy as np
# Inputs restricted to sheet 08 and 10. Reconstruct central span between the two frame planes; no claim about members beyond this span.
depth=10710.0
Xframe=4437.0/2
purlinY=np.array([0,1836.,1836.+1760,13617/2])
purlinDrop=np.cumsum([0.,1255.,933.,1346.])
# Dimensions refer to purlin tops. Topmost point per cut section. Top of ridge is the local Z datum.
arr=np.array([[float(x),float(y*i),float(-z)] for y,z in zip(purlinY,purlinDrop) for i in ([-1,1] if y else [0]) for x in [-Xframe,Xframe]]).reshape(7,2,3)
arr=arr[np.argsort(arr[:,0,1])]
assert np.isclose(arr[3,0,1],0)
np.save('pilot/axes.npy',arr)
print(arr.tolist())
