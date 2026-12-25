# Intervals for independent topic blocks

This extends the completed sampling-design analysis with a tested interval remedy. The dated frozen design is in ../PLAN.md. No additional model inference is performed.

Run `python block-intervals/analyze.py --pilot`, then `python block-intervals/analyze.py` with NumPy and SciPy installed. Outputs are deliberately exclusive: an existing output directory causes failure rather than overwriting results. The script fixes numerical threads to two. `render.py OUTPUT.png` renders the result table using the shared table renderer.

Each block independently draws one of four topics uniformly, then draws twenty Bernoulli outcomes at that topic's saved accuracy. This is exactly replacement sampling of correctness from the empirical topic pool. Repeated topics do not make separately drawn blocks dependent. The block interval uses the sample SD of block accuracies divided by sqrt(number of blocks), with Student-t degrees of freedom equal to blocks minus one. Endpoints are clipped to [0,1].

Full outputs: `full/summary.json`, raw topic choices, block correct counts and interval endpoints in `full/*_raw.npz`, and `full/block_interval_table.png`. Input hash and versions are saved. Original predictions and earlier results are unchanged.

Results: for 200 questions, item Wilson coverage 80.680% [80.332,81.024] versus block Student-t 94.562% [94.360,94.757]; mean widths 10.002 versus 16.855 points. For 800 questions, coverage 82.146% [81.808,82.479] versus 94.978% [94.783,95.166]; widths 5.047 versus 7.672 points. Brackets are 95% Monte Carlo Wilson intervals based on 50,000 simulated tests per size. The block method passes the frozen 93–97% coverage rule at both sizes.

Pilot: 200 tests per size, 0.023 seconds calculation, 100.6 MiB peak RSS. Full: 1.063 seconds calculation, 157.5 MiB peak RSS; both exclude interpreter/import startup from timing and ran under the shared memory cap. These simulations condition on 4,000 saved predictions and four topics; they add no evidence about unseen articles, tasks or naturally occurring clusters. The rule is a conditional coverage tolerance, not a universal validity claim.
