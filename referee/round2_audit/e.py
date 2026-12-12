import numpy as np,pandas as pd,glob
from astropy.coordinates import SkyCoord
rng=np.random.default_rng(9943)
for file in sorted(glob.glob('data/E/*ps1.csv')):
 print(file)
 name=file.split('/')[-1][:-8]
 gaia=pd.read_csv('data/E_'+name+'_dr4.csv').iloc[0]
 p=pd.read_csv(file).query('psfFluxErr>0 and psfFlux>5*psfFluxErr').copy()
 s=pd.read_csv(file.replace('ps1','sdss')).query('0<psfMagErr_r<0.25').copy()
 t=(np.r_[p.obsTime,s.mjd+.5]-51544.5)/365.25-17.5
 nights=np.r_[np.floor(p.obsTime-.3),s.mjd]
 sig=np.maximum(.05,np.r_[p.psfFluxErr/p.psfFlux,np.hypot(s.raErr.clip(0,5),s.decErr.clip(0,5))/np.sqrt(2)])
 sky=pd.concat([p,s])[['ra','dec']].to_numpy()
 pos=(sky-[gaia.ra,gaia.dec])*[np.cos(np.deg2rad(gaia.dec)),1]*3600
 X=np.c_[np.ones(len(t)),t]
 def fit(k,weighted=True):
  w=1/sig[k,None] if weighted else 1
  return np.linalg.lstsq(X[k]*w,pos[k]*w,rcond=None)[0]
 def norm(x):return np.linalg.norm(x,axis=-1)
 i,j=np.where(t[:,None]-t>1)
 vel=(pos[i]-pos[j])/(t[i]-t[j])[:,None]
 best=0; raw=0
 for a,v in zip(i,vel):
  if not .1<norm(v)<5:continue
  ok=norm(pos-pos[a]-(t-t[a])[:,None]*v)<.4
  count=len(set(nights[ok]))
  if count>raw:
   raw=count; speed=norm(fit(ok,False)[1])
  if count>best and ok.sum()>=4 and .1<norm(fit(ok,False)[1])<5:
   best=count; use=ok
 print('raw seed nights/speed',raw,speed,'guarded nights',best)
 for _ in range(5):
  dist=norm(pos-X@fit(use))
  use=(dist<1)&(dist/sig<3*max(1,1.4826*np.median((dist/sig)[use])))
 intercept,mu=fit(use)*1000
 keys=np.unique(nights[use])
 groups=[np.where(use&(nights==k))[0] for k in keys]
 boots=np.array([fit(np.concatenate([groups[k] for k in sample]))[1]*1000 for sample in rng.integers(len(keys),size=(5000,len(keys)))])
 print('N PS1 SDSS nights,epochs,span',sum(use[:len(p)]),sum(use[len(p):]),len(keys),t[use].min()+2017.5,t[use].max()+2017.5,np.ptp(t[use]))
 print('intercept,mu,total,bootstrap errors',intercept,mu,norm(mu),boots.std(0),norm(boots).std())
 print('plx,err,gaia pm,b,MG',gaia.parallax,gaia.parallax_error,gaia.pm,SkyCoord(gaia.ra,gaia.dec,unit='deg').galactic.b.deg,gaia.phot_g_mean_mag+5*np.log10(gaia.parallax)-10)
 if name.startswith('target'):
  print('PS1 alone',norm(fit(use&(np.arange(len(t))<len(p)))[1])*1000)
  print('v',4.74*norm(mu)/gaia.parallax,np.percentile(4.74*rng.normal(norm(mu),norm(boots).std(),1000000)/rng.normal(gaia.parallax,1.36,1000000),[16,50,84]))
