"""Conditional coverage check for intervals over independent topic blocks."""
import os
for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):
    os.environ[key] = '2'
os.environ['TOKENIZERS_PARALLELISM'] = 'false'
import argparse, hashlib, json, resource, time
from pathlib import Path
import numpy as np
import scipy
from scipy.stats import norm, t
p = argparse.ArgumentParser(); p.add_argument('--pilot', action='store_true'); args = p.parse_args()
root = Path(__file__).resolve().parents[1]
out = Path(__file__).resolve().parent / ('pilot' if args.pilot else 'full')
out.mkdir(exist_ok=False)
start = time.monotonic()
source = root / 'results/fresh-disjoint-sets/predictions.jsonl'
rows = [json.loads(line) for line in source.read_text().splitlines()]
assert len(rows) == 4000 and len({r['dataset_index'] for r in rows}) == 4000
assert all(r['correct'] == int(r['label'] == r['prediction']) for r in rows)
ps = np.array([np.mean([r['correct'] for r in rows if r['label']==j]) for j in range(4)])
target = ps.mean(); rng = np.random.default_rng(20261026); B = 200 if args.pilot else 50000
z = norm.ppf(.975)
def wilson(k, n):
    ph = k/n; den = 1+z*z/n
    mid = (ph+z*z/(2*n))/den
    half = z*np.sqrt(ph*(1-ph)/n+z*z/(4*n*n))/den
    return mid-half, mid+half
summary = {'target':float(target), 'source_items':len(rows), 'seed':20261026, 'simulated_tests_per_arm':B, 'arms':{}, 'input_sha256':hashlib.sha256(source.read_bytes()).hexdigest(), 'numpy':np.__version__, 'scipy':scipy.__version__}
for K in (2,5,10):
    block_size = 200 // K
    topics = rng.integers(0,4,size=(B,K)); counts = rng.binomial(block_size,ps[topics])
    means = counts.mean(axis=1)/block_size
    half = t.ppf(.975,K-1)*counts.std(axis=1,ddof=1)/block_size/np.sqrt(K)
    intervals = {'item_wilson':wilson(counts.sum(axis=1),K*block_size), 'block_t':(np.maximum(0,means-half),np.minimum(1,means+half))}
    arm = {'questions':K*block_size,'blocks':K,'block_size':block_size,'score_sd_pp':float(means.std(ddof=1)*100),'methods':{}}
    for name,(lo,hi) in intervals.items():
        covered = (lo<=target)&(target<=hi); ci = wilson(covered.sum(),B)
        decision = 'supported' if ci[0]>=.93 and ci[1]<=.97 else 'unsupported' if ci[1]<.93 or ci[0]>.97 else 'inconclusive'
        arm['methods'][name] = {'coverage':float(covered.mean()),'coverage_mc_95ci':list(map(float,ci)),'mean_width_pp':float(np.mean(hi-lo)*100),'decision':decision}
    np.savez_compressed(out/f'blocks_{K}_raw.npz',topics=topics,correct_counts=counts,**{f'{name}_{side}':v for name,ends in intervals.items() for side,v in zip(('lower','upper'),ends)})
    summary['arms'][str(K)] = arm
summary['seconds'] = time.monotonic()-start
summary['peak_rss_mib'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024
(out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
