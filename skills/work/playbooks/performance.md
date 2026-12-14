# Performance

1. Settle beforehand: the metric, the target value and from which difference on it counts.
2. Build a repeatable measurement. Both sides run as in production (release build, flags, data, caches), at least 5 runs each, alternating A and B. Errors and the work actually done are counted too.
3. Find the bottleneck with a profiler or counters, not by reading code.
4. Change one thing, measure again. If it brings nothing beyond the noise, revert it.
5. Rule out that the number measures something else: errors, cache, skipped work.
6. Applies to every number: Explain the Number. Report before and after with number of runs, median, range and bottleneck. A gap within the spread is not a measurable difference.
