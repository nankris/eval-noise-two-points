# What the sampling-design follow-up found

Full outputs: `full/summary.json`; pilot outputs: `pilot/summary.json`. Raw bootstrap statistics, simulated correct counts, and topic selections are in `full/*_raw.npz`. All use saved predictions; no model inference was performed. The full statistical calculation took 0.65 seconds, excluding imports, plotting and scheduling. Pilot calculation took 0.06 seconds. Both ran with a two-thread limit and the memory-capped runner.

## Whole-set uncertainty

The 20 disjoint sets yield 120 qualifying comparisons out of 190 (63.16%). Delete-one-set jackknife with t(19) gives 44.83–81.49%. The 20,000-draw whole-set percentile bootstrap gives 41.58–73.68%; its mean is 59.94%, below the observed rate because resampling sets introduces identical-set comparisons with zero gap. This is why it is a sensitivity analysis rather than the primary interval. Both intervals are approximations based on only 20 sets. The iid binomial absolute-gap probability is 63.01%, and the prespecified directional-gain probability is 31.50%.

## Clustering mechanism

The equal-topic target is 84.14% accuracy, distinct from the observed pool-weighted 84.30%. Exact score SDs are 2.583 points (iid), 2.502 (balanced), and 3.810 (topic blocks). Clustered/iid ratio is 1.475, conditional item-bootstrap 95% CI 1.407–1.553. The shuffled-topic ratio is 1.024, CI 1.007–1.068. Thus the frozen 1.25 threshold is supported for real topics and unsupported for the shuffled control.

Let W be the equal-topic average of p_topic(1-p_topic), and V the variance of topic accuracies. Score variances are (W+V)/200 for iid draws, W/200 for balanced draws, and W/200+V/10 for ten blocks of twenty. These are exact under replacement sampling from the empirical distribution. Shuffling preserves pooled correctness, but unequal topic sizes mean its equal-topic target can change slightly; each ratio uses its own matched iid denominator.

Across 20,000 simulations per design, ordinary Wilson coverage is 94.76% (iid), 95.315% (balanced), and 80.34% (blocks). Monte Carlo SEs are 0.158, 0.149 and 0.281 percentage points. This tests coverage against a known empirical target, not the unknown population.

## Pairing

The 1,000 matched outcomes are 73 neither correct, 82 only larger correct, 106 only smaller correct, and 739 both correct. Larger-minus-smaller difference is -2.4 points, paired bootstrap CI -5.1 to +0.3, exact McNemar p=0.09319. The analytic SD for 200 paired items is 3.061 points versus 3.728 unpaired; simulated values are 3.057 and 3.723. Pairing helps; model ranking is inconclusive and confounded by prompt development and precision. Approximate 80%-power sizes for a two-point difference are 3,689 paired items or 5,460 independent items per model.

## Publication assets and scope

`full/topic_design.png` plots exact conditional SDs. `render_table.py` uses the shared table renderer to create the table PNG from `full/summary.json`. Both publication images were inspected for legibility and clipping.

No second-task inference, stochastic decoding, natural duplicate clustering, or fair model-size experiment was run. Those are different questions. This result is a controlled sampling-design explainer, not a cross-benchmark empirical law.
