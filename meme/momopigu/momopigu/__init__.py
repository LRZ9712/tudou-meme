from datetime import datetime
from math import ceil, cos, floor, radians, sin
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageOps
from meme_generator import add_meme
from meme_generator.utils import save_gif
from pil_utils import BuildImage

img_dir = Path(__file__).parent / "images"
avatar_states = [[[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0],[25.4000244140625,47.79998779296875,78,78,0,1,0,0]],[[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0],[139,30.199981689453125,78,78,0,1,0,0]]]
avatar_opacity = [1,1]


def paste_avatar(frame, avatar, state, opacity):
    x, y, width, height, angle, circle, flip, _ = state
    cx, cy = x + width / 2, y + height / 2
    c, s = cos(radians(angle)), sin(radians(angle))
    half_w = (abs(c) * width + abs(s) * height) / 2
    half_h = (abs(s) * width + abs(c) * height) / 2
    left, top = max(0, floor(cx - half_w)), max(0, floor(cy - half_h))
    right = min(frame.width, ceil(cx + half_w))
    bottom = min(frame.height, ceil(cy + half_h))
    if right <= left or bottom <= top or opacity <= 0:
        return
    head = avatar.resize((max(1, round(width)), max(1, round(height))), Image.Resampling.LANCZOS)
    if flip:
        head = ImageOps.mirror(head)
    if circle:
        mask = Image.new("L", head.size)
        ImageDraw.Draw(mask).ellipse((0, 0, head.width - 1, head.height - 1), fill=255)
        head.putalpha(ImageChops.multiply(head.getchannel("A"), mask))
    if opacity < 1:
        head.putalpha(head.getchannel("A").point(lambda alpha: round(alpha * opacity)))

    # Map the output pixels back to the unrotated avatar around its center.
    dx, dy = left - cx, top - cy
    sx, sy = head.width / width, head.height / height
    patch = head.transform(
        (right - left, bottom - top),
        Image.Transform.AFFINE,
        (c * sx, s * sx, head.width / 2 + (c * dx + s * dy) * sx,
         -s * sy, c * sy, head.height / 2 + (-s * dx + c * dy) * sy),
        Image.Resampling.BICUBIC,
    )
    frame.alpha_composite(patch, (left, top))


def generate(images: list[BuildImage], texts, args):
    avatars = [avatar.image.convert("RGBA") for avatar in images]
    frames = []
    for i in range(24):
        with Image.open(img_dir / f"{i}.png") as source:
            background = source.convert("RGBA")
        frame = Image.new("RGBA", background.size)
        for j, avatar in enumerate(avatars):
            state = avatar_states[j][i]
            if state[-1]:
                paste_avatar(frame, avatar, state, avatar_opacity[j])
        frame.alpha_composite(background)
        for j, avatar in enumerate(avatars):
            state = avatar_states[j][i]
            if not state[-1]:
                paste_avatar(frame, avatar, state, avatar_opacity[j])
        frames.append(frame)
    return save_gif(frames, 0.0667)


add_meme(
    "momopigu",
    generate,
    min_images=2,
    max_images=2,
    keywords=["屁股"],
    date_created=datetime(2026, 11, 27),
    date_modified=datetime(2026, 11, 27),
)
