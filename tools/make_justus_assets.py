# -*- coding: utf-8 -*-
"""Prepare resized, compressed evidence images and thumbnails for the Justus follow-up artifacts.

Source images remain untouched under research/justus/evidence_*/.
Outputs are written under site/assets/docs and site/assets/thumbs.
"""
import os
from PIL import Image

ROOT = r"C:\Users\Quinn\HancockFamilyHistory"
SITE = os.path.join(ROOT, "site", "assets")
H = "research/justus/evidence_hungary/crops/"
A = "research/justus/evidence_america/"

# (destination relative to site/assets, max dimension, JPEG quality, list of source crops to stack vertically)
JOBS = [
    ("docs/justus_1950_census_seattle_household.jpg", 1800, 86,
     [A + "1950census_WA_ED40-274_sheet75_Justus_household_crop.jpg"]),
    ("docs/justus_1950_census_seattle_full.jpg", 2400, 80,
     [A + "1950census_WA_094862-0024_full.jpg"]),
    ("docs/george_r_justus_obituary_1995.jpg", 1200, 92,
     [A + "findagrave_304447471_george_justus_photo.png"]),
    ("docs/justus_birth_1913_hogyesz_entry94.jpg", 1800, 88,
     [A + "HU_civil_birth_1913_Gyorgy_Jusztus_Hogyesz_entry94_crop.jpg"]),
    ("docs/justus_marriage_1912_hogyesz_entry34.jpg", 1900, 86,
     [A + "HU_civil_marriage_1912_entry34_crop.jpg"]),
    ("docs/justus_birth_1918_pecs_entry124.jpg", 1700, 88,
     [A + "HU_civil_birth_1918_Jozsef_entry124_crop.jpg"]),
    ("docs/rafael_friedenthal_death_1913_kecskemet.jpg", 1700, 84,
     [H + "1913_death_Kecskemet_e1028_left.jpg", H + "1913_death_Kecskemet_e1028_right.jpg"]),
    ("docs/justus_ferenc_marriage_1940_budapest.jpg", 1500, 86,
     [H + "1940_marriage_Budapest_e1644_left.jpg"]),
    ("docs/benedek_goitein_death_1921_budapest.jpg", 1700, 84,
     [H + "1921_death_Budapest_e1202_left.jpg", H + "1921_death_Budapest_e1202_right.jpg"]),
]


def to_rgb(im):
    if im.mode == "RGB":
        return im
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[-1])
        return bg
    return im.convert("RGB")


def resize_to(im, max_dim):
    w, h = im.size
    scale = min(1.0, max_dim / float(max(w, h)))
    if scale < 1.0:
        im = im.resize((max(1, int(round(w * scale))), max(1, int(round(h * scale)))), Image.LANCZOS)
    return im


def stack_vertical(images, gap=16):
    if len(images) == 1:
        return images[0]
    width = max(im.width for im in images)
    height = sum(im.height for im in images) + gap * (len(images) - 1)
    canvas = Image.new("RGB", (width, height), (255, 255, 255))
    y = 0
    for im in images:
        canvas.paste(im, ((width - im.width) // 2, y))
        y += im.height + gap
    return canvas


for dst_rel, max_dim, quality, sources in JOBS:
    parts = [to_rgb(Image.open(os.path.join(ROOT, src))) for src in sources]
    im = resize_to(stack_vertical(parts), max_dim)
    dst = os.path.join(SITE, dst_rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im.save(dst, "JPEG", quality=quality, optimize=True, progressive=True)
    stem = os.path.splitext(os.path.basename(dst_rel))[0]
    thumb = resize_to(im.copy(), 480)
    thumb_path = os.path.join(SITE, "thumbs", stem + ".jpg")
    os.makedirs(os.path.dirname(thumb_path), exist_ok=True)
    thumb.save(thumb_path, "JPEG", quality=80, optimize=True, progressive=True)
    print("WROTE", dst_rel, im.size, os.path.getsize(dst) // 1024, "KB; thumb", thumb.size, os.path.getsize(thumb_path) // 1024, "KB")
