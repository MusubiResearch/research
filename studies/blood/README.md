# One hour in Blood

Musubi Research · 1 January 2027 · [Three minutes with KIN](kin.mp4) · [48-second film](blood.mp4) · [Application survey](ecosystem.md)

What stays in memory when a program stops working between bursts? Two Linux x86-64 systems ran the same Blood 0.0.28 release library from a Python harness. Each used two workers on two distinct physical cores. We sampled the whole process at rest.

## The hour

Every minute contained four ten-second work windows and twenty seconds of rest. Work alternated between 4,096 and 262,144 integers per call. We switched the starting size each minute. A batch divided 16 calls between the workers, alternating preallocation by batch. The expected sum was `8 × n × (3n − 1) + 1`. A wrong result or a pending trap would fail the run.

All 625,911 batches returned the expected result. The [120 minute observations](minutes.csv) include counts of small and large batches and idle resident memory in KiB. The final column below comes from a separate reading after one glibc malloc_trim(0) call, outside the hour.

| System | Batches | First rest | Last rest | After trim |
|---|---:|---:|---:|---:|
| A | 322,349 | 26,512 | 28,788 | 26,632 |
| B | 303,562 | 26,872 | 26,900 | 24,716 |

At minute 43, A reached 28,800 KiB. It finished 12 KiB below that reading. A trim returned 2,156 KiB, leaving 120 KiB above its first rest. B ended 28 KiB above its first rest before the trim. Its subsequent drop below baseline shows why a trim cannot tell us exactly which allocations caused growth.

These readings support allocator retention as one contributor. They include Python and loaded libraries. One hour cannot rule out a slower leak. A useful control would repeat the schedule without calling Blood. The two systems had different power and background conditions, so batch counts alone cannot rank the machines.

## What else we measured

The following observations summarize the other seven lab records. Only the contention comparison and minute series include row-level data in this publication.

1. **Host scheduling.** System A finished sooner with one host worker and B with four. Background load differed.
2. **Native pool.** Four workers produced 2.22–2.71 times the throughput of one in the tested series. Repeating the four-worker trial reversed the median ranking of the hosts.
3. **Task implementation.** Against a POSIX thread comparison, small single-worker batches took 15.5–21.9% less time in Blood. Large four-worker batches took 10.9–14.7% longer on A. B stayed within 2.5%.
4. **Dispatch.** Single-worker dispatch overhead was 34–47 ns against a direct control. The measured dispatch difference alone could not account for the larger slowdown.
5. **Contention.** Four workers ran 64 calls of 262,144 integers each with preallocation. We compared four allowed cores with two. Each system had eight paired rounds, followed by a reverse-order repeat. All [32 paired rounds](contention.csv) slowed. The median of 100 × (two-core time / four-core time − 1) was 79.1% on A and 66.9% on B. The two-core case used a separate process. Background activity and order may influence the effect size.
6. **Portability.** The controls for an ARM64 test kit ran on x86-64. Physical ARM64 performance remains unmeasured.
7. **Allocation and compiler.** At 262,144 integers, reserving capacity reduced allocation count from 17 to one. Four workers beat eight on four available cores. Clang emitted a loop optimization warning, which limits confidence in generalizing these results.

## How to read the evidence

Run `python3 verify.py` from the repository root to recalculate counts, chart inputs and contention results. This checks the published observations. It does not rerun the workload or independently verify every sum. The [Blood 0.0.30 release](https://github.com/anomalyco/blood/releases/tag/v0.0.30) postdates the experimental toolchain. We used that newer compiler for the animation. Its performance remains a separate question.
