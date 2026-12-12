import requests,concurrent.futures as cf
def query(pair):
 k,c=pair
 for name,url,args in [('sim','https://simbad.harvard.edu/simbad/sim-coo',dict(Coord=c,Radius=5,**{'Radius.unit':'arcsec','output.format':'ASCII'})),('viz','https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',{'-source':'I/358/vclassre,J/AJ/156/241,J/MNRAS/458/3808','-c':c,'-c.rs':5,'-out.max':10})]:
  if name=="sim":continue
  try:
   r=requests.get(url,params=args,timeout=30);print(k,r.status_code,r.url,len(r.content));open(k+"more"+name+'.txt','wb').write(r.content)
  except Exception as e: print(e)
with cf.ThreadPoolExecutor(4) as pool:list(pool.map(query,dict(B='110.921898 -36.682117',C='166.677924 -4.170419',E='175.668889 20.337766',E0='175.66793629132712 20.341768833333333').items()))
