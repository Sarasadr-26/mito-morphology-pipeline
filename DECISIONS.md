# Decision Log

Every methodological choice, the alternatives considered, and why.

| Date | Decision | Alternatives considered | Why this one | Evidence |
|---|---|---|---|---|
| 2026-12-03 | Mitochondria = channel 0 (detector "Ch2-T1") | Trust channel names; trust file-name order | Channel names are detector labels, not dyes, so I verified by morphology: a perinuclear tubular network that excludes the nucleus, unlike filamentous tubulin (Ch 1) and round DAPI nuclei (Ch 2) | results/figures/channels.png |
| 2026-12-03 | Use max-intensity projection for v1 | Single best slice; full 3D analysis | Captures mitochondria at all depths; standard for 2D network analysis. Limitation: may merge objects that overlap in z | — |
| 2026-12-14 | Compare regions with statistics, not by eye | Visual comparison of panels | Each panel auto-scales its contrast; Region 1 looked dimmer but its 99th percentile (1452) is the highest. Region 1 contains saturated pixels (max = 4095, N = __ pixels) in one bright perinuclear clump; flagged for segmentation checks in Module 6 | scripts/region_stats.py, results/figures/regions.png |