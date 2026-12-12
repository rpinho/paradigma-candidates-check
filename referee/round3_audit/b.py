from glob import glob
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar
def peak(t,y,l):
 ls=LombScargle(t,y)
 f=np.linspace(.2,1/.083,l)
 i=ls.power(f).argmax()
 return 1/f[i],1/minimize_scalar(lambda x:-ls.power(x),bounds=(f[i]-.001 if l<50000 else f[i]-.0001,f[i]+(.001 if l<50000 else .0001)),method='bounded',options={'xatol':1e-11}).x
def fit(t,y,p,h):
 phase=np.pi*(t-4406.607)/p
 X=np.array([np.ones(len(t))]+[func(k*phase) for k in range(1,h+1) for func in (np.cos,np.sin)]).T
 inv=np.linalg.pinv(X);a=inv@y;res=y-X@a
 e=np.linalg.norm(inv,axis=1)*np.std(res)
 A=np.linalg.norm(a[3:5])
 d=np.arctan2(-a[4],-a[3])
 if h==3:print('B2',A,np.exp(-.5j*d)*complex(*a[1:3])/np.sqrt(np.mean(e[1:3]**2)))
 grad=(a[3]*inv[4]-a[4]*inv[3])*p/(2*np.pi*A**2)
 cl=np.linalg.norm(np.bincount((t-t.min()).astype(int),weights=grad*res))
 return d*p/(2*np.pi),np.sqrt(np.mean(e[3:5]**2))*p/(2*np.pi*A),cl,np.corrcoef(res[1:],res[:-1])[0,1]
rows=[];allty=[]
for fn in sorted(glob('../data/tess/target*/*/*.fits')):
 with fits.open(fn) as hd:
  sec=hd[0].header['SECTOR'];D=hd[1].data
  x,y=np.rint(WCS(hd[2].header).all_world2pix([[110.921898,-36.682117]],0)[0]).astype(int)
  ok=(D['QUALITY']==0)&np.isfinite(D['TIME'])&np.isfinite(D['FLUX']).all((1,2))
  t=D['TIME'][ok];F=D['FLUX'][ok];med=np.median(F,axis=0)
  F-=np.median(F[:,med<np.percentile(med,30)],axis=1)[:,None,None]
  ix=np.unique(np.floor((t-t[0])/(1/48)),return_inverse=True)[1]
  avg=lambda v:np.bincount(ix,v)/np.bincount(ix)
  T=avg(t)
  for r,n in [(1,3)]+([(1,5),(1,7),(0,3),(2,3)] if sec==61 else []):
   f=avg(F[:,y-r:y+r+1,x-r:x+r+1].sum((1,2)));f/=np.median(f)
   for m in np.split(np.arange(len(f)),np.where(np.diff(T)>.5)[0]+1):
    f[m]-=np.polynomial.Polynomial.fit(T[m],f[m],n)(T[m]) if len(m)>=20 else np.nan
   keep=np.isfinite(f)
   for _ in range(3):
    a=abs(f-np.median(f[keep]));keep&=a<7.413*np.median(a[keep])
   u,v=T[keep],f[keep]
   result=fit(u,v,.7804738,2)
   print(sec,r,n,len(u),*peak(u,v,20001),*result)
   if (r,n)==(1,3):
    rows.append(result[:2]);allty.append([u,v])
t,y=np.hstack(allty);print(len(t),peak(t,y,500000));fit(t,y,.78047,3)
z,s=np.array(rows).T;w=s**-2;d=w@z/w.sum();print(d,w.sum()**-.5,w@(z-d)**2)
