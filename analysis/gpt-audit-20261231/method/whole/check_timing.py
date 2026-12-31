"""python check_timing.py <independent-field-ilc>. Simulation scheduler test with deterministic stand-ins."""
import ast, sys
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np

root=Path(sys.argv[1])/'realtime-precision/validation'
def read(file):
    return (root/file).read_text(encoding='utf-8')
def get(file,name):
    return next(n for n in ast.parse(read(file)).body if isinstance(n,ast.FunctionDef) and n.name==name)
# Preserve trial's execution loop. Replace the reporting / disk I/O tail with a return.
func=get('rolling.py','trial')
stop=next(i for i,n in enumerate(func.body) if isinstance(n,ast.Assign) and n.targets[0].id=='label')
func.body=func.body[:stop]+[ast.Return(ast.Name('trace',ast.Load()))]
tree=ast.Module([get('baseline.py','avg'),func],type_ignores=[])
exec(compile(ast.fix_missing_locations(tree),'reviewed source','exec'))

B,LEAD,H=8,2,6
N=1951*B
os=NS(environ={})
T=[(None,i%40,None,False) for i in range(80)]
edges=np.linspace(0,1951,41,dtype=int)
slices=[(r*1951+a,r*1951+b) for r in range(2) for a,b in zip(edges,edges[1:])]
clock=rss=lambda:0
metrics=lambda *args:dict(rmse='n/a',peak='n/a')
rs=NS(C=None,to_model=lambda p:p/[400.,250.]*[108.,72.])
contact=NS(force=lambda x,y,z:(5+2*z,))
axis=lambda *args:NS(step=lambda u,*a,**k:(.7*u,))
k=np.arange(N)
dt=.018+.001*(k%5)
data=[]
obs=[]
calls=[]
shared=[]
class Recorder:
    def __init__(self,*args):
        self.nd=0
        shared.append(self)
    def details(self,x,z,f):
        obs.append((x.copy(),z.copy(),f.copy()))
sw=NS(Sweep=Recorder)
def field(G,x):
    assert G is shared[0] and len(obs)==len(calls)
    return x[:,0],x[:,1]
def controller(arm,q,b,left,z,queue):
    assert arm=='half'
    calls.append((q.copy(),left,z,queue.copy()))
    # Deliberate reversals and saturation to distinguish buffered and applied values.
    return (4.2 if int(q[0])//B%32<16 else -4.2)+np.arange(len(q))*.002
for r in range(2):
    xy=np.c_[k+r,2*k]
    data.append((np.c_[k,k],xy,dt,np.zeros(N),.001*(k%11)))
traces=trial('half',data,17,controller=controller)
assert len(shared)==1 and len(calls)==len(obs)==3902
err=0.
for r,(F,Z,U) in enumerate(traces):
    _,xy,_,_,noise=data[r]
    expected=np.zeros(N)
    for t in range(0,N,B):
        i=1951*r+t//B
        q,left,z,queue=calls[i]
        a=t+2
        assert np.array_equal(q,np.arange(a,min(a+48,N)))
        assert abs(left-expected[t+1])<1e-11
        assert abs(z-(.7*expected[t-1] if t else 0.))<1e-11
        assert np.allclose(queue,expected[max(0,t-2):t+2],atol=1e-11,rtol=0)
        expected[a:a+len(q)]=(4.2 if t//B%32<16 else -4.2)+np.arange(len(q))*.002
        for j in range(t,t+B):
            prev=expected[j-1] if j else 0.
            inc=2.5*dt[j]
            limited=min(3.,max(-3.,expected[j]))
            expected[j]=prev+min(inc,max(-inc,limited-prev))
        x,m,f=obs[i]
        sl=slice(t,t+B)
        assert x.shape==(1,2) and m.shape==f.shape==(1,)
        assert np.allclose(x,rs.to_model(xy[sl].mean(0)/.96+[200,125]),atol=1.e-11,rtol=0)
        assert np.allclose(m,.7*expected[sl].mean(),atol=1.e-11,rtol=0)
        assert np.allclose(f,5+1.4*expected[sl].mean()+noise[sl].mean(),atol=1.e-11,rtol=0)
    err=max(err,abs(expected-U).max(),abs(.7*expected-Z).max())
print('groups',len(obs),'ticks',len(traces)*N,'max applied or displacement difference',err)
assert err<1.e-11
