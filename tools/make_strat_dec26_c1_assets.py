# -*- coding: utf-8 -*-
"""Prepare evidence images, crops and transcript plates for the 26 December 2026
strategy pass C1 (Fredi/Schönberger + Justus).

Sources remain untouched under research/schonberger/strat_dec26_fredi_europe_evidence/
and research/justus/strat_dec26_justus_evidence/. Outputs go to site/assets/docs
and site/assets/thumbs. Brazil court/gazette evidence exists only as text extracts,
so three clearly labelled typeset transcript plates are rendered from those extracts
(not screenshots); all other images are crops/scans of the evidence files.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = r"C:\Users\Quinn\HancockFamilyHistory"
SITE = os.path.join(ROOT, "site", "assets")
EU = os.path.join(ROOT, "research", "schonberger", "strat_dec26_fredi_europe_evidence")
JU = os.path.join(ROOT, "research", "justus", "strat_dec26_justus_evidence")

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


def stack_vertical(images, gap=18, bg=(255, 255, 255)):
    width = max(im.width for im in images)
    height = sum(im.height for im in images) + gap * (len(images) - 1)
    canvas = Image.new("RGB", (width, height), bg)
    y = 0
    for im in images:
        canvas.paste(im, ((width - im.width) // 2, y))
        y += im.height + gap
    return canvas


def save_doc(im, stem, max_dim, quality=86):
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
    im.save(out, "JPEG", quality=88, optimize=True, progressive=True)
    thumb = resize_to(im.copy(), 480)
    th = os.path.join(SITE, "thumbs", stem + ".jpg")
    os.makedirs(os.path.dirname(th), exist_ok=True)
    thumb.save(th, "JPEG", quality=80, optimize=True, progressive=True)
    print("WROTE plate docs/%s.jpg" % stem, im.size, os.path.getsize(out) // 1024, "KB")
    return im


def main():
    # --- Arolsen ICEM nominal roll ---
    full = to_rgb(Image.open(os.path.join(EU, "arolsen_22752", "alfred_doc_001.jpg")))
    hdr = full.crop((0, 60, 1968, 420))
    rows = to_rgb(Image.open(os.path.join(EU, "arolsen_22752", "alfred_eivor_rows_zoom.jpg")))
    width = 2000
    hdr = hdr.resize((width, max(1, int(hdr.height * width / hdr.width))), Image.LANCZOS)
    rows = rows.resize((width, max(1, int(rows.height * width / rows.width))), Image.LANCZOS)
    save_doc(stack_vertical([hdr, rows], gap=10), "icem_charles_tellier_1953_alfred_eivor", 2000, 88)

    # --- Buchenwald prisoner card ---
    save_doc(Image.open(os.path.join(EU, "arolsen_obj_9681464", "01_9681464_1.jpg")),
             "buchenwald_jeno_prisoner_card", 1200, 90)

    # --- Buchenwald deceased list crop + ITS extract ---
    dl = to_rgb(Image.open(os.path.join(EU, "arolsen_obj_5351028", "01_5351028_1.jpg")))
    # rows of Schönberger Isidor / Jenő / József / Lajos around the middle-lower part
    dl_crop = dl.crop((95, 1120, 1170, 1370))
    its = to_rgb(Image.open(os.path.join(EU, "arolsen_obj_5354171", "02_5354171_2.jpg")))
    width = 1500
    its = its.resize((width, max(1, int(its.height * width / its.width))), Image.LANCZOS)
    dl_crop = dl_crop.resize((width, max(1, int(dl_crop.height * width / dl_crop.width))), Image.LANCZOS)
    save_doc(stack_vertical([its, dl_crop], gap=16), "buchenwald_jeno_deceased_list_its", 1500, 88)

    # --- transcript plates (typeset from the KEY text extracts, not screenshots) ---
    render_plate(
        "tjsp_itu_alvara_2017_transcript_plate",
        "Typeset transcript plate · Tribunal de Justiça de São Paulo · 11 September 2017",
        "Alfred Schonberger died on 12 July 2013",
        [
            ("body", "TJSP, Foro de Itu/SP — Alvará Judicial (Lei 6858/80 — Levantamento de Valor), process 1004177-15.2017.8.26.0286. Sentence by Judge Andrea Leme Luchini, Itu, 11 September 2017; published DJSP 15/09/2017, Judicial – 1ª Instância – Interior – Parte II, p. 601."),
            ("quote", "“[name withheld] requer a expedição de ALVARÁ JUDICIAL para levantamento de valores residuais de benefícios previdenciários existentes em nome de seu genitor Alfred Schonberger, falecido em 12 de julho de 2013. … o Sr. Alfred Schonberger, era titular dos benefícios previdenciários de aposentadoria por idade (NB 41-079599608-0) e pensão por morte (NB 21-120224861-3) … Em razão de seu falecimento (certidão de óbito pgs. 17), o de cujus deixou três filhos maiores de idade [names withheld].”"),
            ("cite", "English: [Name withheld] requests a judicial authorisation to withdraw residual social-security benefits in the name of her father Alfred Schonberger, deceased on 12 July 2013; he held old-age retirement benefit NB 41-079599608-0 and survivor pension NB 21-120224861-3; owing to his death (death certificate, case p. 17) he left three adult children [names withheld]."),
            ("body", "The sentence recites the death certificate (case p. 17; certificate not itself viewed) and does not state the place of death or say anything about burial. The names of the three living children are redacted in this archive."),
        ],
        "Typeset transcription plate created for this archive from the public sentence transcript (JusBrasil inteiro teor; DJSP 15/09/2017 p. 601). NOT a screenshot or scan of the court page. Evidence: research/schonberger/strat_dec26_fredi_brazil_evidence/KEY_tjsp_itu_alvara_2017_sentence.txt."
    )

    render_plate(
        "tjpa_eivor_inventory_2011_2014_transcript_plate",
        "Typeset transcript plate · Tribunal de Justiça do Pará · DJPA 2011–2014",
        "Eivor Schonberger’s Belém inventory: the estate passed to Alfred, except apartment 91",
        [
            ("body", "TJPA, 8ª Vara Cível da Capital, Belém — Ação de Inventário, process 0017693-56.2001.8.14.0301, inventariada Eivor Teresia Margareta Schonberger. DJPA 10/06/2011 p. 132; 25/11/2011 p. 131; 14/05/2012 p. 155; 25/09/2012 p. 278; 04/12/2012 p. 202; 28/04/2014 p. 235."),
            ("quote", "10/06/2011: “Exclua-se do rol dos bens partilháveis o imóvel localizado na rua Haddock Lobo n.º 1.310, apartamento 91 do Ed. ‘Dina Claire’ (São Paulo)…” 25/11/2011: hearing set for 06/12/2011 to sign the Termo de Renuncia à Herança."),
            ("quote", "Sentence (republished 25/09/2012): “Trata-se de Ação de Inventário movida pelos herdeiros Alfred Schonberger [e os três filhos, nomes omitidos] dos bens deixados por Eivor Teresia Margareta Schonberger. Os filhos da falecida renunciaram seus quinhões … atribuindo ao herdeiro Alfred Schonberger, a totalidade dos bens do espólio enumerados às fls. 112/113, excluindo-se o apartamento nº 91, localizado no Edifício ‘Dina Claire’, na Rua Haddock Lobo, na cidade de São Paulo…”"),
            ("quote", "04/12/2012: “Expeça-se o formal de partilha…”; 28/04/2014: “homologo o formal de partilha retificado.”"),
            ("cite", "English: the heirs are Alfred Schonberger and the three children (names withheld); the children renounced their shares; the sentence of 8 May 2012 (republished 25 September 2012) gave the whole estate to Alfred except apartment 91, Ed. “Dina Claire”, Rua Haddock Lobo, São Paulo; the formal partition was homologated on 28 April 2014. The excerpts do not print Eivor’s exact date of death (20 March 2001 remains Segerstedt-only)."),
        ],
        "Typeset transcription plate created from the DJPA excerpts (KEY_djpa_eivor_inventory_2011-2014.txt); NOT a screenshot. The names of the three living children are redacted and never published in this archive."
    )

    render_plate(
        "dosp_1969_1972_paissandu_merck_transcript_plate",
        "Typeset transcript plate · Diário Oficial de São Paulo · 23 August 1969 and 6 April 1972",
        "Largo do Paissandu 72, 24º andar, and Artesanato Merk S/A",
        [
            ("body", "DOSP 23 August 1969, Ineditoriais p. 30: Artesanato Merk S/A Indústria e Comércio, Rua Conselheiro João Alfredo 500, São Paulo; Alfred and Eivor Schonberger at Largo do Paissandu 72, 24º andar, São Paulo; Alfred “brasileiro, casado, industrial”; Eivor “sueca”, Carteira Modelo 19 / R.E. 1.816.159."),
            ("body", "DOSP 6 April 1972, Ineditoriais p. 15: assembly of ARTESANATO MERK S/A INDÚSTRIA E COMÉRCIO (formerly Artesanato Merk Ltda), Rua Conselheiro João Alfredo 500, São Paulo."),
            ("quote", "Partners named in 1972: José Ruiz Requena, Dirce Fernandes Requena, Nikolaus Schiller (Rua Frei Caneca 1332, apto 42), Magda Schiller (same address), Alfred Schonberger, Eivor Terezia Margaretta Schonberger, Francisco José de Albuquerque Cabral. Residence of both Alfred and Eivor: Largo do Paissandu, 72, 24º andar, São Paulo. Eivor: “SUECA, com permanência legal no país pela Carteira Modelo 19 nº RG 1.816.159”; Alfred: “BRASILEIRO”."),
            ("cite", "English: the notices name Alfred and Eivor Schonberger as partners in Artesanato Merk S/A and residents at Largo do Paissandu 72, 24th floor, São Paulo. Eivor is recorded as Swedish with foreigner card R.E. 1.816.159; Alfred is recorded as Brazilian in 1972 — implying naturalisation between 1953 and 1972, a lead not proved here."),
        ],
        "Typeset transcription plate from the DOSP OCR excerpts (KEY_dosp_1969_1972_company_and_address.txt); NOT a screenshot. The 1969 OCR is partly garbled; the 1972 notice is clearer."
    )

    # --- Justus / Friedenthal evidence images ---
    save_doc(Image.open(os.path.join(JU, "fs_sources", "L1LG-B9M_i0_gabor_bano_wwii_draft_1942.jpg")),
             "gabor_bano_draft_1942", 1400, 88)

    ps = to_rgb(Image.open(os.path.join(JU, "fs_sources", "L1LG-B9M_i2_gabor_bano_ny_passenger_list.jpg")))
    ps_head = ps.crop((130, 30, 1960, 350))
    ps_lines = ps.crop((70, 1240, 1980, 1730))
    width = 1800
    ps_head = ps_head.resize((width, max(1, int(ps_head.height * width / ps_head.width))), Image.LANCZOS)
    ps_lines = ps_lines.resize((width, max(1, int(ps_lines.height * width / ps_lines.width))), Image.LANCZOS)
    save_doc(stack_vertical([ps_head, ps_lines], gap=14), "gabor_bano_queen_elizabeth_1956", 1800, 86)

    cen = to_rgb(Image.open(os.path.join(JU, "fs_sources", "G7LC-LYN_i0_Samuel_Freidenthal_New_York_State_Census_1905_.jpg")))
    # left page, lines around the Freidenthal household
    cen_crop = cen.crop((60, 760, 2470, 1460))
    save_doc(cen_crop, "samuel_friedenthal_census_1905", 1900, 86)

    mar = to_rgb(Image.open(os.path.join(JU, "fs_sources", "G7LC-LYN_i2_Samuel_Freidenthal_in_entry_for_Sidney_Friedenthal_and_Hylda.jpg")))
    mar_crop = mar.crop((2430, 2220, 4780, 3830))
    save_doc(mar_crop, "sidney_friedenthal_marriage_1922", 1900, 86)

    num = to_rgb(Image.open(os.path.join(JU, "crop_9WYH_i1_entry_number_zoom.jpg")))
    nam = to_rgb(Image.open(os.path.join(JU, "crop_9WYH_i1_braun_name_2x.jpg")))
    width = 1800
    num = num.resize((width, max(1, int(num.height * width / num.width))), Image.LANCZOS)
    nam = nam.resize((width, max(1, int(nam.height * width / nam.width))), Image.LANCZOS)
    save_doc(stack_vertical([num, nam], gap=14), "braun_katalin_1902_entry344", 1800, 88)


if __name__ == "__main__":
    main()
