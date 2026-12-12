from glob import glob
import numpy as np,pandas as pd
from astropy.coordinates import SkyCoord
read=lambda pat:pd.read_csv(glob('../data/'+pat)[0])
p=read('E/t*ps1*');s=read('E/t*sdss*')
s=s[(s.psfMagErr_r>0)&(s.psfMagErr_r<.25)]
p=p[(p.psfFluxErr>0)&(p.psfFlux>5*p.psfFluxErr)]
t=np.r_[p.obsTime,s.mjd+.5]; nights=np.floor(t-.3)
sig=np.maximum(.05,np.r_[p.psfFluxErr/p.psfFlux,np.hypot(s.raErr.clip(0,5),s.decErr.clip(0,5))/np.sqrt(2)])
d=pd.concat([p,s]);z=3600*((d.ra.values-175.668889)*np.cos(np.deg2rad(20.337766))+1j*(d.dec.values-20.337766))
t=(t-57000)/365.25
def fit(i,weighted=True):
 w=sig[i]**-2 if weighted else np.ones(len(t[i]))
 x=t[i]-np.average(t[i],weights=w)
 v=np.sum(w*x*z[i])/sum(w*x*x)
 return v,np.average(z[i]-v*t[i],weights=w)
# enumerate every qualifying pair
best={}
for j in range(len(t)):
 ids=np.flatnonzero(t-t[j]>=1)
 v=(z[ids]-z[j])/(t[ids]-t[j])
 for u in v[(abs(v)>.1)&(abs(v)<5)]:
  m=abs(z-z[j]-u*(t-t[j]))<.4
  score=len(set(nights[m]))
  if score<max(best,default=4) or np.ptp(t[m])<1:continue
  if .1<abs(fit(m,False)[0])<5:best[score]=m
m=best[max(best)]
for _ in range(5):
 v,a=fit(m);r=abs(z-a-v*t)
 m=(r<1)&(r/sig<3*max(1,1.4826*np.median((r/sig)[m])))
v,a=fit(m);pm=1000*abs(v);N=np.unique(nights[m])
print(max(best),m.sum(),m[:len(p)].sum(),len(N),np.ptp(t[m]),v*1000,pm,abs(fit(m&(np.arange(len(t))<len(p)))[0])*1000)
rng=np.random.default_rng(831)
ids=[np.flatnonzero(m&(nights==n)) for n in N]
se=np.std([abs(fit(np.concatenate([ids[j] for j in idx]))[0])*1000 for idx in rng.integers(len(N),size=(10000,len(N)))])
g=read('E_target*dr4*').iloc[0]
print('error,z',se,(pm-843.8)/np.hypot(se,.4374),'parallax',g.parallax,g.parallax_error,(g.parallax-12.09)/np.hypot(1.36,g.parallax_error))
print(np.percentile(4.74*rng.normal(pm,se,1000000)/rng.normal(g.parallax,1.36,1000000),[16,50,84]))
h=read('E_ctrlE_f*dr4*').iloc[0]
print(h.phot_g_mean_mag+5*np.log10(h.parallax)-10,SkyCoord(h.ra,h.dec,unit='deg').galactic.b.deg,h.parallax/h.parallax_error,4.74*h.pm/h.parallax)
