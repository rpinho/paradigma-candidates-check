exec(open('c.py').read().split("for b in [z,g,a]")[0])
from astropy.timeseries import LombScargle
for sample in (z,g,a):
 f,w=LombScargle(sample.jd,-sample.d).autopower(minimum_frequency=1,maximum_frequency=20,samples_per_peak=12)
 print('LS',len(sample),1440/f[w.argmax()],w.max())
for b in (z,g):
 k=a[a.jd.isin(b.jd)]
 print('split',k[k.d>.75].groupby(k.jd<np.mean([k.jd.min(),k.jd.max()])).oc.median())
 h=k[k.oc.abs()>15]
 print('singletons',sum(h.groupby(['filtercode',np.floor(h.oc/191.24548*40)]).size()==1))
import json
for l in json.load(open(glob('../flywheel*/990*')[0]))['content'].splitlines():
 if 'amplitude' in l:print(l[:260])
