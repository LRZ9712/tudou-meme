from datetime import datetime
from pathlib import Path
from meme_generator import add_meme
from meme_generator.utils import save_gif
from PIL import Image, ImageDraw
from PIL.Image import Image as IMG
from pil_utils import BuildImage

img_dir = Path(__file__).parent / "images"

def milkking(images: list[BuildImage], texts, args):
    avatar_states = [[(102, 51, 75, 80, 0, True, False), (102, 51, 75, 80, 0, True, False), (98, 91, 75, 80, 0, True, False), (104, 95, 75, 80, 0, True, False), (106, 91, 75, 80, 0, True, False), (116, 51, 75, 80, 0, True, False), (117, 40, 75, 80, 0, True, False), (119, 32, 75, 80, 0, True, False), (116, 29, 75, 80, 0, True, False), (110, 27, 75, 80, 0, True, False), (108, 43, 75, 80, 0, True, False), (93, 52, 75, 80, 0, True, False), (63, 45, 75, 80, 0, True, False), (69, 48, 75, 80, 0, True, False), (78, 55, 75, 80, 0, True, False), (94, 42, 75, 80, 0, True, False), (98, 35, 75, 80, 0, True, False), (106, 35, 75, 80, 0, True, False), (104, 36, 75, 80, 0, True, False), (106, 38, 75, 80, 0, True, False), (106, 38, 75, 80, 0, True, False), (106, 38, 75, 80, 0, True, False), (106, 38, 75, 80, 0, True, False), (106, 38, 75, 80, 0, True, False)]]
    frames: list[IMG] = []
    for i in range(24):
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
    "milkking",
    milkking,
    min_images=1,
    max_images=1,
    keywords=["奶王"],
    date_created=datetime(2026, 11, 5),
    date_modified=datetime(2026, 11, 5),
)
