# Fewer independent blocks at a fixed question budget

The decision rule was frozen in PLAN.md before scoring. Run `OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 TOKENIZERS_PARALLELISM=false python block-count-sensitivity/analyze.py` from the repository root. The script refuses to overwrite its output directory.

Input: 4,000 saved deterministic fresh-pool predictions. Equal-topic target: 0.8414269269510897. No model inference. Uniform independent block topics and replacement sampling within topics. Each test has 200 questions; vary the number of blocks (2, 5, 10). There are 50,000 simulated tests per arm, seed 20261026. `full/` contains raw topic draws, per-block correct counts, interval endpoints, and summary JSON with input hash and package versions.

The primary five-block arm achieved 93.846% block-t coverage (95% Monte Carlo CI 93.632–94.053%), within the frozen 93–97% tolerance. Two blocks failed: 90.554% (90.295–90.807%) despite mean width 69.158 points. Ten blocks replicated the earlier result: 94.500% (94.297–94.696%), mean width 16.850 points. Five-block mean width: 24.420 points. All item-Wilson arms failed the tolerance. These are conditional simulation results, not new evidence about the source population. The tolerance is approximate calibration, not proof of exactly 95% coverage.

Compute: 0.465 seconds inside analysis, peak RSS 119.875 MiB, at most two numerical-library threads. No GPU. Two blocks demonstrate that recognizing the independent unit does not alone guarantee calibration: a t interval has no exact coverage guarantee for this nonnormal block distribution.
