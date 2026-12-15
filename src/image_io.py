"""Image loading utilities."""
from pathlib import Path
from bioio import BioImage


def load_image(path, channel, scene=0, verbose=False):
    """Load one channel of one region of a microscopy image.

    Parameters
    ----------
    path : str or Path
        Path to the image file (.czi).
    channel : int
        Channel index (0 = mitochondria in the HeLa file).
    scene : int, optional
        Region index (default 0 = first region).
    verbose : bool, optional
        If True, print the file's scenes, dimensions and channels.

    Returns
    -------
    stack : numpy array, shape (z, y, x)
    pixel_size_um : float, pixel size in x (micrometres)
    """
    img = BioImage(path)

    if verbose:
        print("Scenes:", img.scenes)
    img.set_scene(scene)

    if verbose:
        print("Dimensions:", img.dims)
        print("Channels:", img.channel_names)

    stack = img.get_image_data("ZYX", C=channel, T=0)
    pixel_size_um = img.physical_pixel_sizes.X

    return stack, pixel_size_um


if __name__ == "__main__":
    path = Path("data/raw/hela/hela_prolongdiamond_dapi_tubulin-af488_mitochondria-af568_40x.czi")
    stack, px = load_image(path, channel=0, verbose=True)

    print("Stack shape:", stack.shape,
          "Stack dtype:", stack.dtype,
          "Stack min:", stack.min(),
          "Stack max:", stack.max(),
          "Pixel size (um):", px)