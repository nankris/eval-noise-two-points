# Optional timing executable unavailable

**What/evidence:** The initial full-analysis launch requested `/usr/bin/time`, which was absent. The launcher exited with status 127 before starting Python; no full results were written.

**Impact:** No predictions or analysis results were affected. This was a failed launch, not a failed experiment.

**Fix/status:** Repeated the same frozen analysis without the optional external timing executable. The script records its calculation time using Python's monotonic clock. The memory-capped execution completed successfully; no measured peak-RAM claim is made.
