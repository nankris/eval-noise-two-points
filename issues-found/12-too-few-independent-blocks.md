# Too few independent blocks limit the interval remedy

The earlier remedy check used ten and forty blocks, changing both the question budget and independent-unit count. It established conditional approximate coverage in those designs, not a general rule that identifying blocks repairs uncertainty.

A fixed-budget ablation was frozen in PLAN.md before scoring: 200 questions split into two, five or ten independent equal-sized topic blocks; 50,000 synthetic tests per arm. The primary five-block check passed the frozen 93–97% coverage tolerance: 93.846% (95% Monte Carlo CI 93.632–94.053%). Two blocks failed: 90.554% (90.295–90.807%) despite mean width 69.158 points. Ten blocks replicated approximate coverage: 94.500% (94.297–94.696%).

This is a limitation of the tested interval under a nonnormal block distribution, not a software defect. Source: `block-count-sensitivity/full/summary.json`, with counts and endpoints in the adjacent raw NPZ files. The article now limits the remedy, reports the failed boundary arm, and distinguishes the tolerance from exact nominal coverage.

The accompanying number audit found no numeric mismatches in the incoming candidate or its figures. Both earlier analyses reproduced exactly from saved predictions, excluding runtime and memory fields. See `verification/number_audit_2026-10-26.md`. No historical raw data was changed.
