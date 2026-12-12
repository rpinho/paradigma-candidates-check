from depth import *
from astropy.timeseries import LombScargle
for x in [(110.540185,-32.362925),(113.446056,-43.118102)]:
 print('separation',SkyCoord(*x,unit='deg').separation(SkyCoord(110.921898,-36.682117,unit='deg')).deg)
print('sample fit',np.polyfit(np.rint((t[dip]-2461406.54764)*1440/191.24548),(t[dip]-2461406.54764)*1440,1)[0])
for group in [b!='G',b=='G']:
 m=group&(abs(oc)>15)
 phase=((t[m]-2461406.54764)*1440/191.24548)%1
 frame=pd.DataFrame(dict(b=b[m],v=y[m],i=np.floor(40*phase)))
 bins=frame.groupby(['b','i']).v
 a=(frame.v-bins.transform('median')).values
 print('N,singletons,exact residual power',len(a),sum(bins.size()==1),LombScargle(t[m],a).power(1440/25.081))
for period in (25.081,191.24548):
 f=1440/period+np.linspace(-.003,.003,6001)
 p=LombScargle(t[b=='G'],y[b=='G']).power(f,method='cython')
 print('raw Gaia',1440/f[p.argmax()],max(p))
