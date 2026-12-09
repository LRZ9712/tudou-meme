from datetime import datetime
from pathlib import Path
from meme_generator import add_meme
from meme_generator.utils import save_gif
from PIL import Image, ImageDraw
from PIL.Image import Image as IMG
from pil_utils import BuildImage

img_dir = Path(__file__).parent / "images"

def naiwaqizhu(images: list[BuildImage], texts, args):
    avatar_states = [[(110, 14, 62, 58, 0, True, False), (110, 14, 62, 58, 0, True, False), (105, 16, 62, 58, 0, True, False), (107, -2, 62, 58, 0, True, False), (110, 14, 62, 58, 0, True, False), (110, 14, 62, 58, 0, True, False), (108, 16, 62, 58, 0, True, False), (107, 3, 62, 58, 0, True, False), (109, 3, 62, 58, 0, True, False), (110, 14, 62, 58, 0, True, False), (106, 16, 62, 58, 0, True, False), (105, 1, 66, 67, 0, True, False), (108, 6, 62, 58, 0, True, False)], [(43, 177, 76, 76, 0, True, False), (43, 177, 76, 76, 0, True, False), (35, 159, 76, 76, 0, True, False), (38, 162, 76, 76, 0, True, False), (41, 182, 76, 76, 0, True, False), (37, 185, 76, 76, 0, True, False), (36, 164, 76, 76, 0, True, False), (32, 149, 76, 76, 0, True, False), (33, 169, 76, 76, 0, True, False), (40, 182, 76, 76, 0, True, False), (30, 163, 76, 76, 0, True, False), (29, 148, 76, 76, 0, True, False), (34, 172, 76, 76, 0, True, False)]]
    frames: list[IMG] = []
    for i in range(13):
        frame = BuildImage.open(img_dir / f"{i}.png")
        for n, avatar in enumerate(images):
            x, y, w, h, angle, circle, bottom = avatar_states[n][i]
            head = avatar.convert("RGBA").resize((w, h), keep_ratio=True)
            if circle:
                mask = Image.new("L", (w, h), 0)
                ImageDraw.Draw(mask).ellipse((0, 0, w - 1, h - 1), fill=255)
                head.image.putalpha(mask)
            head = head.rotate(angle, expand=True)
            if bottom:
                frame.paste(head, (x, y), below=True)
        for n, avatar in enumerate(images):
            x, y, w, h, angle, circle, bottom = avatar_states[n][i]
            if not bottom:
                head = avatar.convert("RGBA").resize((w, h), keep_ratio=True)
                if circle:
                    mask = Image.new("L", (w, h), 0)
                    ImageDraw.Draw(mask).ellipse((0, 0, w - 1, h - 1), fill=255)
                    head.image.putalpha(mask)
                head = head.rotate(angle, expand=True)
                frame.paste(head, (x, y), alpha=True)
        frames.append(frame.image)
    return save_gif(frames, 0.067)

add_meme(
    "naiwaqizhu",
    naiwaqizhu,
    min_images=2,
    max_images=2,
    keywords=["奶蛙骑猪"],
    date_created=datetime(2026, 11, 5),
    date_modified=datetime(2026, 11, 5),
)
