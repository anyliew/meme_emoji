from datetime import datetime
from pathlib import Path
from PIL.Image import Image as IMG
from pil_utils import BuildImage
from meme_generator import add_meme
from meme_generator.utils import save_gif

img_dir = Path(__file__).parent / "images"

total_frames = 36
position = (46, 226)
size = (227, 227)

def deekseep_rotate(images: list[BuildImage], texts, args):
    user_img = images[0].convert("RGBA")
    frames = []
    for i in range(1, total_frames + 1):
        frame = BuildImage.open(img_dir / f"{i}.png").convert("RGBA")
        new_frame = BuildImage.new("RGBA", frame.size)
        user_head = user_img.resize(size)
        new_frame.paste(user_head, position, alpha=True)
        new_frame.paste(frame, (0, 0), alpha=True)
        frames.append(new_frame.image)
    return save_gif(frames, 0.02)

add_meme(
    "deekseep_rotate",
    deekseep_rotate,
    min_images=1,
    max_images=1,
    keywords=["尾巴旋转"],
    date_created=datetime(2026, 12, 15),
    date_modified=datetime(2026, 12, 15),
)