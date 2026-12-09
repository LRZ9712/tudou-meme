from datetime import datetime
from pathlib import Path
from meme_generator import add_meme
from meme_generator.utils import save_gif
from PIL import Image, ImageDraw
from PIL.Image import Image as IMG
from pil_utils import BuildImage

img_dir = Path(__file__).parent / "images"

def tuisang(images: list[BuildImage], texts, args):
    avatar_states = [[(24, -55, 227, 236, 0, True, False), (34, -50, 220, 221, 0, True, False), (39, -49, 210, 226, 0, True, False), (58, -42, 197, 213, 0, True, False), (74, -44, 170, 198, 0, True, False), (92, -21, 153, 157, 0, True, False), (90, -16, 148, 154, 0, True, False), (94, -25, 149, 155, 0, True, False), (101, -30, 139, 158, 0, True, False), (98, -27, 146, 142, 0, True, False), (94, -45, 141, 150, 0, True, False), (99, -20, 123, 129, 0, True, False), (97, -23, 126, 130, 0, True, False), (95, -24, 129, 139, 0, True, False), (96, -33, 130, 142, 0, True, False), (98, -24, 122, 138, 0, True, False), (99, -20, 123, 126, 0, True, False), (100, -26, 122, 139, 0, True, False), (103, -28, 118, 141, 0, True, False), (102, -31, 132, 146, 0, True, False), (96, -38, 127, 148, 0, True, False), (99, -18, 130, 133, 0, True, False), (105, -19, 130, 133, 0, True, False), (99, -18, 133, 135, 0, True, False), (99, -18, 135, 130, 0, True, False), (99, -18, 136, 130, 0, True, False), (99, -18, 130, 133, 0, True, False), (99, -18, 130, 133, 0, True, False), (100, -18, 134, 143, 0, True, False), (101, -3, 130, 133, 0, True, False), (101, -3, 135, 134, 0, True, False), (102, -7, 128, 135, 0, True, False), (109, -14, 123, 133, 0, True, False), (109, -14, 123, 133, 0, True, False), (113, -25, 123, 133, 0, True, False), (113, -23, 123, 133, 0, True, False), (118, -21, 123, 133, 0, True, False), (118, -19, 123, 133, 0, True, False), (119, -14, 123, 133, 0, True, False), (119, -14, 123, 133, 0, True, False), (118, -12, 123, 133, 0, True, False), (117, -15, 123, 133, 0, True, False), (118, -25, 123, 133, 0, True, False), (109, -25, 123, 133, 0, True, False), (107, -26, 123, 133, 0, True, False), (108, -29, 123, 133, 0, True, False), (102, -26, 123, 133, 0, True, False), (105, -26, 123, 133, 0, True, False), (105, -26, 123, 133, 0, True, False), (110, -22, 123, 133, 0, True, False), (110, -22, 123, 133, 0, True, False), (110, -22, 123, 133, 0, True, False), (112, -32, 123, 133, 0, True, False), (121, -26, 123, 133, 0, True, False), (122, -27, 123, 133, 0, True, False), (120, -24, 123, 133, 0, True, False), (120, -24, 123, 133, 0, True, False), (120, -24, 123, 133, 0, True, False), (116, -22, 123, 133, 0, True, False), (116, -24, 123, 133, 0, True, False), (114, -23, 123, 133, 0, True, False), (108, -21, 123, 133, 0, True, False), (108, -18, 123, 133, 0, True, False), (102, -17, 123, 133, 0, True, False), (104, -14, 123, 133, 0, True, False)]]
    frames: list[IMG] = []
    for i in range(65):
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
    "tuisang",
    tuisang,
    min_images=1,
    max_images=1,
    keywords=["推搡"],
    date_created=datetime(2026, 11, 5),
    date_modified=datetime(2026, 11, 5),
)
