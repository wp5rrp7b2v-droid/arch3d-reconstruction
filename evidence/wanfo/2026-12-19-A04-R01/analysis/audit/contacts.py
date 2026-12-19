from first import *
import ctypes as ct
lib=ct.CDLL('audit/ct.so')
f=lib.closepairs; f.argtypes=[ct.c_void_p,ct.c_int,ct.c_void_p,ct.c_int,ct.c_double,ct.c_int,ct.c_int];f.restype=ct.c_int
for k,v in M.items():
 M[k]=np.ascontiguousarray(v)
def near(a,b,eps):
 p=M[a];q=M[b]
 return f(p.ctypes.data,len(p),q.ctypes.data,len(q),eps,int(a!=C02),int(b!=C02))
def screen(eps):
 mat=np.zeros(pairs.shape[:2],np.int32)
 for i,j in zip(*np.where(np.triu(pairs.min(axis=-1)>=-eps,1))):
    mat[i,j]=mat[j,i]=near(names[i],names[j],eps)
 L=comp(mat,4)
 print('Surface proxy / containing',Counter(np.triu(mat,1).reshape(-1)))
 gs=defaultdict(list)
 for k in sorted(set(L)):
    gs[tuple(sorted(Counter(kind(n) for i,n in enumerate(names) if L[i]==k).items()))].append(k)
 for key,v in gs.items():
    cnt=sum(nn for _,nn in key)
    print('size',cnt,'how many',len(v),'e.g.', [names[i] for i in np.where(L==v[0])[0][:6]])
 return mat,L
if __name__=='__main__':
 for eps in [0.01,1.0]:
    print('eps',eps);mat,L=screen(eps); np.save('audit/near_%s.npy'%eps,mat)
    for k in ['C02_W_PING_SUPPORT_1','V003_FRONT_BACK_RING_N','C02_E_SHUZHU','V003_TIE_TO_EAVE_2_0_0_-1','V003_INFILL_HUA_E_1','C02_BENT_E_PINGLIANG','C02_BENT_E_FOUR_CHUANFU','C02_E_CHASHOU_1','V003_PURLIN_03',C02]:
      print(k,L[names.index(k)],Counter([kind(names[j]) for j in np.where(mat[names.index(k)]>0)[0]]))
