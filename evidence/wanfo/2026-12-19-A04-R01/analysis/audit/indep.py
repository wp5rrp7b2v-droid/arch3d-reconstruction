from first import *
import vtk
from vtk.util import numpy_support as nu
def poly(n):
 t=M[n]
 points,inv=np.unique(t.reshape(-1,3),axis=0,return_inverse=True)
 pts=vtk.vtkPoints();pts.SetData(nu.numpy_to_vtk(points,deep=True))
 faces=vtk.vtkCellArray()
 for v in inv.reshape(-1,3):faces.InsertNextCell(3,[int(x) for x in v])
 o=vtk.vtkPolyData();o.SetPoints(pts);o.SetPolys(faces)
 return o
meshes={n:poly(n) for n in M}
from functools import lru_cache
@lru_cache(None)
def tree(n):
 t=vtk.vtkOBBTree();t.SetDataSet(meshes[n]);t.BuildLocator();return t
def span(n,x,y):
    hit=vtk.vtkPoints();hit.SetDataTypeToDouble()
    tree(n).IntersectWithLine([x,y,-10],[x,y,10000],hit,None)
    return sorted(hit.GetPoint(k)[2] for k in range(hit.GetNumberOfPoints()))
def collision(a,b):
 c=vtk.vtkCollisionDetectionFilter()
 for k,n in enumerate([a,b]):
    c.SetInputData(k,meshes[n]);m=vtk.vtkMatrix4x4();m.Identity();c.SetMatrix(k,m)
 c.SetBoxTolerance(.001);c.SetCellTolerance(1e-10);c.SetNumberOfCellsPerNode(3)
 c.SetCollisionModeToFirstContact();c.Update()
 return int(c.GetNumberOfContacts())
if __name__=='__main__':
 m=np.load('audit/near_0.01.npy')
 L=connected_components(m,directed=False)[1]
 sep=(L[:,None]!=L[None,:])
 examples=[]
 for i,j in zip(*np.where(np.triu(sep&(pairs.min(2)>=-1),1))):
    examples.append((i,j,collision(names[i],names[j])))
 print('pairs across groups within 1mm box',len(examples),'vtk',sum(c for i,j,c in examples))
 rows=json.loads(Path('audit/overlaps.json').read_text())
 out=[];fail=[]
 for r in rows:
    a,b,x,y,z,r1,r2=r
    t,u=span(a,x,y),span(b,x,y)
    if len(t)==len(u)==2 and np.allclose([*t,*u],[*r1,*r2],atol=.003,rtol=0) and min(t[1],u[1])-max(t[0],u[0])>1.0:out.append(r)
    else:fail.append((a,b,round(z,2),t,u))
 print('independently confirmed',len(out),'rejected',len(fail))
 print(fail[:5])
 Path('audit/proven.json').write_text(json.dumps(out))
 print('purlins',len([r for r in out if set([kind(r[0]),kind(r[1])])=={'PURLIN','rafter'}]))
 print('group purlin and rafter',len(set(n for r in out if any(n.startswith('V003_PURLIN_')for n in r[:2])for n in r[:2]if n.startswith('V003_RAFTER_'))))
 print('pairs local-to-guide',sum((D[r[0]].get('approval')=='D-285')!=(D[r[1]].get('approval')=='D-285') for r in out))
 print('pairs local only',sum(D[r[0]].get('approval')==D[r[1]].get('approval')=='D-285' for r in out))
