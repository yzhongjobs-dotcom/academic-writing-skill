"""Run with python check_kernel.py <independent-field-ilc>. No simulation, no robot I/O."""
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile
import hashlib, sys, numpy as np
src = Path(sys.argv[1])
def archive_text():
    raw = (src/'R6.zip').read_bytes()
    assert hashlib.sha1(b'blob %d\0' % len(raw)+raw).hexdigest() == '7ba8250e73dadd088d98eb37cabf02a3fb3c29fe'
    with ZipFile(src/'R6.zip') as a:
        return {n:a.read(n).decode() for n in ('polar.py','core.py','space.py')}
files = archive_text()
base = (Path(__file__).resolve().parent.parent/'check_method.py').read_text()
exec(base[:base.rindex('U=np.array')])
disk_read=read
def read(name):
    return files[name] if name in files else disk_read(name)
L=np.array([108.,72.])
use('core.py',['modes','spec'])
use('space.py',['kernel'])
# Only the reviewed parameter assignments from the pinned modules.
exec('ridge='+files['space.py'].split('ridge=',1)[1].split('def kernel',1)[0])
exec('omega='+files['polar.py'].split('omega=',1)[1].split('def phi',1)[0])
use('polar.py',['phi'])
space=SimpleNamespace(ridge=np.r_[ridge,np.full(8,.038)])
polar=SimpleNamespace(phi=phi,basekernel=kernel,bands=bands)
use('sweep218.py',['kernel'])
U=(50*np.stack(np.meshgrid(np.arange(8),np.arange(5)),2).reshape(-1,2)+25)/[400.,250.]*L
X=U[[0,7,0,0,39,20]]+np.array([[1.,2.],[3.,2.],[1.,2.],[.5,.5],[0.,0.],[1.,2.]])
T=np.vstack((X[0],X[1],U[2],U[39]))
W=2*np.pi*np.array([(0,0)]+[(m,n) for m in range(11) for n in range(-7,8) if m>0 or n>0])/L
assert W.shape==(158,2)
def formula(X,Y):
    h=X[:,None,:]-Y
    r2=(h*h).sum(2)
    val=sum(np.exp(-r2/(2*s*s)) for s in (6,12,17))
    val+=np.exp(-.5*((np.sin(np.pi*h/L)*L/(12*np.pi))**2).sum(2))
    for j in range(8):
        c,s=np.cos(j*np.pi/8),np.sin(j*np.pi/8)
        a,b=W.T
        weights=np.exp(-.5*((24*(a*c+b*s))**2+(6.6*(b*c-a*s))**2))
        val+=np.cos(h@W.T)@(weights/weights.sum())
    return (val+.457*(h==0).all(2))/12.457
A=np.vstack((U,X,T))
diff=abs(kernel(A,A)-formula(A,A)).max()
print('max kernel error',diff)
assert diff<1.e-12
batch=base[base.rindex('Z=np.array'):base.rindex('errors=[]')]
batch=batch.replace(base[base.rindex('T=np.array'):base.rindex('def pic')],'')
exec(batch)
