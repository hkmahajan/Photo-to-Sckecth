import os
from PIL import Image
from utils.sketch import image_to_sketch_bytes


def test_image_to_sketch_creates_bytes(tmp_path):
    # create a simple test image
    p = tmp_path / "input.png"
    img = Image.new('RGB', (64, 64), color=(120, 200, 150))
    img.save(p)

    data = image_to_sketch_bytes(str(p))
    assert isinstance(data, (bytes, bytearray))
    assert len(data) > 100
