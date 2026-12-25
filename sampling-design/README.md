# Sampling design follow-up

The frozen hypotheses, estimands and decision rules are in [PLAN.md](../PLAN.md). This analysis uses saved predictions, without new inference. Run with Python, NumPy, SciPy and Matplotlib:

```sh
OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 TOKENIZERS_PARALLELISM=false python sampling-design/analyze.py
```

Use `--pilot` for a separate small timing check. The script validates prediction IDs and labels and records SHA-256 input hashes and package versions. `summary.json` contains the publishable results; compressed NPZ files contain bootstrap statistics and simulated correct counts. Simulated tests reuse empirical predictions: they are not new articles or model runs. Confidence intervals for topic effects condition on four fixed topics. Saved-data reproduction is independent of the historical inference environment; the older inference scripts are not a clean-room reproduction guarantee.
