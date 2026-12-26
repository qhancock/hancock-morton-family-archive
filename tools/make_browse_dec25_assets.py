# -*- coding: utf-8 -*-
"""Prepare evidence images and thumbnails for the 25 December 2026 browser re-pass artifacts.

Sources stay untouched under research/schonberger/evidence_browse2/ and
research/justus/evidence_browse/. Outputs go to site/assets/docs and
site/assets/thumbs. Small crops only; no raw evidence folders are copied.
"""
import os
from PIL import Image

ROOT = r"C:\Users\Quinn\HancockFamilyHistory"
SITE = os.path.join(ROOT, "site", "assets")
SB2 = os.path.join(ROOT, "research", "schonberger", "evidence_browse2")
JB = os.path.join(ROOT, "research", "justus", "evidence_browse")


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


def save(im, stem, max_dim, quality=86):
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


# --- Part 1: Madeleine / Schönberger register crops ---
entry931 = Image.open(os.path.join(SB2, "magdolna_birth931_entry_crop.png"))
save(entry931, "schonberger_madeleine_1916_entry931", 1500, 88)

annot_top = Image.open(os.path.join(SB2, "magdolna_birth931_annot_top.png"))
annot_zoom = Image.open(os.path.join(SB2, "magdolna_birth931_annotations.png"))
save(stack_vertical([to_rgb(annot_top), to_rgb(annot_zoom)]),
     "schonberger_madeleine_1916_entry931_annotations", 1500, 88)

death2025 = Image.open(os.path.join(SB2, "death2025_zoom.png"))
# left half carries entry 2025 (the unrelated death) and the following row's edge
save(death2025.crop((0, 0, 1980, death2025.height)),
     "schonberger_death_1916_entry2025_unrelated", 1700, 86)

gab_annot = Image.open(os.path.join(SB2, "gabriella_birth385_annot.png"))
# only Gabriella's own annotation (the lower purple entry belongs to the next row)
save(gab_annot.crop((0, 0, gab_annot.width, 300)),
     "schonberger_gabriella_1918_entry385_annotation", 1500, 88)

# --- Part 2: Justus / Friedenthal / Goitein crops ---
save(Image.open(os.path.join(JB, "1913_death_Rafael_parents_Saul_Friedenthal_Roza_Mandel_zoom.jpg")),
     "friedenthal_1913_death_parents_saul_roza_zoom", 1020, 88)

save(Image.open(os.path.join(JB, "1940_marriage_e1644_1950note_zoom.jpg")),
     "justus_ferenc_1940_marriage_entry1644_1950_note", 1600, 86)

save(Image.open(os.path.join(JB, "WA_death_certificate_George_R_Justus_1995_p1.png")),
     "george_justus_wa_death_certificate_1995", 1700, 84)

save(Image.open(os.path.join(JB, "fs_wa_nat_george_index_page.png")),
     "george_justus_naturalization_index_1954", 1700, 84)

save(Image.open(os.path.join(JB, "gravez_yosef_yustus_detail.png")),
     "jozsef_justus_gravez_haifa_1976", 1700, 86)

ofb_m = Image.open(os.path.join(JB, "ofb_I28149.png"))
ofb_n = Image.open(os.path.join(JB, "ofb_I28150.png"))
save(stack_vertical([to_rgb(ofb_m), to_rgb(ofb_n)]),
     "hogyesz_ofb_moricz_justus_nina_guthmann", 1800, 84)
