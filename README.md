# Musubi Research

Open research notes, measurements and films from [Musubi Research](https://musubiresearch.com). Each study keeps the observations, interpretation and limits together.

## 01 · One hour in Blood

[Three-minute study with KIN](studies/blood/kin.mp4) · [Chapters, transcript and film source](kin-film/README.md)

[![One hour in Blood. Two Linux systems, the same workload.](studies/blood/poster.webp)](studies/blood/blood.mp4)

[Watch the 48-second narrated film](studies/blood/blood.mp4) · [Read the study](studies/blood/README.md) · [Explore 24 projects](studies/blood/ecosystem.md)

One machine held on to an extra 2,276 KiB after an hour. A single allocator trim released 2,156 KiB. We looked at what this tells us about memory, what changes when four workers share two cores, and how much of an application Blood can handle.

- [Minute samples](studies/blood/minutes.csv) and [paired timing samples](studies/blood/contention.csv)
- [Check the published numbers](verify.py) with `python3 verify.py` from the repository root.
- [Film source](film/main.blood) and [render instructions](film/README.md)

The two labels remain consistent across datasets. We omit hostnames, local paths, network details and unrelated machine telemetry. To report an error, open an issue with the study name, row or source link, and the expected result.
