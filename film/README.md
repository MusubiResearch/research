# Rendering One hour in Blood

Blood 0.0.30 computes the timeline, easing, chart paths, labels and all 1,152 SVG frames. The Python wrapper places the Musubi mark, calls librsvg to rasterize each frame and pipes PNGs to FFmpeg. An original synthetic narrator explains the experiment. The timed captions in `captions.tsv` are burned into the film. The input recording is `narration.wav`. The [study](../studies/blood/README.md) contains the text equivalent.

Run in this folder on Linux with Blood 0.0.30, Python 3, rsvg-convert, Liberation Sans and FFmpeg with libx264. Choose a fresh output filename.

```sh
blood check
blood lint
blood test
blood build -o film
python3 render.py ./film one-hour.mp4
```

The chart uses 60 observations per system. Its vertical axis shows the change in KiB from each first rest. The output is 1280 × 720 at 24 fps. Rasterization and font versions can change the encoded bytes.
