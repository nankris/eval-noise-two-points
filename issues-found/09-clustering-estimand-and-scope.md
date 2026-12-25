# Topic blocks are a controlled sampling stress test

**What:** Resampling 20,000 synthetic tests from 4,000 predictions does not create 20,000 independent data collections. Deliberately drawing topic blocks introduces dependence through shared topic difficulty. It does not demonstrate natural document duplication or a design effect on another benchmark.

**Evidence:** `PLAN.md` specifies an equal-topic target, iid item draws, balanced draws, and ten topic blocks of twenty items. All use replacement from the same saved empirical distribution. The shuffled-label control keeps the predictions fixed and removes most association between topic and correctness.

**Impact:** Topic-bootstrap intervals condition on these four categories. Wilson coverage is tested against the known finite-pool target; it is not verified population coverage. Near-duplicate grouping and cross-task generalization remain untested.

**Fix/status:** State these limits in the post, README and result captions. Treat this as an engineering explainer with a controlled mechanism test, not a new benchmark result. No GPU extension is required for that scope.
