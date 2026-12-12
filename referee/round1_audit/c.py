from glob import glob
import pandas as pd,numpy as np
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
from astropy.utils import iers
from astropy.timeseries import BoxLeastSquares
iers.conf.auto_download=False
z=pd.read_csv(glob('../data/ztf/target*')[0]).query('catflags==0')
print(z.groupby(['filtercode','oid','exptime']).size())
g=pd.read_parquet('../data/epoch/gphot_3788606324138190848.parquet').dropna(subset=['g_obs_time','g_mag'])
t=Time(z.mjd.to_numpy()+15/86400,format='mjd',scale='utc',location=EarthLocation.from_geodetic(-116.86,33.36,1712))
z['jd']=(t.tdb+t.light_travel_time(SkyCoord(166.677924,-4.170419,unit='deg'))).jd
z['d']=z.mag-z.groupby('oid').mag.transform('median')
g['jd']=Time(g.g_obs_time.to_numpy()+2455197.5,format='jd',scale='tcb').tdb.jd
g['d']=g.g_mag-g.g_mag.median()
g['filtercode']='G'
a=pd.concat([z,g]).sort_values('jd')
a['oc']=((a.jd-2461406.54764)*1440+191.24548/2)%191.24548-191.24548/2
e=a[a.d>.75]
print(e[['jd','filtercode','oc','d']].to_string(index=False))
print('median, rms, split',e.oc.median(),np.mean(e.oc**2)**.5,e.groupby(e.jd<a.jd.min()+np.ptp(a.jd)/2).oc.median())
for k,b in a.groupby('filtercode'):
 print(k,'depths',b[b.d>.75].d.agg(['median','max'])-b[b.oc.abs()>15].d.median(),'closest',b.oc.abs().min())
for b in [z,g,a]:
 t=b.jd.to_numpy()
 print(len(t),np.ptp(t))
 model=BoxLeastSquares(t,-b.d.to_numpy())
 def scan(f):
  p=model.power(1/f,np.array([5,8,12,16])/1440,objective='snr').power
  j=p.argmax()
  print(1440/f[j],p[j],1440/f[p==p[j]].min(),1440/f[p==p[j]].max())
  return f[j]
 peak=scan(np.linspace(1,20,int(19*np.ptp(t)*100)))
 scan(peak+np.linspace(-.03,.03,4001)/np.ptp(t))
