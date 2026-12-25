# -*- coding: utf-8 -*-
"""Prepare resized, compressed evidence images and thumbnails for the 25 Dec follow-up artifacts.

Source images remain untouched under research/*/evidence/. Outputs are written under
site/assets/docs, site/assets/photos and site/assets/thumbs.
"""
import os
from PIL import Image

ROOT = r"C:\Users\Quinn\HancockFamilyHistory"
SITE = os.path.join(ROOT, "site", "assets")

JOBS = [
    # (source relative to ROOT, destination relative to site/assets, max dimension, JPEG quality)
    ("research/hancock2/evidence/john_a_hancock_mt_death_certificate_1909_ancestry_5437_734577.jpg",
     "docs/john_a_hancock_death_certificate_1909.jpg", 740, 90),
    ("research/hancock2/evidence/fag_john_a_hancock_photo2.jpg",
     "photos/john_a_hancock_headstone_1909.jpg", 1500, 85),
    ("research/hancock2/evidence/fag_john_a_hancock_photo3.jpg",
     "docs/john_hancock_kings_county_clipping_1909.jpg", 1800, 82),
    ("research/hancock2/evidence/clara_ahnfeldt_john_hancock_marriage_silverbow_61578_90310964.jpg",
     "docs/hancock_ahnfeldt_marriage_1898.jpg", 790, 90),
    ("research/hancock2/evidence/clara_belle_hancock_marriage_lewis_clark_61578_90580530.jpg",
     "docs/steinbock_hancock_marriage_1909.jpg", 801, 90),
    ("research/hancock2/evidence/steinbock_whatcom_marriage_1918_2378_6456764.jpg",
     "docs/steinbock_remarriage_1918.jpg", 625, 90),
    ("research/hancock2/evidence/charles_bromes_lipscombe_death_certificate_1953.png",
     "docs/charles_bromes_lipscombe_death_certificate_1953.jpg", 1800, 85),
    ("research/hancock2/evidence/sarah_ann_lipscombe_death_certificate_1945.png",
     "docs/sarah_ann_lipscombe_death_certificate_1945.jpg", 1800, 85),
    ("research/hancock2/evidence/winifred_geraldine_lipscombe_leo_fix_marriage_1926.png",
     "docs/winifred_lipscombe_fix_marriage_1926.jpg", 1417, 88),
    ("research/morton/evidence/fg_233695715_israel_photo1.jpeg",
     "photos/israel_goldstein_gravestone.jpg", 1400, 85),
    ("research/morton/evidence/fg_233695706_hannah_photo1.jpeg",
     "photos/hannah_goldstein_gravestone.jpg", 1400, 85),
    ("research/morton/evidence/fg_51688133_abraham_photo1.jpeg",
     "photos/abraham_dora_jakubowitz_gravestone.jpg", 1500, 85),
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


for src_rel, dst_rel, max_dim, quality in JOBS:
    src = os.path.join(ROOT, src_rel)
    dst = os.path.join(SITE, dst_rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im = resize_to(to_rgb(Image.open(src)), max_dim)
    im.save(dst, "JPEG", quality=quality, optimize=True, progressive=True)
    stem = os.path.splitext(os.path.basename(dst_rel))[0]
    thumb = resize_to(im.copy(), 480)
    thumb_path = os.path.join(SITE, "thumbs", stem + ".jpg")
    thumb.save(thumb_path, "JPEG", quality=80, optimize=True, progressive=True)
    print("WROTE", dst_rel, im.size, os.path.getsize(dst) // 1024, "KB; thumb", thumb.size, os.path.getsize(thumb_path) // 1024, "KB")
