"""Image loading utilities."""
from pathlib import Path
from bioio import BioImage


def load_image(path, channel, scene=0):
    """Load one channel of a microscopy image."""
    img = BioImage(path)

    print("Scenes:", img.scenes)
    img.set_scene(scene)

    print("Dimensions:", img.dims)
    print("Channels:", img.channel_names)

    stack = img.get_image_data("ZYX", C=channel, T=0)
    pixel_size_um = img.physical_pixel_sizes.X

    return stack, pixel_size_um

if __name__ == "__main__":
    path = Path("data/raw/hela/hela_prolongdiamond_dapi_tubulin-af488_mitochondria-af568_40x.czi")
    stack, px = load_image(path, channel=0)
    
    print ("Stack shape:", stack.shape, 
           "Stack dtype:", stack.dtype, 
           "Stack min:", stack.min(), 
           "Stack max:", stack.max(), 
           "Pixel size (um):", px)