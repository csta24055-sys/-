# UNTESTED / not executed (with reasons)
- 299 of the 983 compatible planned worlds (W1): batch stopped by the 2-hour background limit; unexecuted rows are marked NOT_RUN in `WORLD_RESULTS.csv`. Reproduce with `python3 lab/worlds.py run lab/WORLDS_1024.jsonl w1 budget=1e8` (resumes from the cache).
- W1 at a Node-realistic budget (1e9+ ops): not run for the full plan (≈10× the CPU); done only for the divide-and-concur parent and its children.
- High-precision (long double) worlds beyond W1; multi-scale decomposition beyond the window schedule.
