from geom import *
import vtk
from vtk.util import numpy_support as nu
def second(n,x,y):
    tris=M[n]
    pts=vtk.vtkPoints();pts.SetData(nu.numpy_to_vtk(np.ascontiguousarray(tris.reshape(-1,3)), deep=True))
    faces=vtk.vtkCellArray()
    for f in range(len(tris)):faces.InsertNextCell(3,[3*f,3*f+1,3*f+2])
    mesh=vtk.vtkPolyData();mesh.SetPoints(pts);mesh.SetPolys(faces)
    weld=vtk.vtkCleanPolyData();weld.SetInputData(mesh);weld.Update()
    tree=vtk.vtkOBBTree();tree.SetDataSet(weld.GetOutput());tree.BuildLocator()
    cut=vtk.vtkPoints();tree.IntersectWithLine([x,y,0],[x,y,10000],cut,None)
    h=[cut.GetPoint(k)[2] for k in range(cut.GetNumberOfPoints())]
    got=zcuts(n,x,y)
    assert len(got)==len(h)==2 and np.allclose(got,h,rtol=0,atol=.002),(n,got,h)
    return np.array(h)
for nm,ix,x in [('east','E',2218.5),('west','W',-2218.5)]:
    for a,b in [(nm+':PINGLIANG','C02_BENT_'+ix+'_UPPER_SIX_CHUANFU'),('RIDGE_PURLIN','C02_BENT_'+ix+'_FOUR_CHUANFU')]:
        p=second(a,x,0);q=second(b,x,0)
        print(a,b,round(min(p[1],q[1])-max(p[0],q[0]),1))
    for s in [-1,1]:
        p=second('C02_BENT_'+ix+'_FOUR_CHUANFU',x,1320*s)
        q=second(f'C02_{ix}_PING_SUPPORT_{s}',x,1320*s)
        r=second('C02_BENT_'+ix+'_PINGLIANG',x,1320*s)
        print(ix,s,q[0]-p[1],r[0]-q[1])
