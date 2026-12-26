# -*- coding: utf-8 -*-
"""Prepare evidence images, crops and transcript plates for the 26 December 2026
strategy pass C2 (Hancock/Lipscombe, Boyer/Nunnold/Marsal, Morton/Goldstein).

Sources stay untouched under research/hancock2/strat_dec26_hancock_evidence/,
research/boyer/strat_dec26_boyer_evidence/ and
research/morton/strat_dec26_morton_evidence/. Outputs go to site/assets/docs
and site/assets/thumbs. Printed-directory OCR, the Hornbach compiled-book OCR
and the NARA AAD NUMIDENT abstract exist only as text extracts/HTML, so those
are rendered as clearly labelled typeset transcript plates (not screenshots);
all other documents are crops/scans of the evidence files.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = r"C:\Users\Quinn\HancockFamilyHistory"
SITE = os.path.join(ROOT, "site", "assets")
HA = os.path.join(ROOT, "research", "hancock2", "strat_dec26_hancock_evidence")
BO = os.path.join(ROOT, "research", "boyer", "strat_dec26_boyer_evidence")
MO = os.path.join(ROOT, "research", "morton", "strat_dec26_morton_evidence")

FONT_REG = r"C:\Windows\Fonts\segoeui.ttf"
FONT_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
FONT_SERIF = r"C:\Windows\Fonts\georgia.ttf"
FONT_ITALIC = r"C:\Windows\Fonts\georgiai.ttf"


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


def resize_width(im, width):
    w, h = im.size
    if w == width:
        return im
    return im.resize((width, max(1, int(round(h * width / float(w))))), Image.LANCZOS)


def stack_vertical(images, gap=18, bg=(255, 255, 255)):
    width = max(im.width for im in images)
    height = sum(im.height for im in images) + gap * (len(images) - 1)
    canvas = Image.new("RGB", (width, height), bg)
    y = 0
    for im in images:
        canvas.paste(im, ((width - im.width) // 2, y))
        y += im.height + gap
    return canvas


def stack_labeled(rows, labels, width=2600, gap=16, label_w=190, bg=(255, 255, 255)):
    """Stack wide row crops with a left-hand label strip (year / record)."""
    resized = [resize_width(to_rgb(im), width - label_w - 16) for im in rows]
    height = sum(im.height for im in resized) + gap * (len(resized) - 1)
    canvas = Image.new("RGB", (width, height), bg)
    d = ImageDraw.Draw(canvas)
    font = ImageFont.truetype(FONT_BOLD, max(22, min(40, int((height / len(resized)) * 0.42))))
    y = 0
    for im, lab in zip(resized, labels):
        d.text((12, y + max(0, im.height // 2 - font.size // 2)), lab, font=font, fill=(30, 27, 22))
        canvas.paste(im, (label_w, y))
        y += im.height + gap
    return canvas


def save_doc(im, stem, max_dim, quality=86):
    quality = min(quality, 80)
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


def wrap(draw, text, font, max_w):
    words = str(text).split()
    if not words:
        return [""]
    lines, cur = [], words[0]
    for w in words[1:]:
        trial = cur + " " + w
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def render_plate(stem, kicker, title, blocks, footer):
    """blocks: list of (kind, text); kind in quote, body, cite."""
    W = 1600
    margin = 74
    inner = W - 2 * margin
    f_kick = ImageFont.truetype(FONT_BOLD, 22)
    f_title = ImageFont.truetype(FONT_SERIF, 42)
    f_body = ImageFont.truetype(FONT_REG, 25)
    f_quote = ImageFont.truetype(FONT_ITALIC, 29)
    f_cite = ImageFont.truetype(FONT_REG, 20)
    dummy = Image.new("RGB", (10, 10), "white")
    dd = ImageDraw.Draw(dummy)

    title_lines = wrap(dd, title, f_title, inner)
    footer_lines = wrap(dd, footer, f_cite, inner)
    laid = []
    block_h = 0
    for kind, text in blocks:
        font = f_quote if kind == "quote" else (f_body if kind == "body" else f_cite)
        col = (32, 28, 22) if kind != "cite" else (92, 78, 58)
        lines = wrap(dd, text, font, inner)
        lh = int(font.size * 1.42)
        laid.append((kind, lines, font, col, lh))
        block_h += len(lines) * lh + 16
    top_h = 108 + len(title_lines) * int(f_title.size * 1.25) + 36
    footer_h = len(footer_lines) * 28 + 50
    H = top_h + block_h + footer_h + 90
    bg = (248, 244, 234)
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    d.rectangle([32, 32, W - 32, H - 32], outline=(176, 146, 104), width=3)
    d.rectangle([44, 44, W - 44, H - 44], outline=(208, 184, 150), width=1)
    d.text((margin, 72), kicker.upper(), font=f_kick, fill=(116, 94, 66))
    ty = 108
    for ln in title_lines:
        d.text((margin, ty), ln, font=f_title, fill=(30, 27, 22))
        ty += int(f_title.size * 1.25)
    ty += 10
    d.line([margin, ty, W - margin, ty], fill=(176, 146, 104), width=2)
    ty += 26
    for kind, lines, font, col, lh in laid:
        if kind == "quote":
            x = margin + 12
            d.rectangle([margin, ty - 2, margin + 4, ty + len(lines) * lh - 6], fill=(176, 146, 104))
        else:
            x = margin
        for ln in lines:
            d.text((x, ty), ln, font=font, fill=col)
            ty += lh
        ty += 16
    d.line([margin, ty + 18, W - margin, ty + 18], fill=(208, 184, 150), width=1)
    fy = ty + 44
    for ln in footer_lines:
        d.text((margin, fy), ln, font=f_cite, fill=(104, 86, 62))
        fy += 28
    out = os.path.join(SITE, "docs", stem + ".jpg")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.save(out, "JPEG", quality=84, optimize=True, progressive=True)
    thumb = resize_to(im.copy(), 480)
    th = os.path.join(SITE, "thumbs", stem + ".jpg")
    os.makedirs(os.path.dirname(th), exist_ok=True)
    thumb.save(th, "JPEG", quality=80, optimize=True, progressive=True)
    print("WROTE plate docs/%s.jpg" % stem, im.size, os.path.getsize(out) // 1024, "KB")
    return im


def main():
    # =====================================================================
    # Hancock / Lipscombe / Steinbock
    # =====================================================================
    save_doc(stack_vertical([
        Image.open(os.path.join(HA, "crop_wwi_draft_sidney_left_upper.png")),
        Image.open(os.path.join(HA, "crop_wwi_draft_sidney_left_lower.png")),
    ], gap=12), "sidney_wwi_draft_1918", 1700, 86)

    save_doc(stack_vertical([
        Image.open(os.path.join(HA, "crop_lac_1871_page15_hancock_household.png")),
        Image.open(os.path.join(HA, "crop_lac_1871_page15_hancock_names.png")),
    ], gap=14), "hancock_1871_census_wolfville_p15", 2200, 86)

    save_doc(stack_vertical([
        Image.open(os.path.join(HA, "crop_soundex_1900_hancock_john_a_top.png")),
        Image.open(os.path.join(HA, "crop_soundex_1900_hancock_family.png")),
    ], gap=14), "hancock_1900_soundex_n1231", 2000, 86)

    rows = [Image.open(os.path.join(HA, f)) for f in (
        "crop_schoolcensus_1921_lipscombe_row.png",
        "crop_schoolcensus_1922_lipscombe_row.png",
        "crop_schoolcensus_1923_lipscombe_row.png",
        "crop_schoolcensus_1925_lipscombe_row.png",
        "crop_schoolcensus_1926_lipscombe_row.png",
    )]
    save_doc(stack_labeled(rows, ["1921", "1922", "1923", "1925", "1926"], width=2800),
             "school_census_jack_lipscombe_mountview_1921_1926", 2800, 88)

    save_doc(Image.open(os.path.join(HA, "wa_marriage_1917_se_bacon_florence_lipscombe_kitsap_p1.png")),
             "florence_lipscombe_bacon_marriage_1917", 1400, 88)

    wwi = resize_to(to_rgb(Image.open(os.path.join(HA, "crop_wwi_draft_steinbock_left.png"))), 1500)
    wwii = resize_to(to_rgb(Image.open(os.path.join(HA, "ancestry_wwii_draft_harry_clark_steinbock_1002_10670746.jpg"))), 1500)
    save_doc(stack_vertical([wwi, wwii], gap=16), "harry_steinbock_wwi_wwii_drafts", 1500, 86)

    save_doc(stack_vertical([
        Image.open(os.path.join(HA, "crop_harry_steinbock_1949_dc_mid.png")),
        Image.open(os.path.join(HA, "crop_harry_steinbock_1949_dc_burial.png")),
    ], gap=14), "harry_steinbock_death_certificate_1949", 1700, 86)

    # =====================================================================
    # Boyer / Nunnold / Marshall / Wingen
    # =====================================================================
    save_doc(Image.open(os.path.join(BO, "ad67_wingen_1811_naissance_marsal_acte4.jpg")),
             "ad67_wingen_1811_naissance_marsal_acte4", 1800, 88)
    save_doc(Image.open(os.path.join(BO, "ad67_wingen_1834_mariage_marsal_schantz_acte9.jpg")),
             "ad67_wingen_1834_mariage_marsal_schantz_acte9", 1800, 86)
    save_doc(Image.open(os.path.join(BO, "ad67_wingen_1841_naissances_table_marsal_row.jpg")),
             "ad67_wingen_1841_naissances_table_marsal_row", 2200, 88)

    render_plate(
        "hornbach_blum_nunold_ocr_plate",
        "Typeset OCR transcript plate · Blum, Einwohner von Hornbach 1798–1875 · pp. 263–265, 79, 20",
        "The Hornbach Ortssippenbuch: Johannes Nunold × Anna Maria Dietrich and their son Johann Heinrich",
        [
            ("body", "John Georg Blum, Einwohner von Hornbach 1798–1875 (445 pp.), FamilySearch Digital Library item 678767 (identifier 2820110). Text read through the public FamilySearch Books search-inside OCR endpoint; the book's page images were NOT viewed (the View Inside viewer requires sign-in)."),
            ("quote", "p. 265 — NUNOLD Johannes, Schreiner zu Hornbach, *1812 in Hornbach, Sohn von Heinrich NUNOLD und Barbara KOCH von Hombach; oo 10 Mär 1840 in Hornbach DIETRICH Anna Maria, *30 Mär 1813 in Hanviller, Tochter von Johann DIETRICH und Magdalena MEYER von Hanviller; Johann Heinrich *8 Aug 1840 in Hombach."),
            ("quote", "p. 263 — NUNOLD Heinrich, Zimmermann und Kalkbrenner zu Hornbach, * 10 Jun 1771 in Hombach, +23 Mär 1846 in Hombach, Sohn von Johannes Balthasar NUNOLD und Elisabetha Katharina KÜHN von Hombach. II oo 1 Aug 1802 in Hombach KOCH Barbara, *5 Feb 1773 in Eschviller, +2 Jan 1853 in Hombach, Tochter von Mathias KOCH und Katharina SCHMIDT von Eschviller."),
            ("quote", "p. 264 — NUNOLD Johann Heinrich, Leinenweber zu Hornbach, *23 Okt 1799 in Hornbach, Sohn von Heinrich NUNOLD und Anna Maria STREMPEL von Hornbach; oo 16 Aug 1824 in Hornbach BICKEL Anna Maria, *30 Mai 1802 in Hornbach, Tochter von Johann Georg BICKEL und Anna Barbara HOMBERG von Hornbach. Children: Anna Maria Catharina *5 Dez 1824; Maria Dorothea *6 Mär 1827; Heinrich *18 Okt 1829; Charlotta *1 Jul 1832 (+1837); Jacob *14 Sep 1834; Nicolaus *24 Feb 1837 (+1843); Dorothea *14 Aug 1839; Elisabetha *19 Sep 1841; Peter *16 Dez 1843; Louisa *1 Jan 1846 (+1847); Daniel *25 Aug 1848 (+1851)."),
            ("quote", "p. 79 — DIETRICH Johann, Ackersmann zu Hanviller, *1775; oo MEYER Magdalena, *1775 in Hanviller, +2 Dez 1839 in Hanviller, Tochter von Georg MEYER (Taglöhner) und Magdalena HENRICH. Anna Maria *30 Mär 1813 in Hanviller, oo Johannes NUNOLD."),
            ("quote", "p. 20 — BICKEL Johann Georg, Ackersmann zu Hornbach, *Feb 1761 in Bebelsheim, +8 Aug 1835 in Hornbach, Sohn von Johann Georg BICKEL (Ackersmann) und Anna Maria KREMP von Bebelsheim; HOMBERG Anna Barbara, *1763 in Hornbach, +18 Nov 1837 in Hornbach, Tochter von Konrad HOMBERG (Schneider) und Anna Maria von Hornbach."),
            ("cite", "English: the compiled family book makes Johann Heinrich ('Henry') Nunold, born 8 August 1840 at Hornbach, son of Johannes Nunold (b. 1812), a carpenter, and Anna Maria Dietrich (b. 30 March 1813 at Hanviller), married 10 March 1840 at Hornbach. The other Rochester Nunnolds are children of Johann Heinrich Nunold (b. 23 October 1799) and Anna Maria Bickel (b. 30 May 1802), married 16 August 1824 — Henry's uncle and aunt, so his first cousins. Compiled-source grade B+; original Hornbach registers not viewed."),
        ],
        "Typeset transcription plate created for this archive from the OCR extract (research/boyer/strat_dec26_boyer_evidence/hornbach_blum_1798-1875_nunold_extract.txt). NOT a screenshot or scan of the book. OCR idiosyncrasies are kept; X247."
    )

    render_plate(
        "seneca_county_directory_1894_extract_plate",
        "Typeset OCR transcript plate · Reference business directory of Seneca County, N.Y., 1894–'95",
        "Waterloo: the Marshall household; Seneca Falls: Nunnold Bros and clerk Edwin P. Mackin",
        [
            ("body", "Reference business directory of Seneca County, N.Y., 1894–'95 (Internet Archive cu31924096448950; also referencebusines00chil). OCR text of the printed directory; the scan image was not opened."),
            ("quote", "Waterloo Village — Marshall Christian, b 1841 in France, w Catharine, cooper, owns factory and res Washington cor Lincoln; Marshall Anna F. Miss, woolen weaver, dau of Christian, Washington; Marshall George L., b 1871, cooper, son of Christian, Washington; Marshall John, b 1877, laborer, son of Christian, Washington; Marshall Kate L. Miss, mill operative, home with her father Christian, Washington cor Lincoln; Marshall Frederick G., b 1865, w Margaret J., meat market, Washington, r h Fayette cor Lincoln; Marshall Lewis, b 1854, w Mary, cooper, owns h Washington; Mackin John, b 1844, w Margaret, flagman N. Y. C. R. R., owns h Elizabeth n R. R."),
            ("quote", "Seneca Falls Village — NUNNOLD BROTHERS (Louis E., and Jacob J. of Rochester), ready made clothing, gents' furnishing goods, hats and caps, 113 and 115 Fall; NUNNOLD LOUIS E., b 1861 in Rochester, N.Y. (Nunnold Bros.), bds Stanton house; Mackin Edwin P., b 1870, clerk in Nunnold Bros' store, bds Spring cor Green; Mackin Dennis, b 1844, w Mary, machinist, owns res 16 Green; Mackin Owen, b 1840, laborer, owns res 71 Bridge; Mackin Owen J., b 1842, w Bridget, machinist, owns res Spring cor Green; Mackin William, b 1868, clerk 81 Fall, bds Spring cor Green."),
            ("cite", "English: the directory itemises Christian Marshall and five of his children at Waterloo (Mary Catherine, b. 1873, is not listed) and puts Nunnold Bros, run by Louis E. and Jacob J. Nunnold — sons of Jacob Nunnold (1834–1888), Henry Nunnold's first cousin — at 113–115 Fall Street, Seneca Falls, with Edwin P. Mackin (b. 1870) as a clerk. A same-county social bridge between the Nunnold and Mackin families is a clue only (grade C), not proof of relationship or of how Henry B. Nunnold and Mary C. Marshall met."),
        ],
        "Typeset transcription plate created for this archive from the OCR extract (research/boyer/strat_dec26_boyer_evidence/seneca_county_directory_1894_extracts.txt). NOT a screenshot or scan. X251."
    )

    render_plate(
        "toledo_phone_directory_1950_extract_plate",
        "Typeset OCR transcript plate · Toledo and vicinity telephone directory, August 1950",
        "Paul J. Boyer at 3927 Drexel Drive; Nunnold households at 2424 Lawton and 446 Crittenden",
        [
            ("body", "Toledo and vicinity telephone directory, August 1950 (Internet Archive toledovicinityte00ohio). OCR text of the printed telephone book; the scan image was not opened. No occupation is given."),
            ("quote", "Boyer Paul J 3927 Drexel dr Kingwood-9727 ... Boyer Lyle Chas 22 Jervis Emerson-3-6084 ... Boyer Ralph D 1343 Sylvania ... Boyer Mary E Mrs 1360 W Woodruff ..."),
            ("quote", "Nunnold H 446 Crittenden Emerson-5-6761; Nunnold Harold W 2424 Lawton Fairfax-9208."),
            ("cite", "English: in August 1950 Paul J. and Mary C. Boyer lived at 3927 Drexel Drive, Toledo — not yet 2266 Scottwood Avenue, the address given at his death in 1971. Harold W. Nunnold was at 2424 Lawton in 1950. Printed-directory OCR, grade B. X252."),
        ],
        "Typeset transcription plate created for this archive from the OCR extract (research/boyer/strat_dec26_boyer_evidence/toledo_phone_directory_1950_extracts.txt). NOT a screenshot or scan."
    )

    # =====================================================================
    # Morton / Goldstein / Jakubowitz
    # =====================================================================
    save_doc(Image.open(os.path.join(MO, "djn_1971-06-11_p51_goldie_morton_obit_crop.jpg")),
             "djn_1971-06-11_p51_goldie_morton_obit", 1400, 90)
    save_doc(Image.open(os.path.join(MO, "fg_274319863_marian_shapiro_photo.jpg")),
             "fg_274319863_marian_shapiro_headstone", 1200, 80)

    ann = resize_width(to_rgb(Image.open(os.path.join(MO, "djc_1936-12-18_p11_goldsteins_bakery_anniversary_crop.jpg"))), 900)
    ad = resize_width(to_rgb(Image.open(os.path.join(MO, "djc_1936-12-18_p11_goldsteins_bakery_ad_crop.jpg"))), 900)
    # place the narrower ad beside the anniversary article on one canvas
    canvas = Image.new("RGB", (ann.width + ad.width + 24, max(ann.height, ad.height)), (255, 255, 255))
    canvas.paste(ann, (0, 0))
    canvas.paste(ad, (ann.width + 24, 0))
    save_doc(canvas, "djc_1936-12-18_p11_goldsteins_bakery_anniversary_ad", 1900, 86)

    jad = resize_width(to_rgb(Image.open(os.path.join(MO, "djc_1936-12-18_p5_jakubowitz_cooperative_bakery_ad_crop.jpg"))), 1100)
    jart = resize_width(to_rgb(Image.open(os.path.join(MO, "djc_1936-12-18_p11_jakubowitz_opens_new_bakery_crop.jpg"))), 1400)
    save_doc(stack_vertical([jad, jart], gap=16), "djc_1936-12-18_p5_p11_jakubowitz_cooperative_bakery", 1500, 86)

    render_plate(
        "rose_jacobs_ss5_numident_abstract_plate",
        "Typeset abstract · NARA Access to Archival Databases (AAD) · NUMIDENT SS-5 file · SSN 364,607,642",
        "Rose S. Jacobs, other name Rose Sarah Goldstein — mother Hannah Jakubowicz, father Israel Goldstein",
        [
            ("body", "NARA Access to Archival Databases, Records of the Social Security Administration, Numerical Identification Files (NUMIDENT), Series s=5057, File Unit 'Application (SS-5) Files, 1936–2007 (Last Names H through J)', dt=3429. Form 1 (SS-5, original SSN); record-detail rid=5854019. Digital index abstract; the SS-5 image itself was not viewed."),
            ("quote", "SOCIAL SECURITY NUMBER: 364-60-7642 [formatted] — FIRST NAME: ROSE; MIDDLE NAME: S; LAST NAME: JACOBS; OTHER NAME: ROSE SARAH GOLDSTEIN; DATE OF BIRTH: 01/23/1912; SEX: Female; RACE: White; MOTHER'S FIRST NAME: HANNAH; MOTHER'S LAST NAME: JAKUBOWICZ; FATHER'S FIRST NAME: ISRAEL; FATHER'S LAST NAME: GOLDSTEIN; PLACE OF BIRTH CITY: CZENETOCHOWA; STATE OR FOREIGN COUNTRY OF BIRTH: Poland; CYCLE DATE: 1983-12-06; CARD ISSUED CODE: N."),
            ("cite", "English: this federal SS-5 abstract names Rose's parents as Israel Goldstein and Hannah Jakubowicz and her birthplace as Częstochowa, Poland. It matches the 1901 Częstochowa marriage index (GOLDSZTEJN Izrajel × JAKUBOWICZ Chana) and corroborates Hannah's maiden name in its Polish form. It does not name a sibling: Hannah and Abraham Jakubowitz remain probable (strong), not proved, siblings. Birth-date conflict kept: the SS-5 gives 23 January 1912; family and JRI-Poland give 23 February 1912 (Sura Rojza, 1912 act 96)."),
        ],
        "Typeset abstract of the AAD record-detail page saved as research/morton/strat_dec26_morton_evidence/aad_numident_rose_jacobs_364607642.html. NOT a screenshot or scan of the SS-5 form. X256."
    )


if __name__ == "__main__":
    main()
