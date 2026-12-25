import os
import json, sys
from pathlib import Path
sys.path.insert(0, os.environ.get('TIG_TOOLS', str(Path(__file__).resolve().parent)))  # optional table renderer; override with TIG_TOOLS
from table2png import render_table
s=json.loads((Path(__file__).parent/'full/summary.json').read_text())
rows=[]
for arm in s['arms'].values():
    for key,label in [('item_wilson','Item Wilson'),('block_t','Block Student-t')]:
        m=arm['methods'][key]; lo,hi=m['coverage_mc_95ci']
        rows.append([str(arm['questions']),str(arm['blocks']),label,f"{100*m['coverage']:.2f}% ({100*lo:.2f}–{100*hi:.2f})",f"{m['mean_width_pp']:.2f} points"])
render_table(['Questions','Blocks','Interval','Coverage (95% MC interval)','Mean width'],rows,sys.argv[1],title='Count the independent blocks',subtitle='50,000 synthetic tests per size; 20 articles per topic block',footnote='Coverage targets the saved pool’s equal-topic average. MC intervals describe simulation error, not population uncertainty.',width=1100)
