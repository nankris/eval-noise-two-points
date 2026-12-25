import os
"""Render all frozen block-count arms."""
import json, sys
from pathlib import Path
sys.path.insert(0, os.environ.get('TIG_TOOLS', str(Path(__file__).resolve().parent)))  # optional table renderer; override with TIG_TOOLS
from table2png import render_table
s=json.loads((Path(__file__).parent/'full/summary.json').read_text())
rows=[]
for a in s['arms'].values():
    b=a['methods']['block_t']; w=a['methods']['item_wilson']; lo,hi=b['coverage_mc_95ci']
    rows.append([str(a['blocks']),str(a['block_size']),f"{100*w['coverage']:.2f}%",f"{100*b['coverage']:.2f}% [{100*lo:.2f}, {100*hi:.2f}]",f"{b['mean_width_pp']:.2f}", 'Pass' if b['decision']=='supported' else 'Fail'])
render_table(['Blocks','Items / block','Item coverage','Block coverage [95% MC CI]','Block width','93–97% rule'],rows,sys.argv[1],title='200 questions: fewer blocks limit the remedy',subtitle='50,000 synthetic tests per design; same saved equal-topic target',footnote='Pass requires the entire coverage CI within 93–97%. Width is in percentage points.',width=1200)
