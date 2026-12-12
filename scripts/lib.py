"""Shared helpers: ESA Gaia TAP (DR4), DataLink, ZTF IRSA, caching under data/."""
import io, os, time, hashlib, requests, numpy as np, pandas as pd
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = f"{W}/data"; OUT = f"{W}/out"
os.makedirs(D, exist_ok=True); os.makedirs(OUT, exist_ok=True)
TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
DL = "https://gea.esac.esa.int/data-server/data"
UA = {"User-Agent": "independent-check/0.1"}

def _cache(name):
    return f"{D}/{name}"

def esa_tap(q, name, timeout=300):
    p = _cache(name + ".csv")
    if os.path.exists(p) and os.path.getsize(p) > 0:
        return pd.read_csv(p)
    for a in range(4):
        try:
            r = requests.post(TAP, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=timeout, headers=UA)
            if r.status_code == 200:
                open(p, "wb").write(r.content); return pd.read_csv(p)
            print("TAP", r.status_code, r.text[:400])
        except Exception as e:
            print("TAP err", e)
        time.sleep(5 * (a + 1))
    raise RuntimeError("TAP failed " + name)

def datalink(sid, rt, pre, release="Gaia DR4"):
    p = _cache(f"epoch/{pre}_{sid}.csv"); os.makedirs(os.path.dirname(p), exist_ok=True)
    if os.path.exists(p) and os.path.getsize(p) > 100:
        return pd.read_csv(p)
    for a in range(5):
        try:
            r = requests.get(DL, params={"RETRIEVAL_TYPE": rt, "ID": f"{release} {sid}", "FORMAT": "csv"}, timeout=300, headers=UA)
            if r.status_code == 200 and len(r.content) > 100:
                open(p, "wb").write(r.content); return pd.read_csv(p)
            print("DL", r.status_code, r.content[:300])
            if r.status_code in (404,):
                return None
        except Exception as e:
            print("DL err", e)
        time.sleep(8 * (a + 1))
    return None

def ztf_lc(ra, dec, name, rad=0.0003):
    p = _cache(f"ztf/{name}.csv"); os.makedirs(os.path.dirname(p), exist_ok=True)
    if not (os.path.exists(p) and os.path.getsize(p) > 0):
        url = f"https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20{ra}%20{dec}%20{rad}&FORMAT=csv"
        for a in range(4):
            try:
                r = requests.get(url, timeout=300, headers=UA)
                if r.status_code == 200:
                    open(p, "wb").write(r.content); break
                print("ZTF", r.status_code)
            except Exception as e:
                print("ZTF err", e)
            time.sleep(5 * (a + 1))
    return pd.read_csv(p)

def bjd_tdb(mjd_utc, ra, dec, site="palomar"):
    from astropy.time import Time
    from astropy.coordinates import SkyCoord, EarthLocation
    import astropy.units as u
    loc = EarthLocation.of_site(site) if isinstance(site, str) else site
    t = Time(mjd_utc, format="mjd", scale="utc", location=loc)
    c = SkyCoord(ra * u.deg, dec * u.deg)
    return (t.tdb + t.light_travel_time(c, kind="barycentric")).jd
