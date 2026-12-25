# Pair dependence and the target of an interval

**What:** The historical README calls all 190 comparisons independent. Each of the 20 sets appears in 19 comparisons, so they are dependent. The narrow historical 62–64% interval is an iid binomial-model interval obtained by propagating uncertainty in pooled accuracy. It is not an interval for the empirical fraction of qualifying pairs. An absolute gap also counts decreases; it is not a directional improvement probability.

**Evidence:** `README.md`, `scripts/analyze_corrected.py`, and `results/fresh-disjoint-sets/summary.json`. The statistic in the latter uses the binomial model rather than independently observed pairs.

**Impact:** Overstates replication and precision when used as the observed result's interval. The original decision was about a model-based probability, and remains interpretable only under that model.

**Fix/status:** `sampling-design/analyze.py` adds a whole-set jackknife interval and whole-set bootstrap sensitivity. The rewrite distinguishes both directions and explains the estimand. Historical raw results remain unchanged. The README's independence sentence is corrected. Independent subset selection from a fixed finite pool is conditionally independent; finite-population variance reduction, rather than dependence between random selections, explains the smaller conditional SD.
