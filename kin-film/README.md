# One hour in Blood with KIN

[Play the three-minute edition](../studies/blood/kin.mp4) · [Read the experiment](../studies/blood/README.md) · [Timed transcript](captions.tsv)

KIN is a synthetic female research narrator. The narration and illustrations explain measurements made with Blood 0.0.28. The animation itself runs on Blood 0.0.30.

| Start | What to watch |
|---|---|
| 0:00 | At minute 43, System A jumps. Is that a leak? |
| 0:20 | Sixteen calls divided between two workers |
| 0:40 | How one minute of work and rest was structured |
| 1:00 | Why correct answers and memory use are different questions |
| 1:20 | Idle resident memory relative to each machine’s first reading |
| 1:40 | A library cart illustrates reuse inside the process |
| 2:00 | How much of the increase could be released? |
| 2:20 | Thirty-two comparisons of the same workload with fewer cores |
| 2:40 | Practical checks and a proposed control experiment |

## Rebuild

From this folder, use Linux, Blood 0.0.30, Python 3.14 with PyGObject, Pycairo and librsvg, Liberation Sans, and FFmpeg with libx264. Choose a fresh output path.

```sh
blood check
blood lint
blood test
blood build -o film
python3 render.py ./film extended.mp4
```

Blood draws 4,320 frames. The renderer adds the official knot, timed text and the supplied voice track. Use the CSVs in the study to inspect the source observations. The time bars show 100 × (two-core time / four-core time − 1), rounded to half a percentage point for plotting. Bars run in CSV order. Medians use unrounded data. The worker and library illustrations are conceptual.
