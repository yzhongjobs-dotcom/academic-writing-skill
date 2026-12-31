"""Argument: independent-field-ilc from the reviewed d4460b19 tree. Synthetic kernel, no plant."""
import ast,json,sys
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.linalg import solve, solve_triangular, cho_solve, cho_factor
def read(name):
    return (Path(sys.argv[1])/name).read_text(encoding="utf-8")
def use(path,names):
    nodes=[v for v in ast.parse(read(path)).body if isinstance(v,(ast.FunctionDef,ast.ClassDef)) and v.name in names]
    assert {v.name for v in nodes}==set(names)
    exec(compile(ast.Module(nodes,type_ignores=[]),path,'exec'),globals())

R=.055**2
B=8
delay=2
d=np.exp(-.020/.4035)
a=json.loads(read("results/axis.json"))
P=np.array([[a['a2'],a['ab']],[a['ab'],a['b2']]])
def whitening():
    return np.linalg.cholesky(P)
def kernel(X,Y):
    return np.exp(-.5*((X[:,None]-Y)**2).sum(2))
val='realtime-precision/validation/'
use('sweep218.py',['Sweep','Block'])
use('occupy222.py',['posterior','recover'])
use(val+'rolling.py',['basis','coefficients'])
use(val+'servo_study.py',['project'])
rng=np.random.default_rng(24601)
U=np.array([[0.,0.],[1.,1.],[0.,2.]])
X=np.array([[.1,.1],[.8,.7],[.1,.1],[.1,.1],[1.,1.],[.2,.3]])
Z=np.array([0.,-.3,0.,.4,.2,.1])
F=rng.normal(5.,.5,len(Z))
T=np.array([[.1,.1],[.85,.9],[.1,1.8],[0.,0.]])
def pic(A,Y):
    a=((A[:,None]-U)**2).sum(2).argmin(1)
    y=((Y[:,None]-U)**2).sum(2).argmin(1)
    return np.where(a[:,None]==y,kernel(A,Y),kernel(A,U)@np.linalg.solve(kernel(U,U),kernel(U,Y)))
err=[]
reduction=[]
G=Sweep(U)
old=np.broadcast_to(P,(len(T),2,2))
for n in range(1,len(X)+1):
    G.details(X[n-1:n],Z[n-1:n],F[n-1:n])
    m,V,_=recover(G,T,posterior(G),0)
    H=np.c_[np.ones(n),Z[:n]]
    S=pic(X[:n],X[:n])*(H@P@H.T)+R*np.eye(n)
    for j,x in enumerate(T):
        C=pic(X[:n],x[None])*(H@P)
        u=C.T@np.linalg.solve(S,F[:n]-5-2*Z[:n])
        v=P-C.T@np.linalg.solve(S,C)
        err.extend((np.max(abs(u-m[j])),np.max(abs(v-V[j]))))
        reduction.append(min(np.linalg.eigvalsh(old[j]-V[j])))
    old=V.copy()
print("max PIC moment error",max(err),"min covariance decrement eigenvalue",min(reduction))
assert max(err)<1e-10 and min(reduction)>-1e-10
errors=[]
for n in (48,46,38,30,22,14,6):
    m=rng.normal(size=(n,2))
    V=np.broadcast_to(P,(n,2,2))
    q,b=coefficients(m,V)
    adjusted=2+np.clip(m[:,1],-.8,.8)
    a=m[:,0]+(adjusted-2-m[:,1])*P[0,1]/P[1,1]
    assert np.allclose(q,adjusted**2+P[1,1]) and np.allclose(b,a*adjusted+P[0,1])
    for length in (2,4):
        queue=rng.normal(size=length)
        z=0. if length==2 else rng.normal()
        left=queue[-1]
        actual=project("half",q,b,left,z,queue)
        for u in queue:
            z=d*z+(1-d)*u
        k=(n+7)//8
        A=np.array([np.interp(np.arange(1,n+1),8*np.arange(k+1),e) for e in np.eye(k+1)]).T
        D=np.diff(np.eye(k+1),axis=0)
        design=np.vstack((np.sqrt(q[2:,None])*A[:-2,1:]*.5,2*D[:,1:]))
        rhs=np.r_[-b[2:]/np.sqrt(q[2:])-.5*np.sqrt(q[2:])*(z+A[:-2,0]*left),-2*D[:,0]*left]
        c=np.linalg.lstsq(design,rhs,rcond=None)[0]
        errors.append(np.max(abs(A@np.r_[left,c]-actual)))
print("windows checked",len(errors),"max command error",max(errors))
assert max(errors)<1e-10
