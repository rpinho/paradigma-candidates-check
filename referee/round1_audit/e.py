import numpy as np,pandas as pd
from glob import glob
from astropy.coordinates import SkyCoord
def read(pattern):return pd.read_csv(glob('../data/'+pattern+'.csv')[0])
p=read('E/target*ps1').query('psfFlux>5*psfFluxErr and psfFluxErr>0')
s=read('E/target*sdss').query('0<psfMagErr_r<0.25')
d=pd.concat([s,p])
mjd=np.r_[s.mjd+.5,p.obsTime]
night=np.floor(mjd-.3)
err=np.maximum(.05,np.r_[np.hypot(s.raErr,s.decErr)/2**.5,p.psfFluxErr/p.psfFlux])
t=(mjd-51544.5)/365.25
xy=(d[['ra','dec']].values-[175.669,20.338])*[np.cos(np.radians(20.338))*3600,3600]
A=np.c_[np.ones(len(t)),t-17.5]
def fit(i):return np.linalg.lstsq(A[i]/err[i,None],xy[i]/err[i,None],rcond=None)[0]
def norm(a):return np.linalg.norm(a,axis=-1)
best=0
for i,j in zip(*np.where(t[:,None]-t>1)):
 v=(xy[i]-xy[j])/(t[i]-t[j])
 if not .1<norm(v)<5:continue
 h=norm(xy-xy[i]-(t-t[i])[:,None]*v)<.4
 n=len(np.unique(night[h]))
 if n>best and n>=4 and .1<norm(np.linalg.lstsq(A[h],xy[h],rcond=None)[0][1])<5:
  best=n;sel=h
for _ in range(5):
 r=norm(xy-A@fit(sel))
 sel=(r<1)&(r/err<3*max(1,1.4826*np.median(r[sel]/err[sel])))
b=fit(sel);pm=norm(b[1])*1000
print(best,sel.sum(),sel[:len(s)].sum(),t[sel].min()+2000,t[sel].max()+2000,np.ptp(t[sel]),b,pm)
nights=np.unique(night[sel])
rng=np.random.default_rng(191)
boot=np.array([fit(np.repeat(np.flatnonzero(sel),w[np.searchsorted(nights,night[sel])]))[1]*1000 for w in rng.multinomial(len(nights),np.ones(len(nights))/len(nights),5000)])
se=norm(boot).std()
g=read('E_target*dr4').iloc[0]
print(boot.std(0),se,(pm-843.8)/np.hypot(se,.4374),'PS1 alone',norm(fit(sel&(t>9))[1])*1000)
print(g.parallax,g.parallax_error,(g.parallax-12.09)/np.hypot(1.36,g.parallax_error),np.percentile(4.74047*rng.normal(pm,se,1000000)/rng.normal(g.parallax,1.36,1000000),[16,50,84]))
c=read('E_ctrlE_faint*dr4').iloc[0]
print('control',SkyCoord(c.ra,c.dec,unit='deg').galactic.b.deg,c.phot_g_mean_mag+5*np.log10(c.parallax)-10)
