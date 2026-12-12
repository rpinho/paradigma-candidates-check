from glob import glob
import numpy as np,pandas as pd
from astropy.timeseries import BoxLeastSquares
from astropy.coordinates import SkyCoord,EarthLocation
from astropy.time import Time
from astropy.utils import iers
iers.conf.auto_download=False
z=pd.read_csv(glob('../data/ztf/target*')[0]).query('catflags==0')
z=z[z.groupby('oid').mag.transform('size')>=5]
u=Time(z.mjd.values+z.exptime.values/172800,format='mjd',location=EarthLocation.from_geodetic(-116.8648,33.3563,1706))
zt=(u.tdb+u.light_travel_time(SkyCoord(166.677924,-4.170419,unit='deg'))).jd
g=pd.read_parquet(glob('../data/epoch/*37886*')[0])
t=np.r_[zt,Time(g.g_obs_time.values+2455197.5,format='jd',scale='tcb').tdb.jd]
b=np.r_[z.filtercode.values,['G']*len(g)]
y=np.r_[z.mag-z.groupby('oid').mag.transform('median'),g.g_mag.astype(float)-np.median(g.g_mag.astype(float))]
oc=((t-2461406.54764)*1440+191.24548/2)%191.24548-191.24548/2
dip=y>.75
for k in np.unique(b):
 m=k==b
 print(k,m.sum(),min(abs(oc[m])),oc[m&dip],np.median(y[m&dip]) if any(m&dip) else None,y[m].max(),np.median(y[m&~dip]))
print('half medians',*[np.median(oc[dip&m]) for m in [t<(min(t)+max(t))/2,t>=(min(t)+max(t))/2]],'rms',np.mean(oc[dip]**2)**.5,Time([min(t[dip]),max(t[dip])],format='jd').jyear)
print('prior',.13280937*1440,(61406.04764-61067.11391-2552*.13280937)*1440)
for k in ['G','zi']:
 a=y[(b==k)&dip]-np.median(y[(b==k)&(abs(oc)>15)])
 print(k,np.median(a),max(a))
x=np.rint((t[dip]-2461406.54764)*1440/191.24548)
print(np.polyfit(x,(t[dip]-2461406.54764)*1440,1))
