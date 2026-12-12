import requests,concurrent.futures as cf
def query(pair):
 k,c=pair
 for name,url,args in [('sim','https://simbad.harvard.edu/simbad/sim-coo',dict(Coord=c,Radius=5,**{'Radius.unit':'arcsec','output.format':'ASCII'})),('viz','https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',{'-source':'B/vsx/vsx,II/366,I/358/veb,J/MNRAS/508/3877,II/349,J/ApJS/258/16,J/ApJS/249/18','-c':c,'-c.rs':5,'-out.max':10})]:
  try:
   r=requests.get(url,params=args,timeout=30);print(k,r.status_code,r.url,len(r.content));open(k+"us"+name+'.txt','wb').write(r.content)
  except Exception as e: print(e)
with cf.ThreadPoolExecutor(4) as pool:list(pool.map(query,dict(B='110.921898 -36.682117',C='166.677924 -4.170419',E='175.668889 20.337766',E0='175.66793629132712 20.341768833333333').items()))
