#!/bin/bash
cd "$(dirname "$0")/.."
run() { n=$1; shift; .venv/bin/python -I scripts/e_pipeline.py $n "$@" > out/E_$n.log 2>&1
 .venv/bin/python -I -c "
import json; r=json.load(open('out/E_$n.json')); e=r['E1']
print('$n', r['n_detections'], r['track_nights'], round(e['pm'],1), round(e['e_pm'],1), round(e['pmra'],1), round(e['pmdec'],1), 'z',round(e['z'],2), 'span',round(e['span_yr'],2), e['by_survey'], e['pass'], 'E3', round(r['E3']['v16']),round(r['E3']['v50']),round(r['E3']['v84']))"; }
run ctrlE_WD3905 3905335598144227200
run ctrlE_faint4003 4003208934927443584
run targetE_3976098620318789888 3976098620318789888 --claim_pm 843.8 --claim_plx 12.09 --claim_plx_err 1.36
