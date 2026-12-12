exec(open('_referee_audit/c.py').read().split('for name,h')[0])
import json
for file in sorted(glob.glob('out/*ctrl*.json')+glob.glob('out/E_target_run*.json')+glob.glob('out/r0/*json')):
 h=json.load(open(file));print(file)
 if 'B1' in h:
  print(h['tref'],h['B1']['P_best'],h['B1']['power'],h['B2']['pass'],h['B2'].get('flux_fraction'),h['B4']['pass'],[row['z_from_centroid'] for row in h['B4'].get('neighbours',[])],h.get('B3',{}).get('max_abs_dt'),list(h)[-2:])
  print({k:v for k,v in h.items() if 'lc' in k.lower()})
 if 'C2' in h:
  print(h['C1_ztf']['P_best_min'],h.get('C1_gaia',{}).get('P_best_min'),{k:v for k,v in h['C2'].items() if k!='points'},h['C3'])
 if 'E1' in h:print(h['E1']['pm'],h['E1']['e_pm'],h['E2'],h['E3'])
print('Cavalier et al.')
period=.13280937
base=61067.11391+2400000.5
n=round((2461406.54764-base)/period)
print(n,period*1440,(base+n*period-2461406.54764)*1440)
print('O-C wrt literature',((d.jd-base+period/2)%period-period/2).to_numpy()*1440)
ls=LombScargle(g.jd.to_numpy(),g.dm.to_numpy())
from scipy.optimize import minimize_scalar
for period in [191.24548,95.62274,25.081]:
 f0=1440/period
 peak=minimize_scalar(lambda f:-ls.power(f,method='cython'),bounds=(f0-.0009,f0+.0009),method='bounded',options={'xatol':1.e-11})
 print('exact LS',1440/peak.x,-peak.fun)
for file in glob.glob('data/bls_target*gaia.npy'):
 f,s=np.load(file);print('BLS ties',1440/f[s==s.max()])
for period in [191.24548,95.62274,25.081]:
 freq=np.linspace(1440/period-.005,1440/period+.005,10001)
 w=ls.power(freq,method='cython')
 print('dense direct LS',1440/freq[w.argmax()],w.max())
for k in (a.filtercode!='G',a.filtercode=='G'):
 h=a[k&(a.oc.abs()>15)].copy()
 y=h.dm-h.groupby(['filtercode',np.floor(h.oc/p*40)]).dm.transform('median')
 print('masked',len(y),(y==0).sum(),LombScargle(h.jd,y).power(1440/25.081,method='cython'))
for file in glob.glob('out/*targetB*json')+glob.glob('out/r0/*json'):
 h=json.load(open(file));print(file)
 print(h['B1'],h['B2'])
 print({k:v for k,v in h['B4'].items() if k!='per_sector'})
 t=np.array([[r['dt_min_d'],r['err_d']] for r in h['B3']['rows']])
 w=t[:,1]**-2; m=np.average(t[:,0],weights=w)
 print('summary',m,w.sum()**-.5,w@(t[:,0]-m)**2)
for k in (a.filtercode!='G',a.filtercode=='G'):
 h=a[k&(a.oc.abs()>15)].copy()
 print('singletons',sum(h.groupby(['filtercode',np.floor(h.oc/p*40)]).size()==1))
