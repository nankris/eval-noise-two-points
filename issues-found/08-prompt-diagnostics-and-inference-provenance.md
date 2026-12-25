# Prompt diagnostics and inference provenance

**What:** The claimed chronology “before any test-pool prediction” is too strong. `scripts/diagnose.py` loads the first 40 test-pool items and examines labels and prompt variants. Later diagnostics use 60 training examples. The repository does not provide sufficient immutable diagnostic output to reconstruct the complete selection chronology.

**Impact:** The small-model prompt was not established in a fully test-blind development workflow. Reordering the article, changing the assistant prefill, and changing answer-token whitespace together do not isolate an option-order causal effect. Pretraining contamination is unknown, not established.

**Further evidence:** `scripts/evaluate_corrected.py` depends on local model files and has incomplete revision/configuration checks on resume; the historical package records differ across runs. Saved predictions support analysis reproduction, not a guarantee of identical clean-room inference. Model-size comparisons also mix precision and unequal prompt development.

**Fix/status:** The publishable post discloses test exposure, calls the prompt fix a combined change, and avoids model-size conclusions. The follow-up validates IDs, labels, correctness and input hashes. New inference and clean-room inference validation are outside this saved-data follow-up; historical files are preserved.
