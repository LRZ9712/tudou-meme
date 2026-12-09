from datetime import datetime
from pathlib import Path
from meme_generator import add_meme
from meme_generator.utils import save_gif
from PIL import Image, ImageDraw
from PIL.Image import Image as IMG
from pil_utils import BuildImage

img_dir = Path(__file__).parent / "images"

def zakouzakou(images: list[BuildImage], texts, args):
    avatar_states = [[(155, 36, 48, 44, 0, True, False), (151, 32, 58, 56, 0, True, False), (160, 32, 58, 56, 0, True, False), (158, 39, 58, 56, 0, True, False), (155, 40, 58, 56, 0, True, False), (155, 35, 58, 56, 0, True, False), (159, 38, 58, 56, 0, True, False), (160, 32, 58, 56, 0, True, False), (154, 34, 58, 56, 0, True, False), (156, 31, 58, 56, 0, True, False), (155, 30, 58, 56, 0, True, False), (157, 32, 58, 56, 0, True, False), (157, 35, 58, 56, 0, True, False), (149, 39, 62, 59, 0, True, False), (157, 38, 58, 56, 0, True, False), (151, 43, 58, 56, 0, True, False), (151, 44, 58, 56, 0, True, False), (153, 44, 58, 56, 0, True, False), (157, 39, 57, 52, 0, True, False), (158, 42, 58, 56, 0, True, False)], [(94, 47, 55, 52, 0, True, False), (94, 47, 52, 53, 0, True, False), (106, 44, 48, 51, 0, True, False), (94, 47, 54, 53, 0, True, False), (100, 52, 48, 51, 0, True, False), (103, 50, 48, 51, 0, True, False), (104, 49, 48, 51, 0, True, False), (102, 47, 48, 51, 0, True, False), (104, 50, 48, 51, 0, True, False), (99, 49, 48, 51, 0, True, False), (101, 49, 48, 51, 0, True, False), (101, 51, 48, 51, 0, True, False), (100, 53, 48, 51, 0, True, False), (99, 53, 48, 51, 0, True, False), (96, 48, 52, 51, 0, True, False), (100, 47, 49, 51, 0, True, False), (103, 58, 48, 51, 0, True, False), (105, 58, 45, 42, 0, True, False), (107, 55, 48, 51, 0, True, False), (107, 57, 48, 51, 0, True, False)], [(55, 63, 44, 42, 0, True, False), (55, 63, 44, 42, 0, True, False), (60, 67, 46, 47, 0, True, False), (55, 63, 46, 44, 0, True, False), (59, 65, 39, 39, 0, True, False), (64, 64, 37, 38, 0, True, False), (62, 64, 41, 35, 0, True, False), (66, 67, 39, 39, 0, True, False), (66, 72, 36, 33, 0, True, False), (65, 65, 35, 36, 0, True, False), (55, 63, 44, 42, 0, True, False), (55, 63, 39, 37, 0, True, False), (58, 72, 43, 38, 0, True, False), (58, 73, 40, 36, 0, True, False), (62, 72, 37, 35, 0, True, False), (58, 70, 39, 42, 0, True, False), (61, 72, 37, 36, 0, True, False), (61, 71, 44, 42, 0, True, False), (71, 74, 36, 36, 0, True, False), (55, 63, 44, 42, 0, True, False)], [(23, 74, 33, 36, 0, True, False), (23, 74, 33, 36, 0, True, False), (23, 74, 39, 38, 0, True, False), (23, 74, 27, 36, 0, True, False), (23, 74, 34, 37, 0, True, False), (23, 74, 39, 35, 0, True, False), (23, 74, 41, 37, 0, True, False), (23, 74, 37, 36, 0, True, False), (23, 74, 39, 35, 0, True, False), (23, 74, 41, 38, 0, True, False), (23, 74, 33, 36, 0, True, False), (23, 74, 40, 35, 0, True, False), (23, 74, 40, 36, 0, True, False), (23, 74, 33, 36, 0, True, False), (23, 74, 33, 36, 0, True, False), (23, 74, 33, 36, 0, True, False), (23, 74, 33, 36, 0, True, False), (30, 73, 38, 37, 0, True, False), (37, 67, 37, 33, 0, True, False), (23, 74, 33, 36, 0, True, False)]]
    frames: list[IMG] = []
    for i in range(20):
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
    "zakouzakou",
    zakouzakou,
    min_images=4,
    max_images=4,
    keywords=["杂口杂口"],
    date_created=datetime(2026, 11, 5),
    date_modified=datetime(2026, 11, 5),
)
