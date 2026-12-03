"""Show a max-intensity projection of each channel side by side."""
import sys
from pathlib import Path
import matplotlib.pyplot as plt

sys.path.insert(0, "src")            #  find your image_io.py
from image_io import load_image

path = Path("data/raw/hela/hela_prolongdiamond_dapi_tubulin-af488_mitochondria-af568_40x.czi")

fig, axes = plt.subplots(1, 3, figsize=(15, 5))
for ch in range(3):
    
    stack, pixel_size_um = load_image(path, channel=ch)
    
    projection = stack.max(axis=0)
    
    axes[ch].imshow(projection, cmap="gray")
    
    axes[ch].set_title(f"Channel {ch}")
    axes[ch].axis("off")
    

plt.tight_layout()

plt.savefig("results/figures/channels.png", dpi=300, bbox_inches="tight")
plt.show()

#fig, axes = plt.subplots(4, 3, figsize=(12, 16))
#for scene in range(4):
#    for ch in range(3):

#        stack, pixel_size_um = load_image(path, channel=ch, scene=scene)
#        projection = stack.max(axis=0)
#        axes[scene, ch].imshow(projection, cmap="gray")
#        axes[scene, ch].set_title(f"Region {scene} · Ch {ch}")
#        axes[scene, ch].axis("off")

#plt.tight_layout()
#plt.savefig("results/figures/regions.png", dpi=300, bbox_inches="tight")
#plt.show()