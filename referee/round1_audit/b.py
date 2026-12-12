import numpy as np
from glob import glob
from astropy.io import fits
from astropy.wcs import WCS
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar
def measure(t,y,p):
 a=np.pi*(t-4406.607)/p
 X=np.array([np.ones_like(a),np.cos(a),np.sin(a),np.cos(2*a),np.sin(2*a)]).T
 v=np.linalg.pinv(X)
 b=v@y
 r=y-X@b
 x,z=b[-2:]
 k=p/(2*np.pi)
 grad=k*(-z*v[-2]+x*v[-1])/(x*x+z*z)
 # cluster sandwich, 1 d blocks
 block=np.bincount((t-t.min()).astype(int),weights=grad*r)
 return k*np.arctan2(-z,-x),np.std(r)*np.linalg.norm(v[-2:])*k/np.hypot(x,z)/np.sqrt(2),np.linalg.norm(block),np.corrcoef(r[1:],r[:-1])[0,1]
rows=[]; curves=[]
for file in sorted(glob('../data/tess/target*/*/*.fits')):
 with fits.open(file) as h:
  s=h[0].header['SECTOR']
  x,y=np.rint(WCS(h[2].header).all_world2pix([[110.921898,-36.682117]],0)[0]).astype(int)
  d=h[1].data
  m=(d['QUALITY']==0)&np.isfinite(d['TIME'])&np.isfinite(d['FLUX']).all((1,2))
  t=d['TIME'][m]; f=d['FLUX'][m].astype(float)
 sky=np.median(f,0)
 f-=np.median(f[:,sky<np.percentile(sky,30)],1)[:,None,None]
 idx=np.unique(np.floor((t-t[0])*48),return_inverse=True)[1]
 def avg(a):return np.bincount(idx,a)/np.bincount(idx)
 t=avg(t)
 for radius in ([1,0,2] if s==61 else [1]):
  lc=avg(f[:,y-radius:y+radius+1,x-radius:x+radius+1].sum((1,2)))
  for order in ([3,5,7] if s==61 and radius==1 else [3]):
   r=np.full_like(t,np.nan)
   for j in np.split(np.arange(len(t)),np.flatnonzero(np.diff(t)>.5)+1):
    if len(j)>=20:r[j]=(lc[j]-np.polynomial.Polynomial.fit(t[j],lc[j],order)(t[j]))/np.median(lc)
   good=np.isfinite(r)
   for _ in range(3):
    a=abs(r-np.median(r[good]))
    good &= a<7.413*np.median(a[good])
   pair=t[good],r[good]
   old=measure(*pair,.78047); new=measure(*pair,.7804738)
   print(s,radius,order,good.sum(),np.round(old[:2]+new,7))
   if radius==1 and order==3:
    curves.append(pair);rows.append([old,new])
for col in np.array(rows).transpose(1,2,0):
 dt,err=col[:2]; w=err**-2
 mu=np.average(dt,weights=w)
 print('mean,se,chi2',mu,w.sum()**-.5,w@((dt-mu)**2))
t,r=map(np.concatenate,zip(*curves))
ls=LombScargle(t,r)
freq,power=ls.autopower(minimum_frequency=.2,maximum_frequency=1/.083,samples_per_peak=10)
f=freq[power.argmax()]
print('peak',1/minimize_scalar(lambda x:-ls.power(x),bounds=(f-.0001,f+.0001),method='bounded',options={'xatol':1e-11}).x)
