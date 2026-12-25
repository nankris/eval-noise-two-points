# Number audit — 2026-10-26

Checked 265 displayed numeric occurrences/explicit spelled quantities across incoming and final prose, captions, all three table sources, and the incoming chart. Numeric mismatches: 0; numeric fixes: 0. The remedy interpretation was narrowed after the new control.

Every numeric token is inventoried below, including repeats. Model-name digits and image ordinals are identity/layout, not measurements. Chart ticks 0–6 are scale coordinates, not additional claims. Spelled quantities are included separately; “one model”, “two kinds”, “three designs”, “second test”, and similar counts/ordinals describe the documented design or prose structure. “Zero-gap” repeated-set comparisons equal zero by identity. Half the two-sided gap probability is explicitly recomputed.

Recomputation: `verification/reproduce.py` reran both earlier analyses from raw predictions into separate directories. All summary fields matched exactly except timing/memory. `verification/audit_numbers.py` independently recalculated the historical narrow interval, counted the failed predictions, and recalculated all new interval endpoints, coverage CIs and widths from raw block counts. Input hashes are saved in each summary. No inference or historical-output overwrite.

Source trace: sampling summaries derive from `results/fresh-disjoint-sets/predictions.jsonl`, and pairing additionally joins `results/corrected-pool/predictions.jsonl` to `results/qwen3-1.7b/predictions.jsonl`. Bootstrap samples are in `sampling-design/full/*_raw.npz`; coverage counts/endpoints are in each interval folder’s `full/blocks_*_raw.npz`. Figure text is captured in `verification/*_table_source.json`; all four incoming/new PNGs were visually inspected.

## Claim ledger

| Claim | Value in post / rendered precision | Source file | Recomputed value | OK/FIXED |
|---|---|---|---|---|
| C1: n_items | 4,000 | sampling-design/full/summary.json → whole_sets.n_items | 4000 | OK |
| C2: n_sets | 20 | sampling-design/full/summary.json → whole_sets.n_sets | 20 | OK |
| C3: n_pairs | 190 | sampling-design/full/summary.json → whole_sets.n_pairs | 190 | OK |
| C4: pairs_ge_2pp | 120 | sampling-design/full/summary.json → whole_sets.pairs_ge_2pp | 120 | OK |
| C5: observed_absolute_rate | 63, 63.2 | sampling-design/full/summary.json → whole_sets.observed_absolute_rate | 63.1578947368421 | OK |
| C6: iid_model_absolute_rate | 63, 63.0 | sampling-design/full/summary.json → whole_sets.iid_model_absolute_rate | 63.00676825266767 | OK |
| C7: iid_model_directional_rate | 31.5, 31.503384126333835 | sampling-design/full/summary.json → whole_sets.iid_model_directional_rate | 31.503384126333835 | OK |
| C8: accuracy | 84.3 | sampling-design/full/summary.json → whole_sets.accuracy | 84.3 | OK |
| C9: min_accuracy | 76.5 | sampling-design/full/summary.json → whole_sets.min_accuracy | 76.5 | OK |
| C10: max_accuracy | 88.5 | sampling-design/full/summary.json → whole_sets.max_accuracy | 88.5 | OK |
| C11: jackknife_t_95ci endpoint 1 | 44.8 | sampling-design/full/summary.json → whole_sets.jackknife_t_95ci | 44.8307034265953 | OK |
| C12: jackknife_t_95ci endpoint 2 | 81, 81.5 | sampling-design/full/summary.json → whole_sets.jackknife_t_95ci | 81.48508604708891 | OK |
| C13: whole_set_bootstrap_95ci endpoint 1 | 41.6 | sampling-design/full/summary.json → whole_sets.whole_set_bootstrap_95ci | 41.578947368421055 | OK |
| C14: whole_set_bootstrap_95ci endpoint 2 | 73.7 | sampling-design/full/summary.json → whole_sets.whole_set_bootstrap_95ci | 73.68421052631578 | OK |
| C15: Historical model-based interval endpoint | 61.9 | results/fresh-disjoint-sets/summary.json → pair_probability_95ci; independently recomputed from predictions | 61.94261599692411 | OK |
| C16: Historical model-based interval endpoint | 64.0 | results/fresh-disjoint-sets/summary.json → pair_probability_95ci; independently recomputed from predictions | 63.956691981581294 | OK |
| C17: Observed accuracy range | 12 | sampling-design/full/summary.json → whole_sets min/max | 12.0 | OK |
| C18: topic topic 0 accuracy | 73.6 | sampling-design/full/summary.json → clustering.topic.topic_accuracy | 73.63636363636363 | OK |
| C19: topic topic 1 accuracy | 97.8 | sampling-design/full/summary.json → clustering.topic.topic_accuracy | 97.76699029126213 | OK |
| C20: topic topic 2 accuracy | Supporting value (not quoted) | sampling-design/full/summary.json → clustering.topic.topic_accuracy | 78.75383043922369 | OK |
| C21: topic topic 3 accuracy | Supporting value (not quoted) | sampling-design/full/summary.json → clustering.topic.topic_accuracy | 86.41358641358642 | OK |
| C22: topic equal-topic target | 84.14 | sampling-design/full/summary.json → clustering.topic.equal_topic_target | 84.14269269510896 | OK |
| C23: topic exact iid SD | 2.58 | sampling-design/full/summary.json → clustering.topic.sd_pp.iid | 2.582901987617177 | OK |
| C24: topic exact stratified SD | 2.50 | sampling-design/full/summary.json → clustering.topic.sd_pp.stratified | 2.5017256324726898 | OK |
| C25: topic exact clustered SD | 3.81 | sampling-design/full/summary.json → clustering.topic.sd_pp.clustered | 3.8096800245543654 | OK |
| C26: topic SD ratio | 1.47 | sampling-design/full/summary.json → clustering.topic.cluster_iid_sd_ratio | 1.4749611262132856 | OK |
| C27: topic SD ratio CI endpoint | 1.41 | sampling-design/full/summary.json → clustering.topic.ratio_95ci | 1.406807054609277 | OK |
| C28: topic SD ratio CI endpoint | 1.55, 2 | sampling-design/full/summary.json → clustering.topic.ratio_95ci | 1.552524153737249 | OK |
| C29: topic simulated iid SD | 2.59 | sampling-design/full/summary.json → clustering.topic.simulation.iid | 2.5875293477381605 | OK |
| C30: topic simulated iid coverage | 94.76, 94.8, 95 | sampling-design/full/summary.json → clustering.topic.simulation.iid | 94.76 | OK |
| C31: topic simulated stratified SD | 2.51 | sampling-design/full/summary.json → clustering.topic.simulation.stratified | 2.511331484226283 | OK |
| C32: topic simulated stratified coverage | 95, 95.3 | sampling-design/full/summary.json → clustering.topic.simulation.stratified | 95.31500000000001 | OK |
| C33: topic simulated clustered SD | 3.84 | sampling-design/full/summary.json → clustering.topic.simulation.clustered | 3.839589569199161 | OK |
| C34: topic simulated clustered coverage | 80, 80.3 | sampling-design/full/summary.json → clustering.topic.simulation.clustered | 80.34 | OK |
| C35: shuffled_topic topic 0 accuracy | Supporting value (not quoted) | sampling-design/full/summary.json → clustering.shuffled_topic.topic_accuracy | 83.33333333333334 | OK |
| C36: shuffled_topic topic 1 accuracy | Supporting value (not quoted) | sampling-design/full/summary.json → clustering.shuffled_topic.topic_accuracy | 86.89320388349515 | OK |
| C37: shuffled_topic topic 2 accuracy | 82 | sampling-design/full/summary.json → clustering.shuffled_topic.topic_accuracy | 81.92032686414709 | OK |
| C38: shuffled_topic topic 3 accuracy | Supporting value (not quoted) | sampling-design/full/summary.json → clustering.shuffled_topic.topic_accuracy | 84.91508491508492 | OK |
| C39: shuffled_topic equal-topic target | 84.3 | sampling-design/full/summary.json → clustering.shuffled_topic.equal_topic_target | 84.26548724901511 | OK |
| C40: shuffled_topic exact iid SD | 2.57 | sampling-design/full/summary.json → clustering.shuffled_topic.sd_pp.iid | 2.574758613528249 | OK |
| C41: shuffled_topic exact stratified SD | 2.57 | sampling-design/full/summary.json → clustering.shuffled_topic.sd_pp.stratified | 2.57143198781296 | OK |
| C42: shuffled_topic exact clustered SD | 2.64 | sampling-design/full/summary.json → clustering.shuffled_topic.sd_pp.clustered | 2.6371673188767812 | OK |
| C43: shuffled_topic SD ratio | 1.02 | sampling-design/full/summary.json → clustering.shuffled_topic.cluster_iid_sd_ratio | 1.0242386626150604 | OK |
| C44: shuffled_topic SD ratio CI endpoint | 1.01 | sampling-design/full/summary.json → clustering.shuffled_topic.ratio_95ci | 1.0068139917859238 | OK |
| C45: shuffled_topic SD ratio CI endpoint | 1.07 | sampling-design/full/summary.json → clustering.shuffled_topic.ratio_95ci | 1.0684143218343773 | OK |
| C46: shuffled_topic simulated iid SD | 2.57 | sampling-design/full/summary.json → clustering.shuffled_topic.simulation.iid | 2.56819591912571 | OK |
| C47: shuffled_topic simulated iid coverage | 95 | sampling-design/full/summary.json → clustering.shuffled_topic.simulation.iid | 94.91000000000001 | OK |
| C48: shuffled_topic simulated stratified SD | 2.57 | sampling-design/full/summary.json → clustering.shuffled_topic.simulation.stratified | 2.573725518222982 | OK |
| C49: shuffled_topic simulated stratified coverage | 95 | sampling-design/full/summary.json → clustering.shuffled_topic.simulation.stratified | 94.99499999999999 | OK |
| C50: shuffled_topic simulated clustered SD | Supporting value (not quoted) | sampling-design/full/summary.json → clustering.shuffled_topic.simulation.clustered | 2.628668287217543 | OK |
| C51: shuffled_topic simulated clustered coverage | Supporting value (not quoted) | sampling-design/full/summary.json → clustering.shuffled_topic.simulation.clustered | 94.405 | OK |
| C52: Simulations per arm | 50,000 | block-intervals/full/summary.json → simulated_tests_per_arm | 50000 | OK |
| C53: Seed | 104729 | block-intervals/full/summary.json → seed | 104729 | OK |
| C54: Arm 10 questions | 200 | block-intervals/full/summary.json → arms.10.questions | 200 | OK |
| C55: Arm 10 blocks | 10, 10.0, 10.00 | block-intervals/full/summary.json → arms.10.blocks | 10 | OK |
| C56: Arm 10 item_wilson coverage | 80.68, 80.7, 81 | block-intervals/full/summary.json → arms.10.methods.item_wilson.coverage | 80.67999999999999 | OK |
| C57: Arm 10 item_wilson mean_width_pp | 10, 10.0, 10.00 | block-intervals/full/summary.json → arms.10.methods.item_wilson.mean_width_pp | 10.001596149783905 | OK |
| C58: Arm 10 item_wilson coverage CI endpoint | 80, 80.3, 80.33 | block-intervals/full/summary.json → arms.10.methods.item_wilson.coverage_mc_95ci | 80.33158976963445 | OK |
| C59: Arm 10 item_wilson coverage CI endpoint | 81, 81.02 | block-intervals/full/summary.json → arms.10.methods.item_wilson.coverage_mc_95ci | 81.02369635426399 | OK |
| C60: Arm 10 block_t coverage | 94.56, 94.6, 95 | block-intervals/full/summary.json → arms.10.methods.block_t.coverage | 94.562 | OK |
| C61: Arm 10 block_t mean_width_pp | 16.85, 16.9 | block-intervals/full/summary.json → arms.10.methods.block_t.mean_width_pp | 16.85455237800913 | OK |
| C62: Arm 10 block_t coverage CI endpoint | 94.36 | block-intervals/full/summary.json → arms.10.methods.block_t.coverage_mc_95ci | 94.35978925191051 | OK |
| C63: Arm 10 block_t coverage CI endpoint | 94.76, 94.8, 95 | block-intervals/full/summary.json → arms.10.methods.block_t.coverage_mc_95ci | 94.75736395060459 | OK |
| C64: Arm 40 questions | 800 | block-intervals/full/summary.json → arms.40.questions | 800 | OK |
| C65: Arm 40 blocks | 40 | block-intervals/full/summary.json → arms.40.blocks | 40 | OK |
| C66: Arm 40 item_wilson coverage | 82, 82.15 | block-intervals/full/summary.json → arms.40.methods.item_wilson.coverage | 82.146 | OK |
| C67: Arm 40 item_wilson mean_width_pp | 5, 5.05 | block-intervals/full/summary.json → arms.40.methods.item_wilson.mean_width_pp | 5.047252609986711 | OK |
| C68: Arm 40 item_wilson coverage CI endpoint | 81.81, 82 | block-intervals/full/summary.json → arms.40.methods.item_wilson.coverage_mc_95ci | 81.80785533251876 | OK |
| C69: Arm 40 item_wilson coverage CI endpoint | 82 | block-intervals/full/summary.json → arms.40.methods.item_wilson.coverage_mc_95ci | 82.47920554553991 | OK |
| C70: Arm 40 block_t coverage | 94.98, 95 | block-intervals/full/summary.json → arms.40.methods.block_t.coverage | 94.978 | OK |
| C71: Arm 40 block_t mean_width_pp | 7.67 | block-intervals/full/summary.json → arms.40.methods.block_t.mean_width_pp | 7.6716106431188456 | OK |
| C72: Arm 40 block_t coverage CI endpoint | 94.78, 94.8, 95 | block-intervals/full/summary.json → arms.40.methods.block_t.coverage_mc_95ci | 94.78308951066157 | OK |
| C73: Arm 40 block_t coverage CI endpoint | 95 | block-intervals/full/summary.json → arms.40.methods.block_t.coverage_mc_95ci | 95.16599977488944 | OK |
| C74: Simulations per arm | 50,000 | block-count-sensitivity/full/summary.json → simulated_tests_per_arm | 50000 | OK |
| C75: Seed | Supporting value (not quoted) | block-count-sensitivity/full/summary.json → seed | 20261026 | OK |
| C76: Arm 2 questions | 200 | block-count-sensitivity/full/summary.json → arms.2.questions | 200 | OK |
| C77: Arm 2 blocks | 2 | block-count-sensitivity/full/summary.json → arms.2.blocks | 2 | OK |
| C78: Arm 2 block_size | 100 | block-count-sensitivity/full/summary.json → arms.2.block_size | 100 | OK |
| C79: Arm 2 item_wilson coverage | 49.60, 50 | block-count-sensitivity/full/summary.json → arms.2.methods.item_wilson.coverage | 49.6 | OK |
| C80: Arm 2 item_wilson mean_width_pp | 10 | block-count-sensitivity/full/summary.json → arms.2.methods.item_wilson.mean_width_pp | 9.711990193335186 | OK |
| C81: Arm 2 item_wilson coverage CI endpoint | Supporting value (not quoted) | block-count-sensitivity/full/summary.json → arms.2.methods.item_wilson.coverage_mc_95ci | 49.161800316646485 | OK |
| C82: Arm 2 item_wilson coverage CI endpoint | 50 | block-count-sensitivity/full/summary.json → arms.2.methods.item_wilson.coverage_mc_95ci | 50.03826114197282 | OK |
| C83: Arm 2 block_t coverage | 90.55 | block-count-sensitivity/full/summary.json → arms.2.methods.block_t.coverage | 90.554 | OK |
| C84: Arm 2 block_t mean_width_pp | 69.16 | block-count-sensitivity/full/summary.json → arms.2.methods.block_t.mean_width_pp | 69.15804751108942 | OK |
| C85: Arm 2 block_t coverage CI endpoint | 90.29 | block-count-sensitivity/full/summary.json → arms.2.methods.block_t.coverage_mc_95ci | 90.2945209639248 | OK |
| C86: Arm 2 block_t coverage CI endpoint | 90.81 | block-count-sensitivity/full/summary.json → arms.2.methods.block_t.coverage_mc_95ci | 90.80724805395585 | OK |
| C87: Arm 5 questions | 200 | block-count-sensitivity/full/summary.json → arms.5.questions | 200 | OK |
| C88: Arm 5 blocks | 5 | block-count-sensitivity/full/summary.json → arms.5.blocks | 5 | OK |
| C89: Arm 5 block_size | 40 | block-count-sensitivity/full/summary.json → arms.5.block_size | 40 | OK |
| C90: Arm 5 item_wilson coverage | 69.51 | block-count-sensitivity/full/summary.json → arms.5.methods.item_wilson.coverage | 69.512 | OK |
| C91: Arm 5 item_wilson mean_width_pp | 10 | block-count-sensitivity/full/summary.json → arms.5.methods.item_wilson.mean_width_pp | 9.939222786021105 | OK |
| C92: Arm 5 item_wilson coverage CI endpoint | Supporting value (not quoted) | block-count-sensitivity/full/summary.json → arms.5.methods.item_wilson.coverage_mc_95ci | 69.10700081616807 | OK |
| C93: Arm 5 item_wilson coverage CI endpoint | Supporting value (not quoted) | block-count-sensitivity/full/summary.json → arms.5.methods.item_wilson.coverage_mc_95ci | 69.91400123238168 | OK |
| C94: Arm 5 block_t coverage | 93.85 | block-count-sensitivity/full/summary.json → arms.5.methods.block_t.coverage | 93.84599999999999 | OK |
| C95: Arm 5 block_t mean_width_pp | 24.42 | block-count-sensitivity/full/summary.json → arms.5.methods.block_t.mean_width_pp | 24.420153781420122 | OK |
| C96: Arm 5 block_t coverage CI endpoint | 93.63 | block-count-sensitivity/full/summary.json → arms.5.methods.block_t.coverage_mc_95ci | 93.63196846385745 | OK |
| C97: Arm 5 block_t coverage CI endpoint | 94.05 | block-count-sensitivity/full/summary.json → arms.5.methods.block_t.coverage_mc_95ci | 94.05329474958621 | OK |
| C98: Arm 10 questions | 200 | block-count-sensitivity/full/summary.json → arms.10.questions | 200 | OK |
| C99: Arm 10 blocks | 10, 10.0, 10.00 | block-count-sensitivity/full/summary.json → arms.10.blocks | 10 | OK |
| C100: Arm 10 block_size | 20 | block-count-sensitivity/full/summary.json → arms.10.block_size | 20 | OK |
| C101: Arm 10 item_wilson coverage | 81, 81.05 | block-count-sensitivity/full/summary.json → arms.10.methods.item_wilson.coverage | 81.054 | OK |
| C102: Arm 10 item_wilson mean_width_pp | 10, 10.0 | block-count-sensitivity/full/summary.json → arms.10.methods.item_wilson.mean_width_pp | 10.007166416708184 | OK |
| C103: Arm 10 item_wilson coverage CI endpoint | 80.7, 81 | block-count-sensitivity/full/summary.json → arms.10.methods.item_wilson.coverage_mc_95ci | 80.708133206849 | OK |
| C104: Arm 10 item_wilson coverage CI endpoint | 81 | block-count-sensitivity/full/summary.json → arms.10.methods.item_wilson.coverage_mc_95ci | 81.39509545324042 | OK |
| C105: Arm 10 block_t coverage | 94.50 | block-count-sensitivity/full/summary.json → arms.10.methods.block_t.coverage | 94.5 | OK |
| C106: Arm 10 block_t mean_width_pp | 16.85 | block-count-sensitivity/full/summary.json → arms.10.methods.block_t.mean_width_pp | 16.849891545721338 | OK |
| C107: Arm 10 block_t coverage CI endpoint | 94.30 | block-count-sensitivity/full/summary.json → arms.10.methods.block_t.coverage_mc_95ci | 94.29672995998496 | OK |
| C108: Arm 10 block_t coverage CI endpoint | 94.70, 95 | block-count-sensitivity/full/summary.json → arms.10.methods.block_t.coverage_mc_95ci | 94.6964327686161 | OK |
| C109: n | 1,000 | sampling-design/full/summary.json → pairing.n | 1000 | OK |
| C110: large_minus_small_pp | Supporting value (not quoted) | sampling-design/full/summary.json → pairing.large_minus_small_pp | -2.4 | OK |
| C111: mcnemar_exact_p | 0.093 | sampling-design/full/summary.json → pairing.mcnemar_exact_p | 0.09319121392242564 | OK |
| C112: paired_sd_pp_200 | 3.06 | sampling-design/full/summary.json → pairing.paired_sd_pp_200 | 3.0612415781835973 | OK |
| C113: unpaired_sd_pp_200 | 3.73 | sampling-design/full/summary.json → pairing.unpaired_sd_pp_200 | 3.727827785721867 | OK |
| C114: approx_n_paired_2pp | 3,689 | sampling-design/full/summary.json → pairing.approx_n_paired_2pp | 3689 | OK |
| C115: approx_n_unpaired_per_model_2pp | 5,460 | sampling-design/full/summary.json → pairing.approx_n_unpaired_per_model_2pp | 5460 | OK |
| C116: Magnitude of lower score | 2, 2.4 | sampling-design/full/summary.json → pairing.large_minus_small_pp | 2.4 | OK |
| C117: Paired CI endpoint | -5.1, −5.1 | sampling-design/full/summary.json → pairing.paired_bootstrap_95ci_pp | -5.1 | OK |
| C118: Paired CI endpoint | +0.3 | sampling-design/full/summary.json → pairing.paired_bootstrap_95ci_pp | 0.3 | OK |
| C119: Discordant correctness cell | 106 | sampling-design/full/summary.json → pairing.joint_counts_order_neither_large_only_small_only_both | 106 | OK |
| C120: Discordant correctness cell | 82 | sampling-design/full/summary.json → pairing.joint_counts_order_neither_large_only_small_only_both | 82 | OK |
| C121: All-World saved rows | 328 | results/predictions.jsonl; independently counted predictions == 0 | 328 | OK |
| C122: Nominal interval confidence | 95 | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 95 | OK |
| C123: Gap-rate threshold / relative SD increase threshold | 25 | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 25 | OK |
| C124: Coverage tolerance lower | 93 | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 93 | OK |
| C125: Coverage tolerance upper | 97 | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 97 | OK |
| C126: Planning power | 80 | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 80 | OK |
| C127: Planning significance | 5 | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 5 | OK |
| C128: Gap in percentage points | 2 | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 2 | OK |
| C129: Gap in correct answers / number of topics | 4 | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 4 | OK |
| C130: Questions per small test | 200 | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 200 | OK |
| C131: Balanced articles per topic | 50 | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 50 | OK |
| C132: Articles per original block | 20 | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 20 | OK |
| C133: Original independent blocks | 10, 10.0, 10.00 | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 10 | OK |
| C134: Larger-test blocks | 40 | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 40 | OK |
| C135: Sampling simulations | 20,000 | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 20000 | OK |
| C136: Within-topic bootstrap draws | Supporting value (not quoted) | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 5000 | OK |
| C137: Shuffle seed | 9301 | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 9301 | OK |
| C138: Sampling seed | 8307 | PLAN.md; sampling-design/analyze.py; sampling-design/full/summary.json; block-intervals/full/summary.json | 8307 | OK |
| C139: Coverage MC SE upper bound in points | Supporting value (not quoted) | sampling-design/full/summary.json → clustering.topic.simulation.*.coverage_mc_se (largest 0.281024 points, below 0.5) | 0.5 | OK |
| C140: Model identifier | Qwen3-0.6B | results/fresh-disjoint-sets/metadata.json → model | Qwen3-0.6B | OK |
| C141: Model identifier | Qwen3-1.7B | results/qwen3-1.7b/metadata.json → model | Qwen3-1.7B | OK |

## Complete occurrence inventory

Each C reference links to a source and recomputed value in the ledger. Where rounding is ambiguous, multiple matching claims are listed; the prose context identifies the metric.

| Location | Line / field | Value in post/source | Claim/source references | OK/FIXED |
|---|---|---|---|---|
| Incoming candidate | 3 | Qwen3-0.6B | C140 | OK |
| Incoming candidate | 3 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Incoming candidate | 3 | 81 | C12, C56, C59, C101, C103, C104 | OK |
| Incoming candidate | 7 | 20 | C2, C100, C132 | OK |
| Incoming candidate | 7 | 200 | C54, C76, C87, C98, C130 | OK |
| Incoming candidate | 7 | 120 | C4 | OK |
| Incoming candidate | 7 | 190 | C3 | OK |
| Incoming candidate | 7 | 63.2 | C5 | OK |
| Incoming candidate | 7 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Incoming candidate | 7 | 44.8 | C11 | OK |
| Incoming candidate | 7 | 81.5 | C12 | OK |
| Incoming candidate | 9 | 2.58 | C23 | OK |
| Incoming candidate | 9 | 3.81 | C25 | OK |
| Incoming candidate | 11 | 80.7 | C56, C103 | OK |
| Incoming candidate | 11 | 94.6 | C60 | OK |
| Incoming candidate | 11 | 10.0 | C55, C57, C99, C102, C133 | OK |
| Incoming candidate | 11 | 16.9 | C61 | OK |
| Incoming candidate | 15 | 200 | C54, C76, C87, C98, C130 | OK |
| Incoming candidate | 17 | Qwen3-0.6B | C140 | OK |
| Incoming candidate | 17 | 4,000 | C1 | OK |
| Incoming candidate | 17 | 20 | C2, C100, C132 | OK |
| Incoming candidate | 17 | 200 | C54, C76, C87, C98, C130 | OK |
| Incoming candidate | 17 | 76.5 | C9 | OK |
| Incoming candidate | 17 | 88.5 | C10 | OK |
| Incoming candidate | 17 | 84.3 | C8, C39 | OK |
| Incoming candidate | 17 | 12 | C17 | OK |
| Incoming candidate | 23 | Qwen3-0.6B | C140 | OK |
| Incoming candidate | 27 | 20 | C2, C100, C132 | OK |
| Incoming candidate | 29 | 63 | C5, C6 | OK |
| Incoming candidate | 31 | 120 | C4 | OK |
| Incoming candidate | 31 | 190 | C3 | OK |
| Incoming candidate | 31 | 190 | C3 | OK |
| Incoming candidate | 31 | 20 | C2, C100, C132 | OK |
| Incoming candidate | 33 | 44.8 | C11 | OK |
| Incoming candidate | 33 | 81.5 | C12 | OK |
| Incoming candidate | 33 | 61.9 | C15 | OK |
| Incoming candidate | 33 | 64.0 | C16 | OK |
| Incoming candidate | 35 | 20 | C2, C100, C132 | OK |
| Incoming candidate | 35 | 20 | C2, C100, C132 | OK |
| Incoming candidate | 35 | 41.6 | C13 | OK |
| Incoming candidate | 35 | 73.7 | C14 | OK |
| Incoming candidate | 37 | 63.0 | C6 | OK |
| Incoming candidate | 37 | 31.5 | C7 | OK |
| Incoming candidate | 39 | 25 | C123 | OK |
| Incoming candidate | 43 | 73.6 | C18 | OK |
| Incoming candidate | 43 | 97.8 | C19 | OK |
| Incoming candidate | 45 | 200 | C54, C76, C87, C98, C130 | OK |
| Incoming candidate | 48 | 50 | C79, C82, C131 | OK |
| Incoming candidate | 49 | 20 | C2, C100, C132 | OK |
| Incoming candidate | 53 | 1 | layout ordinal; referenced asset exists | OK |
| Incoming candidate | 55 | 20,000 | C135 | OK |
| Incoming candidate | 55 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Incoming candidate | 57 | 2.58 | C23 | OK |
| Incoming candidate | 57 | 2.50 | C24 | OK |
| Incoming candidate | 57 | 3.81 | C25 | OK |
| Incoming candidate | 57 | 1.47 | C26 | OK |
| Incoming candidate | 57 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Incoming candidate | 57 | 1.41 | C27 | OK |
| Incoming candidate | 57 | 1.55 | C28 | OK |
| Incoming candidate | 57 | 25 | C123 | OK |
| Incoming candidate | 61 | 1.02 | C43 | OK |
| Incoming candidate | 61 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Incoming candidate | 61 | 1.01 | C44 | OK |
| Incoming candidate | 61 | 1.07 | C45 | OK |
| Incoming candidate | 63 | 2 | layout ordinal; referenced asset exists | OK |
| Incoming candidate | 67 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Incoming candidate | 67 | 94.8 | C30, C63, C72 | OK |
| Incoming candidate | 67 | 80.3 | C34, C58 | OK |
| Incoming candidate | 75 | 50,000 | C52, C74 | OK |
| Incoming candidate | 75 | 84.14 | C22 | OK |
| Incoming candidate | 75 | 93 | C124 | OK |
| Incoming candidate | 75 | 97 | C125 | OK |
| Incoming candidate | 75 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Incoming candidate | 77 | 3 | layout ordinal; referenced asset exists | OK |
| Incoming candidate | 81 | 200 | C54, C76, C87, C98, C130 | OK |
| Incoming candidate | 81 | 80.68 | C56 | OK |
| Incoming candidate | 81 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Incoming candidate | 81 | 80.33 | C58 | OK |
| Incoming candidate | 81 | 81.02 | C59 | OK |
| Incoming candidate | 81 | 94.56 | C60 | OK |
| Incoming candidate | 81 | 94.36 | C62 | OK |
| Incoming candidate | 81 | 94.76 | C30, C63 | OK |
| Incoming candidate | 81 | 16.85 | C61, C106 | OK |
| Incoming candidate | 81 | 10.00 | C55, C57, C99, C133 | OK |
| Incoming candidate | 83 | 800 | C64 | OK |
| Incoming candidate | 83 | 82.15 | C66 | OK |
| Incoming candidate | 83 | 94.98 | C70 | OK |
| Incoming candidate | 83 | 7.67 | C71 | OK |
| Incoming candidate | 91 | Qwen3-0.6B | C140 | OK |
| Incoming candidate | 91 | Qwen3-1.7B | C141 | OK |
| Incoming candidate | 91 | 1,000 | C109 | OK |
| Incoming candidate | 91 | 106 | C119 | OK |
| Incoming candidate | 91 | 82 | C37, C66, C68, C69, C120 | OK |
| Incoming candidate | 93 | 2.4 | C116 | OK |
| Incoming candidate | 93 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Incoming candidate | 93 | -5.1 | C117 | OK |
| Incoming candidate | 93 | +0.3 | C118 | OK |
| Incoming candidate | 93 | 0.093 | C111 | OK |
| Incoming candidate | 95 | 200 | C54, C76, C87, C98, C130 | OK |
| Incoming candidate | 95 | 3.06 | C112 | OK |
| Incoming candidate | 95 | 3.73 | C113 | OK |
| Incoming candidate | 97 | 3,689 | C114 | OK |
| Incoming candidate | 97 | 80 | C34, C58, C126 | OK |
| Incoming candidate | 97 | 5 | C67, C88, C127 | OK |
| Incoming candidate | 97 | 5,460 | C115 | OK |
| Incoming candidate | 101 | 328 | C121 | OK |
| Incoming candidate | 101 | 84.3 | C8, C39 | OK |
| Incoming candidate | 111 | 9301 | C137 | OK |
| Incoming candidate | 111 | 8307 | C138 | OK |
| Incoming candidate | 111 | 104729 | C53 | OK |
| Incoming candidate | 126 | 2.50 | C24 | OK |
| Incoming candidate | 126 | 3.81 | C25 | OK |
| Final candidate | 3 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Final candidate | 3 | 81 | C12, C56, C59, C101, C103, C104 | OK |
| Final candidate | 7 | 20 | C2, C100, C132 | OK |
| Final candidate | 7 | 200 | C54, C76, C87, C98, C130 | OK |
| Final candidate | 7 | 120 | C4 | OK |
| Final candidate | 7 | 190 | C3 | OK |
| Final candidate | 7 | 63.2 | C5 | OK |
| Final candidate | 7 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Final candidate | 7 | 44.8 | C11 | OK |
| Final candidate | 7 | 81.5 | C12 | OK |
| Final candidate | 13 | Qwen3-0.6B | C140 | OK |
| Final candidate | 13 | 4,000 | C1 | OK |
| Final candidate | 15 | 84.3 | C8, C39 | OK |
| Final candidate | 15 | 76.5 | C9 | OK |
| Final candidate | 15 | 88.5 | C10 | OK |
| Final candidate | 15 | 200 | C54, C76, C87, C98, C130 | OK |
| Final candidate | 21 | 190 | C3 | OK |
| Final candidate | 21 | 20 | C2, C100, C132 | OK |
| Final candidate | 21 | 20 | C2, C100, C132 | OK |
| Final candidate | 23 | 61.9 | C15 | OK |
| Final candidate | 23 | 64.0 | C16 | OK |
| Final candidate | 25 | 63.0 | C6 | OK |
| Final candidate | 25 | 31.5 | C7 | OK |
| Final candidate | 25 | 25 | C123 | OK |
| Final candidate | 29 | 73.6 | C18 | OK |
| Final candidate | 29 | 97.8 | C19 | OK |
| Final candidate | 32 | 50 | C79, C82, C131 | OK |
| Final candidate | 37 | 1 | layout ordinal; referenced asset exists | OK |
| Final candidate | 39 | 200 | C54, C76, C87, C98, C130 | OK |
| Final candidate | 39 | 20,000 | C135 | OK |
| Final candidate | 39 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Final candidate | 41 | 2.58 | C23 | OK |
| Final candidate | 41 | 3.81 | C25 | OK |
| Final candidate | 41 | 2.50 | C24 | OK |
| Final candidate | 41 | 1.47 | C26 | OK |
| Final candidate | 41 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Final candidate | 41 | 1.41 | C27 | OK |
| Final candidate | 41 | 1.55 | C28 | OK |
| Final candidate | 41 | 1.02 | C43 | OK |
| Final candidate | 41 | 1.01 | C44 | OK |
| Final candidate | 41 | 1.07 | C45 | OK |
| Final candidate | 49 | 50,000 | C52, C74 | OK |
| Final candidate | 49 | 200 | C54, C76, C87, C98, C130 | OK |
| Final candidate | 49 | 84.14 | C22 | OK |
| Final candidate | 49 | 80.68 | C56 | OK |
| Final candidate | 49 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Final candidate | 49 | 80.33 | C58 | OK |
| Final candidate | 49 | 81.02 | C59 | OK |
| Final candidate | 49 | 94.56 | C60 | OK |
| Final candidate | 49 | 94.36 | C62 | OK |
| Final candidate | 49 | 94.76 | C30, C63 | OK |
| Final candidate | 49 | 10.00 | C55, C57, C99, C133 | OK |
| Final candidate | 49 | 16.85 | C61, C106 | OK |
| Final candidate | 51 | 800 | C64 | OK |
| Final candidate | 51 | 94.98 | C70 | OK |
| Final candidate | 51 | 82.15 | C66 | OK |
| Final candidate | 53 | 200 | C54, C76, C87, C98, C130 | OK |
| Final candidate | 53 | 50,000 | C52, C74 | OK |
| Final candidate | 53 | 93 | C124 | OK |
| Final candidate | 53 | 97 | C125 | OK |
| Final candidate | 55 | 2 | layout ordinal; referenced asset exists | OK |
| Final candidate | 57 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Final candidate | 59 | 93.85 | C94 | OK |
| Final candidate | 59 | 90.55 | C83 | OK |
| Final candidate | 59 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Final candidate | 63 | 1,000 | C109 | OK |
| Final candidate | 63 | Qwen3-1.7B | C141 | OK |
| Final candidate | 63 | 2.4 | C116 | OK |
| Final candidate | 63 | Qwen3-0.6B | C140 | OK |
| Final candidate | 63 | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| Final candidate | 63 | −5.1 | C117 | OK |
| Final candidate | 63 | +0.3 | C118 | OK |
| Final candidate | 69 | 328 | C121 | OK |
| Final candidate | 71 | 200 | C54, C76, C87, C98, C130 | OK |
| sampling-design table source | headers | 200 | C54, C76, C87, C98, C130 | OK |
| sampling-design table source | headers | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| sampling-design table source | rows | 2.58 | C23 | OK |
| sampling-design table source | rows | 2.59 | C29 | OK |
| sampling-design table source | rows | 94.8 | C30, C63, C72 | OK |
| sampling-design table source | rows | 50 | C79, C82, C131 | OK |
| sampling-design table source | rows | 2.50 | C24 | OK |
| sampling-design table source | rows | 2.51 | C31 | OK |
| sampling-design table source | rows | 95.3 | C32 | OK |
| sampling-design table source | rows | 10 | C55, C57, C80, C91, C99, C102, C133 | OK |
| sampling-design table source | rows | 20 | C2, C100, C132 | OK |
| sampling-design table source | rows | 3.81 | C25 | OK |
| sampling-design table source | rows | 3.84 | C33 | OK |
| sampling-design table source | rows | 80.3 | C34, C58 | OK |
| sampling-design table source | subtitle | 20,000 | C135 | OK |
| sampling-design table source | subtitle | 4,000 | C1 | OK |
| block-intervals table source | headers | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| block-intervals table source | rows | 200 | C54, C76, C87, C98, C130 | OK |
| block-intervals table source | rows | 10 | C55, C57, C80, C91, C99, C102, C133 | OK |
| block-intervals table source | rows | 80.68 | C56 | OK |
| block-intervals table source | rows | 80.33 | C58 | OK |
| block-intervals table source | rows | 10.00 | C55, C57, C99, C133 | OK |
| block-intervals table source | rows | 200 | C54, C76, C87, C98, C130 | OK |
| block-intervals table source | rows | 10 | C55, C57, C80, C91, C99, C102, C133 | OK |
| block-intervals table source | rows | 94.56 | C60 | OK |
| block-intervals table source | rows | 94.36 | C62 | OK |
| block-intervals table source | rows | 16.85 | C61, C106 | OK |
| block-intervals table source | rows | 800 | C64 | OK |
| block-intervals table source | rows | 40 | C65, C89, C134 | OK |
| block-intervals table source | rows | 82.15 | C66 | OK |
| block-intervals table source | rows | 81.81 | C68 | OK |
| block-intervals table source | rows | 5.05 | C67 | OK |
| block-intervals table source | rows | 800 | C64 | OK |
| block-intervals table source | rows | 40 | C65, C89, C134 | OK |
| block-intervals table source | rows | 94.98 | C70 | OK |
| block-intervals table source | rows | 94.78 | C72 | OK |
| block-intervals table source | rows | 7.67 | C71 | OK |
| block-intervals table source | subtitle | 50,000 | C52, C74 | OK |
| block-intervals table source | subtitle | 20 | C2, C100, C132 | OK |
| block-count-sensitivity table source | headers | 95 | C30, C32, C47, C49, C60, C63, C70, C72, C73, C108, C122 | OK |
| block-count-sensitivity table source | headers | 93 | C124 | OK |
| block-count-sensitivity table source | rows | 2 | C28, C77, C116, C128 | OK |
| block-count-sensitivity table source | rows | 100 | C78 | OK |
| block-count-sensitivity table source | rows | 49.60 | C79 | OK |
| block-count-sensitivity table source | rows | 90.55 | C83 | OK |
| block-count-sensitivity table source | rows | 90.29 | C85 | OK |
| block-count-sensitivity table source | rows | 90.81 | C86 | OK |
| block-count-sensitivity table source | rows | 69.16 | C84 | OK |
| block-count-sensitivity table source | rows | 5 | C67, C88, C127 | OK |
| block-count-sensitivity table source | rows | 40 | C65, C89, C134 | OK |
| block-count-sensitivity table source | rows | 69.51 | C90 | OK |
| block-count-sensitivity table source | rows | 93.85 | C94 | OK |
| block-count-sensitivity table source | rows | 93.63 | C96 | OK |
| block-count-sensitivity table source | rows | 94.05 | C97 | OK |
| block-count-sensitivity table source | rows | 24.42 | C95 | OK |
| block-count-sensitivity table source | rows | 10 | C55, C57, C80, C91, C99, C102, C133 | OK |
| block-count-sensitivity table source | rows | 20 | C2, C100, C132 | OK |
| block-count-sensitivity table source | rows | 81.05 | C101 | OK |
| block-count-sensitivity table source | rows | 94.50 | C105 | OK |
| block-count-sensitivity table source | rows | 94.30 | C107 | OK |
| block-count-sensitivity table source | rows | 94.70 | C108 | OK |
| block-count-sensitivity table source | rows | 16.85 | C61, C106 | OK |
| block-count-sensitivity table source | title | 200 | C54, C76, C87, C98, C130 | OK |
| block-count-sensitivity table source | subtitle | 50,000 | C52, C74 | OK |
| block-count-sensitivity table source | footnote | 93 | C124 | OK |
| Incoming topic chart | topic iid | 2.58 | C23 | OK |
| Incoming topic chart | topic stratified | 2.50 | C24 | OK |
| Incoming topic chart | topic clustered | 3.81 | C25 | OK |
| Incoming topic chart | shuffled_topic iid | 2.57 | C40, C41, C46, C48 | OK |
| Incoming topic chart | shuffled_topic stratified | 2.57 | C40, C41, C46, C48 | OK |
| Incoming topic chart | shuffled_topic clustered | 2.64 | C42 | OK |
| Incoming topic chart | question count | 200 | C54, C76, C87, C98, C130 | OK |
| Spelled quantities | two-point / two percentage points | 2 | C77, C128 | OK |
| Spelled quantities | four answers | 4 | C129 | OK |
| Spelled quantities | four labels / topics | 4 | C129 | OK |
| Spelled quantities | ten blocks | 10 | C55, C99, C133 | OK |
| Spelled quantities | twenty articles | 20 | C2, C100, C132 | OK |
| Spelled quantities | forty blocks | 40 | C65, C89, C134 | OK |
| Spelled quantities | half the absolute probability | 31.503384126333835 | C7 | OK |
