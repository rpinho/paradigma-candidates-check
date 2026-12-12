"""Gaia DR4 epoch photometry for single sources from the public bulk parquet store, by HTTP range reads
(footer -> source_id row-group stats -> one row group). Usage: python -I gaia_bulk_ep.py SOURCE_ID [...]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from lib import D
import fsspec, pyarrow.parquet as pq, pandas as pd
BASE = "https://cdn.gea.esac.esa.int/Gaia/gdr4/Photometry/EpochPhotometry/"
files = [l.split("\t")[0][2:] for l in open(f"{D}/bulk/ep_sizes.txt")]
fs = fsspec.filesystem("http", block_size=2**20)

def region(sid):
    h = sid >> 35; base = h >> 24
    return "%X" % base + "".join(str((h >> (2 * (11 - i))) & 3) for i in range(12))

def fetch(sid):
    out = f"{D}/epoch/gphot_{sid}.parquet"
    if os.path.exists(out):
        return pd.read_parquet(out)
    r = region(sid)
    cand = [f for f in files if r.startswith(f.split("/")[1].split("=")[1])]
    for f in cand:
        pf = pq.ParquetFile(fs.open(BASE + f))
        md = pf.metadata
        icol = pf.schema_arrow.get_field_index("source_id")
        for g in range(md.num_row_groups):
            st = md.row_group(g).column(icol).statistics
            if st is not None and st.min <= sid <= st.max:
                t = pf.read_row_group(g).to_pandas()
                t = t[t.source_id == sid]
                if len(t):
                    os.makedirs(os.path.dirname(out), exist_ok=True)
                    t.to_parquet(out); print(sid, "found in", f, "rg", g, len(t)); return t
        # quick skip: file-level range
        mins = [md.row_group(g).column(icol).statistics.min for g in range(md.num_row_groups)]
        if sid < min(mins):
            break
    print(sid, "NOT FOUND"); return None

if __name__ == "__main__":
    for s in sys.argv[1:]:
        t = fetch(int(s))
        if t is not None:
            print(t.columns.tolist()); print(t.iloc[0].to_dict() if len(t) else "")
