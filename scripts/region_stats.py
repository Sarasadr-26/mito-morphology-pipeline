"""Compare intensity statistics of the mitochondria channel across regions."""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, "src")
from image_io import load_image

path = Path("data/raw/hela/hela_prolongdiamond_dapi_tubulin-af488_mitochondria-af568_40x.czi")

print("Region | max  | 99th percentile | median")
for scene in range(4):
    stack, _ = load_image(path, channel=0, scene=scene)
    proj = stack.max(axis=0)
    print(f"Region {scene}: {(proj == 4095).sum()} saturated pixels")
    print(f"{scene:>6} | {proj.max():>4} | {np.percentile(proj, 99):>15.0f} | {np.median(proj):>6.0f}")

