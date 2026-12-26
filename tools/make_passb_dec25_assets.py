# -*- coding: utf-8 -*-
"""Prepare selected evidence images and thumbnails for the 25 December 2026
"Pass B" browser re-pass (Hancock2, Boyer, deep-ancestry, Morton).

Reads evidence images from the raw research folders (read-only) and writes
small compressed crops/photos to site/assets/docs and site/assets/thumbs.
Raw evidence folders are never copied into the site or zip.
"""
import os
from PIL import Image

ROOT = r"C:\Users\Quinn\HancockFamilyHistory"
SITE = os.path.join(ROOT, "site", "assets")
H = os.path.join(ROOT, "research", "hancock2", "evidence_browse")
B = os.path.join(ROOT, "research", "boyer", "evidence_browse")
D = os.path.join(ROOT, "research", "deep-ancestry", "evidence_browse")
M = os.path.join(ROOT, "research", "morton", "evidence_browse")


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


def stack_vertical(images, gap=18, bg=(255, 255, 255)):
    width = max(im.width for im in images)
    height = sum(im.height for im in images) + gap * (len(images) - 1)
    canvas = Image.new("RGB", (width, height), bg)
    y = 0
    for im in images:
        canvas.paste(im, ((width - im.width) // 2, y))
        y += im.height + gap
    return canvas


def hstack(images, gap=18, bg=(255, 255, 255)):
    height = max(im.height for im in images)
    width = sum(im.width for im in images) + gap * (len(images) - 1)
    canvas = Image.new("RGB", (width, height), bg)
    x = 0
    for im in images:
        canvas.paste(im, (x, (height - im.height) // 2))
        x += im.width + gap
    return canvas


def save(im, stem, max_dim, quality=84):
    im = resize_to(to_rgb(im), max_dim)
    docs = os.path.join(SITE, "docs", stem + ".jpg")
    os.makedirs(os.path.dirname(docs), exist_ok=True)
    im.save(docs, "JPEG", quality=quality, optimize=True, progressive=True)
    thumb = resize_to(im.copy(), 480)
    th = os.path.join(SITE, "thumbs", stem + ".jpg")
    os.makedirs(os.path.dirname(th), exist_ok=True)
    thumb.save(th, "JPEG", quality=80, optimize=True, progressive=True)
    print("WROTE docs/%s.jpg" % stem, im.size, os.path.getsize(docs) // 1024, "KB; thumb",
          thumb.size, os.path.getsize(th) // 1024, "KB")


# --- Hancock / Lipscombe ---
c1 = Image.open(os.path.join(H, "fs_1950_census_ed40-59_sheet1_lines25-30_closeup.png"))
c2 = Image.open(os.path.join(H, "fs_1950_census_ed40-59_sheet2_lines1-4_closeup.png"))
save(stack_vertical([to_rgb(c1), to_rgb(c2)]),
     "hancock_1950_census_ed40-59_household", 2200, 84)

ch = Image.open(os.path.join(H, "fg_25172071_charles_b_lipscombe_memorial.jpg"))
sa = Image.open(os.path.join(H, "fg_25172102_sarah_ann_lipscombe_memorial.jpg"))
save(hstack([to_rgb(ch), to_rgb(sa)]),
     "lipscombe_charles_sarah_headstones", 1600, 86)

wf = Image.open(os.path.join(H, "fg_25172035_winifred_g_fix_memorial.jpg"))
save(wf, "lipscombe_fix_winifred_leo_marker", 1200, 86)

# --- Boyer / Marshall / Nunnold ---
save(Image.open(os.path.join(B, "fg_christian_marshall_headstone.jpg")),
     "marshall_mackin_headstone_waterloo", 1800, 84)
save(Image.open(os.path.join(B, "fg_catherine_mackin_marshall_photo2016.jpg")),
     "marshall_catherine_mackin_obituary_1914", 1000, 88)
save(Image.open(os.path.join(B, "fg_charles_boyer_1887_headstone.jpg")),
     "charles_boyer_civil_war_headstone_1887", 1500, 84)

# --- deep ancestry ---
save(Image.open(os.path.join(D, "fichier_origine_16005_etienne_boyer.png")),
     "fichier_origine_16005_etienne_boyer", 1700, 86)

# --- Morton ---
save(Image.open(os.path.join(M, "mi_death_1940_anna_goldstein_005362053_02118.jpg")),
     "mi_death_1940_anna_goldstein", 1800, 84)
save(Image.open(os.path.join(M, "mi_death_1948_abraham_jakubowitz_005362502_02011.jpg")),
     "mi_death_1948_abraham_jakubowitz", 1800, 84)
save(Image.open(os.path.join(M, "mi_death_1943_israel_goldstein_005362076_00535.jpg")),
     "mi_death_1943_israel_goldstein", 1500, 88)
save(Image.open(os.path.join(M, "djn_1943-09-24_p15_israel_goldstein_obit_page.jpg")),
     "djn_1943-09-24_p15_israel_goldstein_obituary", 1700, 80)
save(Image.open(os.path.join(M, "djn_1948-08-27_p14_abraham_jakubowitz_obit_page.jpg")),
     "djn_1948-08-27_p14_abraham_jakubowitz_obituary", 1700, 80)
