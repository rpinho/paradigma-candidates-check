import numpy as np,pandas as pd,glob
from astropy.time import Time
from astropy.utils import iers
from astropy.coordinates import SkyCoord, EarthLocation
from astropy.timeseries import BoxLeastSquares,LombScargle
iers.conf.auto_download=False
z=pd.read_csv(glob.glob('data/ztf/target*')[0]).query('catflags==0').copy()
z=z[z.groupby('oid').oid.transform('size')>=5]
print(z.groupby(['filtercode','exptime','oid']).size())
t=Time(z.mjd.values+z.exptime.values/172800,format='mjd',location=EarthLocation.from_geodetic(-116.865,33.356,1712))
z['jd']=(t.tdb+t.light_travel_time(SkyCoord(166.677924,-4.170419,unit='deg'))).jd
z['dm']=z.mag-z.groupby('oid').mag.transform('median')
q=pd.read_parquet(glob.glob('data/epoch/gphot_378*')[0])
g=pd.DataFrame(dict(jd=Time(q.g_obs_time.to_numpy(float)+2455197.5,format='jd',scale='tcb').tdb.jd,dm=q.g_mag.astype(float)-np.median(q.g_mag.astype(float)),filtercode='G'))
a=pd.concat([z,g],ignore_index=True)
p=191.24548
a['oc']=((a.jd-2461406.54764)*1440+p/2)%p-p/2
d=a[a.dm>.75].sort_values('jd')
print(d[['jd','filtercode','dm','oc']].to_string(index=False))
print('halves',d.groupby(d.jd>(a.jd.max()+a.jd.min())/2).oc.median(),'rms',np.sqrt(np.mean(d.oc**2)), 'median',d.oc.median())
print('cycle fit',np.polyfit(np.rint((d.jd-2461406.54764)*1440/p),(d.jd-2461406.54764)*1440,1))
for b,h in a.groupby('filtercode'):
 depth=h.dm[h.dm>.75]-h.dm[h.oc.abs()>15].median()
 print(b,h.oc.abs().min(),depth.median(),depth.max())
for name,h in [('i',z[z.filtercode=='zi']),('Z',z),('G',g),('all',a)]:
 x=h.jd.to_numpy(); y=-h.dm.to_numpy()
 obj=BoxLeastSquares(x,y)
 f=np.linspace(1,20,int(19*np.ptp(x)*80))
 r=obj.power(1/f,np.array([5,8,12,16])/1440,objective='snr').power
 print(name,len(x),np.ptp(x),'max period range',1440/f[r==r.max()].max(),1440/f[r==r.max()].min(),r.max())
 for u in [p,p/2]:
  m=abs(1440/f-u)<.005
  print('local',u,r[m].max())
 ls=LombScargle(x,y)
 freq=np.linspace(.5,120,2000000)
 print('LS',1440/freq[ls.power(freq).argmax()])
