from datetime import datetime
from math import ceil, cos, floor, radians, sin
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageOps
from meme_generator import add_meme
from meme_generator.utils import save_gif
from pil_utils import BuildImage

img_dir = Path(__file__).parent / "images"
avatar_states = [[[71.70775708439344,58.7453981823117,122.70457499305192,124.55635568754033,0,1,0,0],[68.93006838277132,63.37483225864318,122.70457499305192,124.55635568754033,0,1,0,0],[68.93006838277132,63.37483225864318,122.70457499305192,124.55635568754033,0,1,0,0],[74.48537514645751,63.37483225864318,122.70457499305192,124.55635568754033,0,1,0,0],[80.96655459749837,68.93013902232934,122.70457499305192,124.55635568754033,0,1,0,0],[75.41124783381218,68.93013902232934,122.70457499305192,124.55635568754033,0,1,0,0],[69.85594107012602,68.93013902232934,122.70457499305192,124.55635568754033,0,1,0,0],[71.70775708439345,67.07837598773045,122.70457499305192,124.55635568754033,0,1,0,0],[77.26313448763767,66.15245032070723,122.70457499305192,124.55635568754033,0,1,0,0],[80.04075254970175,66.15245032070723,122.70457499305192,124.55635568754033,0,1,0,0],[75.41131847337027,69.8559940497945,122.70457499305192,124.55635568754033,0,1,0,0],[73.5595730986609,74.48542812612601,122.70457499305192,124.55635568754033,0,1,0,0],[76.33726180028302,74.48542812612601,122.70457499305192,124.55635568754033,0,1,0,0],[80.04082318925981,72.63361211185858,122.70457499305192,124.55635568754033,0,1,0,0],[77.2631344876377,72.63361211185858,122.70457499305192,124.55635568754033,0,1,0,0],[70.78195503659686,76.33715584094585,122.70457499305192,124.55635568754033,0,1,0,0],[70.78195503659686,76.33715584094585,122.70457499305192,124.55635568754033,0,1,0,0],[77.2631344876377,72.63364743163757,122.70457499305192,124.55635568754033,0,1,0,0],[71.70782772395154,65.22655997346298,122.70457499305192,124.55635568754033,0,1,0,0]]]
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
    for i in range(19):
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
    "naipi",
    generate,
    min_images=1,
    max_images=1,
    keywords=["奶屁"],
    date_created=datetime(2026, 11, 27),
    date_modified=datetime(2026, 11, 27),
)
