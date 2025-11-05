import cv2
import numpy as np
from PIL import Image
from io import BytesIO


def dodgeV2(image, mask):
    # Safe divide for pencil sketch effect
    return cv2.divide(image, 255 - mask, scale=256)


def image_to_sketch_bytes(path: str) -> bytes:
    """Read image from path and return PNG bytes of pencil-sketch version.

    This uses a classic dodge blend (grayscale -> invert -> blur -> dodge).
    """
    img = cv2.imread(path)
    if img is None:
        raise ValueError("Unable to read image at path: %s" % path)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    inv = 255 - gray
    # larger kernel for smoother pencil look
    blur = cv2.GaussianBlur(inv, (21, 21), sigmaX=0, sigmaY=0)
    sketch = dodgeV2(gray, blur)

    # Convert single-channel to PIL Image and return PNG bytes
    pil = Image.fromarray(sketch)
    buf = BytesIO()
    pil.save(buf, format='PNG')
    return buf.getvalue()
