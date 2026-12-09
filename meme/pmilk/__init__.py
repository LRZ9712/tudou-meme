from datetime import datetime
from math import ceil, cos, floor, radians, sin
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageOps
from meme_generator import add_meme
from meme_generator.utils import save_gif
from pil_utils import BuildImage

img_dir = Path(__file__).parent / "images"
avatar_states = [[[101.9000244140625,63.70002746582031,32.5999755859375,31,8.585432772549552,1,0,0],[100.29998779296875,60.50006103515625,32.5999755859375,31,8.585432772549552,1,0,0],[92.78125822832756,40.53618641510312,32.5999755859375,24.55228165435535,8.585432772549552,1,0,0],[81.9011171840323,18.9001415391808,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[81.9011171840323,18.9001415391808,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[81.9011171840323,18.9001415391808,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[81.9011171840323,39.70012933214955,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[94.70110497700105,62.10015374621205,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[107.5010927699698,62.90012628039174,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[109.1010683559073,49.30015069445424,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[109.1010683559073,49.30015069445424,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[111.5010927699698,51.70011407336049,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[97.90105614887605,63.70011407336049,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[101.1010683559073,62.10010796984486,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[101.90105614887605,58.10010796984486,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[113.1010683559073,50.9001415391808,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[115.50103173481355,56.500147642696426,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[105.9009951137198,60.500147642696426,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[105.9009951137198,60.500147642696426,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[109.9009951137198,62.10015374621205,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[109.9009951137198,62.10015374621205,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[109.10100732075105,58.90015679796986,32.5999755859375,30.984542141108193,8.585432772549552,1,0,0],[96.26004490608828,44.246032974116986,39.9131947241445,30.984542141108193,8.585432772549552,1,0,0],[87.46005711311953,25.046020767085736,39.9131947241445,30.984542141108193,8.585432772549552,1,0,0],[88.26010594124453,37.046020767085736,39.9131947241445,30.984542141108193,8.585432772549552,1,0,0],[92.26010594124453,58.645996353023236,39.9131947241445,30.984542141108193,8.585432772549552,1,0,0],[102.9267726079112,63.979329686356564,39.9131947241445,30.984542141108193,8.585432772549552,1,0,0]]]
avatar_opacity = [1]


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
    for i in range(27):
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
    "pmilk",
    generate,
    min_images=1,
    max_images=1,
    keywords=["奶警"],
    date_created=datetime(2026, 11, 27),
    date_modified=datetime(2026, 11, 27),
)
