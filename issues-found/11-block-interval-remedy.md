# Item intervals remain too narrow as the blocked test grows

**What:** The earlier topic-block stress test demonstrated undercoverage but did not validate an alternative interval. More items alone need not fix an interval using the wrong independence assumption.

**Evidence:** `block-intervals/full/summary.json`: at 200 and 800 questions, ordinary Wilson coverage is 80.680% and 82.146%. Student-t intervals across independent block means give 94.562% and 94.978%. Raw simulated block counts and intervals are saved beside the summary.

**Impact:** Advice to account for groups now has a concrete tested example, including the precision cost: average width 16.855 rather than 10.002 points at 200 questions.

**Fix/status:** Conditional remedy validated against the frozen 93–97% coverage tolerance. Only independent equal-size topic blocks and the empirical equal-topic target were tested. No new inference, natural clustering or second-task claim is implied.
