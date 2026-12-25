"""Frozen saved-prediction experiments; no inference and no historical output edits."""
import os
for k in ['OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS']: os.environ[k]='2'
os.environ['TOKENIZERS_PARALLELISM']='false'
import argparse, hashlib, json, time, platform
from pathlib import Path
import numpy as np
import scipy
from scipy.stats import t, norm, binom, binomtest
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
start=time.monotonic()
root=Path(__file__).resolve().parents[1]
pilot=argparse.ArgumentParser(); pilot.add_argument('--pilot',action='store_true'); args=pilot.parse_args()
out=root/'sampling-design'/('pilot' if args.pilot else 'full'); out.mkdir(exist_ok=True)
B=100 if args.pilot else 20000; C=100 if args.pilot else 5000
rng=np.random.default_rng(8307); hashes={}
def read(arm):
    p=root/'results'/arm/'predictions.jsonl'; hashes[str(p.relative_to(root))]=hashlib.sha256(p.read_bytes()).hexdigest()
    rows=[json.loads(l) for l in p.read_text().splitlines()]
    assert len({r['dataset_index'] for r in rows})==len(rows)
    assert all(r['correct']==int(r['label']==r['prediction']) for r in rows)
    return sorted(rows,key=lambda r:r['pool_index'])
def ci(x): return np.quantile(x,[.025,.975]).tolist()
def decision(bounds,threshold): return 'supported' if bounds[0]>=threshold else 'unsupported' if bounds[1]<threshold else 'inconclusive'
fresh=read('fresh-disjoint-sets'); assert len(fresh)==4000
c=np.array([r['correct'] for r in fresh]); labels=np.array([r['label'] for r in fresh]); cnt=c.reshape(20,200).sum(axis=1)
def pair_rate(x):
    i,j=np.triu_indices(len(x),1)
    return np.mean(np.abs(x[i]-x[j])>=4)
rate=pair_rate(cnt); leave=np.array([pair_rate(np.delete(cnt,i)) for i in range(20)])
se=np.sqrt(19/20*np.sum((leave-leave.mean())**2)); jci=np.clip(rate+np.array([-1,1])*t.ppf(.975,19)*se,0,1)
boot=np.array([pair_rate(cnt[rng.integers(0,20,20)]) for _ in range(B)])
p=c.mean(); x=np.arange(201); prob=2*np.sum(binom.pmf(x,200,p)*binom.cdf(x-4,200,p))
np.savez_compressed(out/'whole_set_raw.npz',counts=cnt,leave_one_out=leave,bootstrap_rates=boot)
summary={'whole_sets':{'n_items':4000,'n_sets':20,'n_pairs':190,'pairs_ge_2pp':int(round(rate*190)),'observed_absolute_rate':rate,'jackknife_se':se,'jackknife_t_95ci':jci.tolist(),'whole_set_bootstrap_95ci':ci(boot),'bootstrap_mean':boot.mean(),'decision':decision(jci,.25),'iid_model_absolute_rate':prob,'iid_model_directional_rate':prob/2,'accuracy':p,'observed_sd_pp':cnt.std(ddof=1)/2,'iid_sd_pp':100*np.sqrt(p*(1-p)/200),'min_accuracy':cnt.min()/200,'max_accuracy':cnt.max()/200}}
def design_stats(ps):
    within=np.mean(ps*(1-ps),axis=-1); between=np.var(ps,axis=-1)
    iid=(within+between)/200; strat=within/200; cluster=within/200+between/10
    return iid,strat,cluster
cluster={}
for name,labs in [('topic',labels),('shuffled_topic',np.random.default_rng(9301).permutation(labels))]:
    ns=np.bincount(labs,minlength=4); ks=np.array([c[labs==i].sum() for i in range(4)]); ps=ks/ns
    iv,sv,cv=design_stats(ps); bps=rng.binomial(ns,ps,size=(C,4))/ns; bi,bs,bc=design_stats(bps); ratios=np.sqrt(bc/bi)
    z=norm.ppf(.975); target=ps.mean(); sims={}; arrays={'bootstrap_ratios':ratios,'bootstrap_topic_accuracy':bps}
    for design in ['iid','stratified','clustered']:
        if design=='iid': counts=rng.binomial(200,target,size=B)
        elif design=='stratified': counts=rng.binomial(50,ps,size=(B,4)).sum(axis=1)
        else:
            topics=rng.integers(0,4,(B,10)); counts=rng.binomial(20,ps[topics]).sum(axis=1); arrays['cluster_topic_draws']=topics
        ph=counts/200; center=(ph+z*z/400)/(1+z*z/200); half=z*np.sqrt(ph*(1-ph)/200+z*z/(4*200**2))/(1+z*z/200)
        gaps=np.abs(counts[:B//2]-counts[B//2:])>=4
        cover=(center-half<=target)&(target<=center+half)
        sims[design]={'sd_pp':counts.std(ddof=1)/2,'absolute_gap_rate':gaps.mean(),'coverage':cover.mean(),'coverage_mc_se':np.sqrt(cover.mean()*(1-cover.mean())/B)}
        arrays[design+'_correct_counts']=counts
    np.savez_compressed(out/(name+'_raw.npz'),**arrays)
    cluster[name]={'topic_counts':ns.tolist(),'topic_correct':ks.tolist(),'topic_accuracy':ps.tolist(),'equal_topic_target':target,'sd_pp':{'iid':100*np.sqrt(iv),'stratified':100*np.sqrt(sv),'clustered':100*np.sqrt(cv)},'cluster_iid_sd_ratio':np.sqrt(cv/iv),'ratio_95ci':ci(ratios),'decision':decision(ci(ratios),1.25),'simulation':sims}
summary['clustering']=cluster
A=read('corrected-pool'); BB=read('qwen3-1.7b'); amap={r['dataset_index']:r for r in A}; bmap={r['dataset_index']:r for r in BB}; assert amap.keys()==bmap.keys(); assert not set(amap)&{r['dataset_index'] for r in fresh}
assert all(amap[i]['label']==bmap[i]['label'] for i in amap)
a=np.array([amap[i]['correct'] for i in sorted(amap)]); b=np.array([bmap[i]['correct'] for i in sorted(amap)])
cell=np.bincount(a*2+b,minlength=4); q=cell/1000
raw=rng.multinomial(1000,q,size=B); diffs=(raw[:,1]-raw[:,2])/10
paired=rng.multinomial(200,q,size=B); pd=(paired[:,1]-paired[:,2])/2
ua=rng.binomial(200,a.mean(),size=B); ub=rng.binomial(200,b.mean(),size=B); ud=(ub-ua)/2
np.savez_compressed(out/'paired_raw.npz',bootstrap_joint_counts=raw,paired_joint_counts=paired,unpaired_small_correct=ua,unpaired_large_correct=ub)
delta=(b-a).mean(); discord=np.mean(a!=b); vp=discord-delta**2; vu=a.mean()*(1-a.mean())+b.mean()*(1-b.mean()); z=norm.ppf(.975)+norm.ppf(.8)
summary['pairing']={'n':1000,'joint_counts_order_neither_large_only_small_only_both':cell.tolist(),'small_accuracy':a.mean(),'large_accuracy':b.mean(),'large_minus_small_pp':delta*100,'paired_bootstrap_95ci_pp':ci(diffs),'mcnemar_exact_p':binomtest(int(cell[1]),int(cell[1]+cell[2]),.5).pvalue,'correctness_discordance':discord,'paired_sd_pp_200':100*np.sqrt(vp/200),'unpaired_sd_pp_200':100*np.sqrt(vu/200),'sd_ratio':np.sqrt(vp/vu),'pairing_helps':bool(vp<vu),'simulation_paired_sd_pp':pd.std(ddof=1),'simulation_unpaired_sd_pp':ud.std(ddof=1),'approx_n_paired_2pp':int(np.ceil(z*z*discord/.02**2)),'approx_n_unpaired_per_model_2pp':int(np.ceil(z*z*2*((a.mean()+b.mean())/2)*(1-(a.mean()+b.mean())/2)/.02**2))}
summary['provenance']={'input_sha256':hashes,'seed':8307,'shuffled_topic_seed':9301,'bootstrap_and_simulation_draws':B,'topic_bootstrap_draws':C,'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'matplotlib':matplotlib.__version__,'seconds':time.monotonic()-start}
(out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
if not args.pilot:
    plt.rcParams.update({'font.size':11})
    fig,axs=plt.subplots(1,2,figsize=(10,4.5))
    for ax,name,title in zip(axs,['topic','shuffled_topic'],['Actual topic labels','Shuffled topic labels']):
        v=cluster[name]; vals=list(v['sd_pp'].values()); ax.bar(['IID','Balanced','Topic blocks'],vals,color=['#3478a0','#31997b','#ce7040']); ax.set_title(title); ax.set_ylim(0,6); ax.set_ylabel('SD of a 200-item score (points)')
        for i,y in enumerate(vals): ax.text(i,y+.12,f'{y:.2f}',ha='center')
    fig.suptitle('Same saved answers; different ways to sample the questions'); fig.tight_layout(); fig.savefig(out/'topic_design.png',dpi=160); plt.close(fig)
print(json.dumps(summary,indent=2))
