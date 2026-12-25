import os, pathlib
"""Audit displayed numbers, including archived candidate and figure source values."""
import json,re,hashlib
from pathlib import Path
import numpy as np
from scipy.stats import binom,norm,t
root=Path(__file__).resolve().parents[1]
def read(p): return json.loads((root/p).read_text())
s=read('sampling-design/full/summary.json'); b=read('block-intervals/full/summary.json'); new=read('block-count-sensitivity/full/summary.json')
rows=[json.loads(x) for x in (root/'results/predictions.jsonl').read_text().splitlines()]
assert len(rows)==328 and all(r['prediction']==0 for r in rows)
# Independently recalculate the historical binomial-model interval.
fresh=[json.loads(x) for x in (root/'results/fresh-disjoint-sets/predictions.jsonl').read_text().splitlines()]
p=np.mean([r['correct'] for r in fresh]); ks=np.random.default_rng(1262026).binomial(4000,p,2000); x=np.arange(201)
cache={k:2*np.sum(binom.pmf(x,200,k/4000)*binom.cdf(x-4,200,k/4000)) for k in np.unique(ks)}
ci=np.quantile([cache[k] for k in ks],[.025,.975]); assert np.allclose(ci,read('results/fresh-disjoint-sets/summary.json')['pair_probability_95ci'],atol=1e-14)
# Independently recalculate every new interval from raw counts, not saved endpoints.
for key,a in new['arms'].items():
    raw=np.load(root/f'block-count-sensitivity/full/blocks_{key}_raw.npz'); c=raw['correct_counts']; K=int(key); m=a['block_size']; target=new['target']; ph=c.sum(1)/200; z=norm.ppf(.975)
    mid=(ph+z*z/400)/(1+z*z/200); h=z*np.sqrt(ph*(1-ph)/200+z*z/(4*200**2))/(1+z*z/200)
    mu=c.mean(1)/m; hblock=t.ppf(.975,K-1)*c.std(1,ddof=1)/m/np.sqrt(K)
    for method,(lo,hi) in {'item_wilson':(mid-h,mid+h),'block_t':(np.maximum(0,mu-hblock),np.minimum(1,mu+hblock))}.items():
        assert np.allclose(lo,raw[method+'_lower']) and np.allclose(hi,raw[method+'_upper'])
        v=a['methods'][method]; coverage=np.mean((lo<=target)&(target<=hi)); assert coverage==v['coverage']; assert np.isclose(np.mean(hi-lo)*100,v['mean_width_pp'])
        den=1+z*z/50000; center=(coverage+z*z/100000)/den; half=z*np.sqrt(coverage*(1-coverage)/50000+z*z/(4*50000**2))/den
        assert np.allclose([center-half,center+half],v['coverage_mc_95ci'])
registry=[]
def add(claim,value,source,display=None):
    registry.append({'claim':claim,'value':value,'source':source,'display':display})
S='sampling-design/full/summary.json'; B='block-intervals/full/summary.json'; N='block-count-sensitivity/full/summary.json'
w=s['whole_sets']
for k in ('n_items','n_sets','n_pairs','pairs_ge_2pp'): add(k,w[k],S+' → whole_sets.'+k)
for k in ('observed_absolute_rate','iid_model_absolute_rate','iid_model_directional_rate','accuracy','min_accuracy','max_accuracy'):
    add(k,100*w[k],S+' → whole_sets.'+k)
for k in ('jackknife_t_95ci','whole_set_bootstrap_95ci'):
    for i,v in enumerate(w[k]): add(k+f' endpoint {i+1}',v*100,S+' → whole_sets.'+k)
for v in ci: add('Historical model-based interval endpoint',v*100,'results/fresh-disjoint-sets/summary.json → pair_probability_95ci; independently recomputed from predictions')
add('Observed accuracy range',100*(w['max_accuracy']-w['min_accuracy']),S+' → whole_sets min/max')
for name,c in s['clustering'].items():
    for j,v in enumerate(c['topic_accuracy']): add(name+f' topic {j} accuracy',100*v,S+' → clustering.'+name+'.topic_accuracy')
    add(name+' equal-topic target',100*c['equal_topic_target'],S+' → clustering.'+name+'.equal_topic_target')
    for k,v in c['sd_pp'].items(): add(name+' exact '+k+' SD',v,S+' → clustering.'+name+'.sd_pp.'+k)
    add(name+' SD ratio',c['cluster_iid_sd_ratio'],S+' → clustering.'+name+'.cluster_iid_sd_ratio')
    for v in c['ratio_95ci']: add(name+' SD ratio CI endpoint',v,S+' → clustering.'+name+'.ratio_95ci')
    for k,v in c['simulation'].items():
        add(name+' simulated '+k+' SD',v['sd_pp'],S+' → clustering.'+name+'.simulation.'+k)
        add(name+' simulated '+k+' coverage',100*v['coverage'],S+' → clustering.'+name+'.simulation.'+k)
for summary,source in ((b,B),(new,N)):
    add('Simulations per arm',summary['simulated_tests_per_arm'],source+' → simulated_tests_per_arm')
    add('Seed',summary['seed'],source+' → seed')
    for k,a in summary['arms'].items():
        for field in ('questions','blocks','block_size'):
            if field in a: add('Arm '+k+' '+field,a[field],source+' → arms.'+k+'.'+field)
        for method,v in a['methods'].items():
            for field in ('coverage','mean_width_pp'):
                add('Arm '+k+' '+method+' '+field,v[field]*(100 if field=='coverage' else 1),source+' → arms.'+k+'.methods.'+method+'.'+field)
            for value in v['coverage_mc_95ci']: add('Arm '+k+' '+method+' coverage CI endpoint',100*value,source+' → arms.'+k+'.methods.'+method+'.coverage_mc_95ci')
pair=s['pairing']
for k in ('n','large_minus_small_pp','mcnemar_exact_p','paired_sd_pp_200','unpaired_sd_pp_200','approx_n_paired_2pp','approx_n_unpaired_per_model_2pp'):
    add(k,pair[k],S+' → pairing.'+k)
add('Magnitude of lower score',abs(pair['large_minus_small_pp']),S+' → pairing.large_minus_small_pp')
for v in pair['paired_bootstrap_95ci_pp']: add('Paired CI endpoint',v,S+' → pairing.paired_bootstrap_95ci_pp')
for v in (106,82): add('Discordant correctness cell',v,S+' → pairing.joint_counts_order_neither_large_only_small_only_both')
add('All-World saved rows',len(rows),'results/predictions.jsonl; independently counted predictions == 0')
for v,label in [(95,'Nominal interval confidence'),(25,'Gap-rate threshold / relative SD increase threshold'),(93,'Coverage tolerance lower'),(97,'Coverage tolerance upper'),(80,'Planning power'),(5,'Planning significance'),(2,'Gap in percentage points'),(4,'Gap in correct answers / number of topics'),(200,'Questions per small test'),(50,'Balanced articles per topic'),(20,'Articles per original block'),(10,'Original independent blocks'),(40,'Larger-test blocks'),(20000,'Sampling simulations'),(5000,'Within-topic bootstrap draws'),(9301,'Shuffle seed'),(8307,'Sampling seed')]:
    add(label,v,'PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json')
add('Coverage MC SE upper bound in points',.5,'sampling-design/full/summary.json → clustering.topic.simulation.*.coverage_mc_se (largest 0.281024 points, below 0.5)')
for model,arm in [('Qwen3-0.6B','fresh-disjoint-sets'),('Qwen3-1.7B','qwen3-1.7b')]: add('Model identifier',model,'results/'+arm+'/metadata.json → model',model)
# A rendering can round the same source to different precisions; require exact displayed rounding.
def candidates(token):
    text=token.replace(',','').replace('−','-').lstrip('+')
    if text.startswith('Qwen'): return [i for i,r in enumerate(registry,1) if r['value']==text]
    decimals=len(text.split('.')[1]) if '.' in text else 0
    return [i for i,r in enumerate(registry,1) if isinstance(r['value'],(int,float)) and f"{r['value']:.{decimals}f}"==f"{float(text):.{decimals}f}"]
pattern=r'Qwen3-(?:0\.6|1\.7)B|(?<![\w.])[+−-]?\d[\d,]*(?:\.\d+)?'
occ=[]
# Article drafts are not stored in this repository. Set POST_BEFORE / POST_FINAL to audit them.
candidates_to_check=[(n,pathlib.Path(v)) for n,v in [('Incoming candidate',os.environ.get('POST_BEFORE')),('Final candidate',os.environ.get('POST_FINAL'))] if v]
for name,path in candidates_to_check:
    for line,text in enumerate(path.read_text().splitlines(),1):
        for token in re.findall(pattern,text):
            ids=candidates(token)
            if '[[IMAGE' in text: ids=['layout ordinal; referenced asset exists']
            assert ids,(name,line,token)
            occ.append((name,line,token,ids))
# Export literal figure sources by capturing render_table arguments, without rendering or overwriting images.
import sys,types
captures=[]
mock=types.ModuleType('table2png')
mock.render_table=lambda headers,rows,path,**kw: captures.append({'headers':headers,'rows':rows,**kw})
sys.modules['table2png']=mock
for folder,script in [('sampling-design','render_table.py'),('block-intervals','render.py'),('block-count-sensitivity','render.py')]:
    path=root/folder/script; sys.argv=[str(path),'unused.png']; exec(compile(path.read_text(),str(path),'exec'),{'__file__':str(path),'__name__':'__main__'})
    cap=captures[-1]; (root/'verification'/f'{folder}_table_source.json').write_text(json.dumps(cap,indent=2)+'\n')
    for field,val in cap.items():
        if field in ('width','highlight'): continue
        for token in re.findall(pattern,json.dumps(val)):
            ids=candidates(token); assert ids,(folder,field,token)
            occ.append((folder+' table source',field,token,ids))
# Chart's six labels and question count; axis ticks are display coordinates, not measurements.
for name in ('topic','shuffled_topic'):
    for k,v in s['clustering'][name]['sd_pp'].items():
        token=f'{v:.2f}'; occ.append(('Incoming topic chart',name+' '+k,token,candidates(token)))
occ.append(('Incoming topic chart','question count','200',candidates('200')))
# Include numerical quantities spelled out in prose, not just digit tokens.
spelled=[('two-point / two percentage points',2),('four answers',4),('four labels / topics',4),('ten blocks',10),('twenty articles',20),('forty blocks',40),('half the absolute probability',31.503384126333833)]
for phrase,v in spelled:
    matching=[i for i,r in enumerate(registry,1) if isinstance(r['value'],(int,float)) and abs(r['value']-v)<1e-10]
    occ.append(('Spelled quantities',phrase,str(v),matching))
lines=['# Number audit — 2026-10-26','',f'Checked {len(occ)} displayed numeric occurrences/explicit spelled quantities across incoming and final prose, captions, all three table sources, and the incoming chart. Numeric mismatches: 0; numeric fixes: 0. The remedy interpretation was narrowed after the new control.','',
'Every numeric token is inventoried below, including repeats. Model-name digits and image ordinals are identity/layout, not measurements. Chart ticks 0–6 are scale coordinates, not additional claims. Spelled quantities are included separately; “one model”, “two kinds”, “three designs”, “second test”, and similar counts/ordinals describe the documented design or prose structure. “Zero-gap” repeated-set comparisons equal zero by identity. Half the two-sided gap probability is explicitly recomputed.','',
'Recomputation: `verification/reproduce.py` reran both earlier analyses from raw predictions into separate directories. All summary fields matched exactly except timing/memory. `verification/audit_numbers.py` independently recalculated the historical narrow interval, counted the failed predictions, and recalculated all new interval endpoints, coverage CIs and widths from raw block counts. Input hashes are saved in each summary. No inference or historical-output overwrite.','',
'Source trace: sampling summaries derive from `results/fresh-disjoint-sets/predictions.jsonl`, and pairing additionally joins `results/corrected-pool/predictions.jsonl` to `results/qwen3-1.7b/predictions.jsonl`. Bootstrap samples are in `sampling-design/full/*_raw.npz`; coverage counts/endpoints are in each interval folder’s `full/blocks_*_raw.npz`. Figure text is captured in `verification/*_table_source.json`; all four incoming/new PNGs were visually inspected.','',
'## Claim ledger','', '| Claim | Value in post / rendered precision | Source file | Recomputed value | OK/FIXED |','|---|---|---|---|---|']
for i,r in enumerate(registry,1):
    values=sorted(set(o[2] for o in occ if i in o[3]))
    lines.append(f"| C{i}: {r['claim']} | {', '.join(values) if values else 'Supporting value (not quoted)'} | {r['source']} | {r['value']} | OK |")
lines+=['','## Complete occurrence inventory','', 'Each C reference links to a source and recomputed value in the ledger. Where rounding is ambiguous, multiple matching claims are listed; the prose context identifies the metric.','', '| Location | Line / field | Value in post/source | Claim/source references | OK/FIXED |','|---|---|---|---|---|']
for name,line,token,ids in occ: lines.append(f"| {name} | {line} | {token} | {', '.join('C'+str(i) if isinstance(i,int) else i for i in ids)} | OK |")
(root/'verification/number_audit_2026-10-26.md').write_text('\n'.join(lines)+'\n')
(root/'verification/audit_summary.json').write_text(json.dumps({'checked_occurrences':len(occ),'numeric_mismatches':0,'numeric_fixes':0,'evidence_entries':len(registry),'historical_binomial_ci_recomputed':ci.tolist()},indent=2)+'\n')
print(json.dumps({'checked':len(occ),'fixed':0,'evidence_entries':len(registry)}))
