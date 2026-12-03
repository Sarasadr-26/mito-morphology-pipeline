# Mitochondrial Morphology Pipeline

**Question:** Can mitochondrial network shape, measured automatically from fluorescence images, distinguish drug-treated cells from controls?

🚧 In development. v1.0 target: December 31, 2026.

## Approach
A pipeline I am building myself in Python (scikit-image): load → preprocess → segment → skeletonize → extract features → validate → model. Published tools (MiNA, Cellpose) serve as benchmarks.

**Progress:** ✅ `load_image` · ✅ mitochondria channel identified (see [`DECISIONS.md`](DECISIONS.md)) · ⏳ `preprocess`

![Channels](results/figures/channels.png)
*Ch 0: mitochondria (TOM20) · Ch 1: microtubules · Ch 2: nuclei (DAPI)*

## Data
Not stored here. Download the HeLa confocal stack (Peredo, 2025, CC BY 4.0) from [doi:10.5281/zenodo.17235949](https://doi.org/10.5281/zenodo.17235949) and place it in `data/raw/hela/`.

## Run
```bash
conda env create -f environment.yml
conda activate mito-image
python scripts/show_channels.py
```