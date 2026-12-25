import os
"""Render the result table to a chosen PNG path."""
import json, sys
from pathlib import Path
sys.path.insert(0, os.environ.get('TIG_TOOLS', str(Path(__file__).resolve().parent)))  # optional table renderer; override with TIG_TOOLS
from table2png import render_table
s=json.loads((Path(__file__).parent/'full/summary.json').read_text())['clustering']['topic']
rows=[]
for key,label in [('iid','Independent items'),('stratified','50 items per topic'),('clustered','10 topic blocks × 20 items')]:
    v=s['simulation'][key]
    rows.append([label,f"{s['sd_pp'][key]:.2f} points",f"{v['sd_pp']:.2f} points",f"{100*v['coverage']:.1f}%"])
render_table(['200-item test design','Exact SD','Simulated SD','95% interval coverage'],rows,sys.argv[1],title='Same answers, different sampling designs',subtitle='20,000 simulated tests per design; 4,000 saved article predictions',footnote='Coverage: ordinary Wilson interval versus the equal-topic finite-pool target. Topic blocks are deliberately constructed.')
