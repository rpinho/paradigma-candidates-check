import glob,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar
from scipy.stats import median_abs_deviation
def extract(r=1,deg=3,minutes=30):
 f=cube[:,j-r:j+r+1,i-r:i+r+1].sum((1,2))
 k=np.unique(np.floor((t-t[0])/(minutes/1440)),return_inverse=True)[1]
 x,y=[np.bincount(k,weights=v)/np.bincount(k) for v in (t,f)]
 y/=np.median(y)
 for m in np.split(np.arange(len(x)),np.where(np.diff(x)>.5)[0]+1):
  y[m]=y[m]-np.polynomial.Legendre.fit(x[m],y[m],deg)(x[m]) if m.size>=20 else np.nan
 for _ in range(3):
  good=abs(y-np.nanmedian(y))<5*1.4826*median_abs_deviation(y,nan_policy='omit')
  x,y=x[good],y[good]
 return x,y
def timing(x,y,p=.7804738):
 a=np.pi*(x-4406.607)/p
 X=np.array([a**0,np.cos(a),np.sin(a),np.cos(2*a),np.sin(2*a)]).T
 H=np.linalg.pinv(X); b=H@y
 res=y-X@b
 u,v=b[-2:]; scale=p/(2*np.pi)
 err=scale*np.linalg.norm(H[-2:])*res.std()/np.sqrt(2*(u*u+v*v))
 infl=scale*(u*H[-1]-v*H[-2])/(u*u+v*v)*res
 return scale*np.arctan2(-v,-u),err,np.linalg.norm(np.bincount((x-x.min()).astype(int),weights=infl)),np.corrcoef(res[1:],res[:-1])[0,1]
def peak(x,y):
 l=LombScargle(x,y)
 f=np.linspace(.2,1/.083,500000 if len(x)>5000 else 30000)
 best=f[l.power(f).argmax()]
 return 1/minimize_scalar(lambda v:-l.power(v),bounds=(best-.0004,best+.0004),method='bounded',options={'xatol':1e-11}).x
def summary(arr):
 d,e=np.array(arr).T[:2]; w=e**-2
 avg=np.average(d,weights=w)
 print(avg,w.sum()**-.5,w@((d-avg)**2))
allxy=[]; now=[]; old=[]
for path in sorted(glob.glob('data/tess/target*/*/*.fits')):
 with fits.open(path) as h:
  s=h[0].header['SECTOR']; d=h[1].data
  i,j=np.rint(WCS(h[2].header).all_world2pix([[110.921898,-36.682117]],0)[0]).astype(int)
  use=(d['QUALITY']==0)&np.isfinite(d['TIME'])&np.isfinite(d['FLUX']).all((1,2))
  t=d['TIME'][use]; cube=d['FLUX'][use].astype(float)
  mid=np.median(cube,axis=0)
  cube-=np.median(cube[:,mid<np.percentile(mid,30)],axis=1)[:,None,None]
  x,y=extract(); allxy.append((x,y)); now.append(timing(x,y)); old.append(timing(x,y,.78047))
  print(s,len(x),'%.8f %.7f %.7f %.7f %.4f %.7f'%(peak(x,y),*now[-1],old[-1][0]))
  if s==61:
   for opt in [(1,5),(1,7),(0,3),(2,3),(1,3,10)]:
    print(opt,'%.7f %.7f %.7f %.4f'%timing(*extract(*opt)))
summary(now); summary(old)
x,y=np.hstack(allxy)
print(len(x),peak(x,y))
