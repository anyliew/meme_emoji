from datetime import datetime
from pathlib import Path
from PIL.Image import Image as IMG
from pil_utils import BuildImage
from meme_generator import add_meme
from meme_generator.utils import save_gif

img_dir = Path(__file__).parent / "images"

positions = [
    (128, 65), (128, 64), (127, 64), (128, 64), (128, 64),
    (128, 64), (129, 65), (156, 79), (143, 59), (134, 59),
    (131, 64), (124, 68), (120, 71), (119, 67), (121, 60),
    (120, 61), (120, 64), (119, 65), (119, 65), (118, 62),
    (118, 62)
]

sizes = [
    (54, 54), (54, 54), (54, 54), (54, 54), (54, 54),
    (54, 54), (54, 54), (54, 54), (54, 54), (54, 54),
    (54, 54), (54, 54), (54, 54), (54, 54), (54, 54),
    (54, 54), (54, 54), (54, 54), (54, 54), (54, 54),
    (54, 54)
]

def nailoong_snowballs(images: list[BuildImage], texts, args):
    user_img = images[0].convert("RGBA")
    frames = []
    idx = 0
    for i in range(1, 23):
        frame = BuildImage.open(img_dir / f"{i}.png").convert("RGBA")
        if i == 9:
            frames.append(frame.image)
            continue
        new_frame = BuildImage.new("RGBA", frame.size)
        user_head = user_img.resize(sizes[idx])
        new_frame.paste(user_head, positions[idx], alpha=True)
        new_frame.paste(frame, (0, 0), alpha=True)
        frames.append(new_frame.image)
        idx += 1
    return save_gif(frames, 0.06)

add_meme(
    "nailoong_snowballs",
    nailoong_snowballs,
    min_images=1,
    max_images=1,
    keywords=["扔雪球", "奶龙扔雪球"],
    date_created=datetime(2026, 12, 15),
    date_modified=datetime(2026, 12, 15),
)