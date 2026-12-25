# -*- coding: utf-8 -*-
"""Prepare evidence images and thumbnails for the Fredi / Alfredo Schönberger follow-up artifacts.

Sources remain untouched under research/schonberger/evidence_fredi_brazil/ and
research/schonberger/evidence_fredi_europe/. Outputs go to site/assets/docs and
site/assets/thumbs.

Artifacts produced:
  ancestry_rio_alfredo_schonberger_search_2026-12-25.jpg  (from evidence_fredi_europe/ancestry_alfredo.png)
  descopera_oradea_marriages_1913-1914_jeno_index.jpg      (from evidence_fredi_europe/descopera_jeno_marriage.png)
  descopera_oradea_births_1916-1918_gabriella_index.jpg    (from evidence_fredi_europe/descopera_gabriella.png)
  apsp_delegacia_alfred_3273460_madeleine_2062279.png      (rendered table from the two captured APESP JSON rows)
  segerstedt_alfredo_schonberger_eivor_redacted_2026-12-25.jpg (from the redacted live capture)
"""
import json
import os
from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = r"C:\Users\Quinn\HancockFamilyHistory"
SITE = os.path.join(ROOT, "site", "assets")
BR = os.path.join(ROOT, "research", "schonberger", "evidence_fredi_brazil")
EU = os.path.join(ROOT, "research", "schonberger", "evidence_fredi_europe")
EP2 = os.path.join(ROOT, "research", "schonberger", "evidence_fredi_europe_pass2")

FONT_REG = r"C:\Windows\Fonts\segoeui.ttf"
FONT_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"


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


def trim_white(im, pad=24):
    bg = Image.new(im.mode, im.size, (255, 255, 255))
    diff = ImageChops.difference(im, bg)
    bbox = diff.getbbox()
    if not bbox:
        return im
    l, t, r, b = bbox
    l = max(0, l - pad); t = max(0, t - pad); r = min(im.width, r + pad); b = min(im.height, b + pad)
    return im.crop((l, t, r, b))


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


def render_apesp_table():
    a = json.load(open(os.path.join(BR, "apesp_delegacia_Alfred_Schonberger_Eugen_Hanna_3273460.json"), encoding="utf-8"))[0]
    m = json.load(open(os.path.join(BR, "apesp_delegacia_Madeleine_Joan_Schonberger_Justus_2062279.json"), encoding="utf-8"))[0]
    keys = [
        ("id_estrangeiro_pk", ""),
        ("primeiro_nome_original", ""),
        ("sobrenome_original", ""),
        ("nome_completo_original", ""),
        ("estado_civil", "C = casado (married)"),
        ("numero_certificado", ""),
        ("numero_registro", ""),
        ("nacionalidade_original", ""),
        ("nome_completo_pai_original", ""),
        ("nome_completo_mae_original", ""),
        ("ano_entrada_alterado", "APESP label: “Emissão R.E.” (issue year, not arrival)"),
        ("idioma", ""),
        ("localizacao_ficha_fisica", ""),
        ("numero_pagina", ""),
    ]

    def show(v):
        if v is None:
            return "null"
        if v == "":
            return '"" (blank)'
        return str(v)

    W = 1700
    margin = 56
    col_label = 500
    col1 = 510
    col2 = (W - 2 * margin) - col_label - col1
    f_title = ImageFont.truetype(FONT_BOLD, 34)
    f_sub = ImageFont.truetype(FONT_REG, 21)
    f_head = ImageFont.truetype(FONT_BOLD, 21)
    f_label = ImageFont.truetype(FONT_BOLD, 19)
    f_note = ImageFont.truetype(FONT_REG, 16)
    f_cell = ImageFont.truetype(FONT_REG, 19)
    f_foot = ImageFont.truetype(FONT_REG, 17)

    dummy = Image.new("RGB", (10, 10), "white")
    dd = ImageDraw.Draw(dummy)

    title = "APESP — Delegacia Especializada de Estrangeiros index (Memória do Imigrante)"
    subtitle = ("Two rows exactly as returned by the public search JSON, captured 25 December 2026. "
                "This is a rendered table, not a screenshot of the APESP website.")
    sub_lines = wrap(dd, subtitle, f_sub, W - 2 * margin)

    head_row_h = 78
    rows = []
    y = 0
    for key, note in keys:
        lab_lines = wrap(dd, key, f_label, col_label - 28)
        if note:
            lab_lines += wrap(dd, note, f_note, col_label - 28)
        a_lines = wrap(dd, show(a.get(key)), f_cell, col1 - 28)
        m_lines = wrap(dd, show(m.get(key)), f_cell, col2 - 28)
        n = max(len(lab_lines), len(a_lines), len(m_lines))
        h = max(56, 20 + n * 26 + (len(lab_lines) - n if len(lab_lines) < n else 0) * 0)
        # label note lines are smaller; approximate extra height
        if note:
            h = max(h, 20 + (len(lab_lines) - len(wrap(dd, key, f_label, col_label - 28))) * 22 + max(len(a_lines), len(m_lines)) * 26)
        rows.append((key, note, lab_lines, a_lines, m_lines, h))
        y += h
    table_h = head_row_h + y
    foot_lines = [
        "Source: APESP, Memória do Imigrante — Delegacia de Estrangeiros index, https://web.arquivoestado.sp.gov.br/web/acervo/solicitacao_certidoes/delegacia (search endpoint pesquisaLivroDelegaciaEstrangeiro), accessed 25 December 2026.",
        "Values are unchanged from the captured JSON files research/schonberger/evidence_fredi_brazil/apesp_delegacia_Alfred_Schonberger_Eugen_Hanna_3273460.json and apesp_delegacia_Madeleine_Joan_Schonberger_Justus_2062279.json.",
        "Blank strings and JSON null are shown as \"\" (blank) and null. APESP displays “ano_entrada_alterado” under the label “Emissão R.E.” — the year the foreigner-registration card was issued, not an arrival year. Card images were not viewed.",
        "Archive sources: X132 (Alfred row) and X133 (Madeleine row). Artifact: a_apesp_delegacia_alfred_madeleine.",
    ]
    wrapped_foot = []
    for fl in foot_lines:
        wrapped_foot.extend(wrap(dd, fl, f_foot, W - 2 * margin))
    top = 34
    head_block_h = 44 + len(sub_lines) * 28 + 26 + head_row_h
    H = top + head_block_h + y + 34 + len(wrapped_foot) * 25 + 26
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)

    d.text((margin, top), title, font=f_title, fill=(24, 28, 34))
    yy = top + 48
    for ln in sub_lines:
        d.text((margin, yy), ln, font=f_sub, fill=(70, 76, 84)); yy += 28
    yy += 14

    # header
    x0 = margin; x1 = x0 + col_label; x2 = x1 + col1; x3 = x2 + col2
    d.rectangle([x0, yy, x3, yy + head_row_h], fill=(238, 232, 216))
    d.line([x0, yy, x3, yy], fill=(120, 104, 72), width=2)
    d.text((x0 + 14, yy + 12), "JSON field (exact key)", font=f_head, fill=(40, 34, 24))
    d.text((x1 + 14, yy + 12), "Alfred Schonberger — id 3273460", font=f_head, fill=(40, 34, 24))
    d.text((x2 + 14, yy + 12), "Madeleine Joan Schonberger Justus", font=f_head, fill=(40, 34, 24))
    d.text((x2 + 14, yy + 40), "id 2062279", font=f_head, fill=(40, 34, 24))
    yy += head_row_h
    for i, (key, note, lab_lines, a_lines, m_lines, h) in enumerate(rows):
        fill = (252, 250, 245) if i % 2 == 0 else (255, 255, 255)
        d.rectangle([x0, yy, x3, yy + h], fill=fill)
        d.line([x0, yy, x3, yy], fill=(196, 188, 172), width=1)
        ly = yy + 11
        nlabel = len(lab_lines)
        nkey = len(wrap(dd, key, f_label, col_label - 28))
        for li, ln in enumerate(lab_lines):
            if li < nkey:
                d.text((x0 + 14, ly), ln, font=f_label, fill=(40, 34, 24)); ly += 26
            else:
                d.text((x0 + 14, ly), ln, font=f_note, fill=(110, 92, 64)); ly += 22
        ay = yy + 11
        for ln in a_lines:
            d.text((x1 + 14, ay), ln, font=f_cell, fill=(24, 28, 34)); ay += 26
        my = yy + 11
        for ln in m_lines:
            d.text((x2 + 14, my), ln, font=f_cell, fill=(24, 28, 34)); my += 26
        yy += h
    d.line([x0, yy, x3, yy], fill=(120, 104, 72), width=2)
    d.line([x0, top + head_block_h - head_row_h, x0, yy], fill=(196, 188, 172), width=1)
    d.line([x1, top + head_block_h - head_row_h, x1, yy], fill=(196, 188, 172), width=1)
    d.line([x2, top + head_block_h - head_row_h, x2, yy], fill=(196, 188, 172), width=1)
    d.line([x3, top + head_block_h - head_row_h, x3, yy], fill=(196, 188, 172), width=1)
    yy += 22
    for ln in wrapped_foot:
        d.text((margin, yy), ln, font=f_foot, fill=(74, 74, 74)); yy += 25
    out_png = os.path.join(BR, "apesp_delegacia_render_alfred_3273460_madeleine_2062279_2026-12-25.png")
    im.save(out_png, "PNG", optimize=True)
    print("WROTE", out_png, im.size)
    return im


def save_doc(im, dst_rel, max_dim, quality, crop_white=False, is_png=False):
    im = to_rgb(im)
    if crop_white:
        im = trim_white(im)
    im = resize_to(im, max_dim)
    dst = os.path.join(SITE, dst_rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if is_png:
        im.save(dst, "PNG", optimize=True)
    else:
        im.save(dst, "JPEG", quality=quality, optimize=True, progressive=True)
    stem = os.path.splitext(os.path.basename(dst_rel))[0]
    thumb = resize_to(im.copy(), 480)
    thumb_path = os.path.join(SITE, "thumbs", stem + ".jpg")
    os.makedirs(os.path.dirname(thumb_path), exist_ok=True)
    thumb.save(thumb_path, "JPEG", quality=80, optimize=True, progressive=True)
    print("WROTE", dst_rel, im.size, os.path.getsize(dst) // 1024, "KB; thumb", thumb.size, os.path.getsize(thumb_path) // 1024, "KB")


def render_camexim_table():
    """Render the Camexim CNPJ data from the pass-2 excerpt (not a Receita screenshot)."""
    W = 1700
    margin = 56
    f_title = ImageFont.truetype(FONT_BOLD, 32)
    f_sub = ImageFont.truetype(FONT_REG, 21)
    f_sec = ImageFont.truetype(FONT_BOLD, 23)
    f_label = ImageFont.truetype(FONT_BOLD, 19)
    f_cell = ImageFont.truetype(FONT_REG, 19)
    f_head = ImageFont.truetype(FONT_BOLD, 19)
    f_foot = ImageFont.truetype(FONT_REG, 17)
    dummy = Image.new("RGB", (10, 10), "white")
    dd = ImageDraw.Draw(dummy)

    company = [
        ("Razão social", "CAMEXIM CAPTURA EXPORTACAO E IMPORTACAO LTDA"),
        ("Nome fantasia", "CAMEXIM"),
        ("CNPJ", "63.883.748/0001-08"),
        ("Matriz / Filial", "MATRIZ"),
        ("Data de Abertura", "20/11/1991"),
        ("Situação cadastral", "INAPTA"),
        ("Data da Situação Cadastral", "06/11/2018"),
        ("Motivo da Situação", "Omissão de Declarações"),
        ("Natureza jurídica", "2062 - Sociedade Empresária Limitada"),
        ("Porte", "Empresa de Pequeno Porte"),
        ("Atividade principal", "0311602 - Pesca de crustáceos e moluscos em água salgada"),
        ("Atividade secundária", "0312402 - Pesca de crustáceos e moluscos em água doce"),
        ("Endereço", "LOC ESTRADA DO TAPANA, 339 - ICOARACI - Belém - PA - CEP 66825-010"),
        ("Capital social", "R$ 0,00"),
    ]
    partners = [
        ("ALFRED SCHONBERGER", "Sócio-Administrador", "20/11/1991", "80 anos ou mais", "Pessoa Física"),
        ("EIVOR TERESIA MARGARETA SCHONBERGER", "Sócio-Administrador", "26/01/1996", "80 anos ou mais", "Pessoa Física"),
        ("PEDRO FERREIRA DA CUNHA", "Sócio-Administrador", "25/02/1999", "71 a 80 anos", "Pessoa Física"),
    ]
    foot_lines = [
        "Rendered 25 December 2026 from research/schonberger/evidence_fredi_brazil_pass2/camexim_cnpj_search_excerpts.txt (Brasil CNPJs, cnpj.biz and ConsultaSocio search-index renderings; Casa dos Dados mirror fetched directly; official Receita Federal page captcha-gated and not fetched).",
        "This is a rendered table, not a screenshot of Receita Federal or any mirror. No CPF numbers are reproduced. INAPTA (6 November 2018, omitted declarations) is an administrative status, not a death record.",
        "Archive sources: X156 (partner record) and X157 (Casa dos Dados mirror). Artifact: a_camexim_cnpj_alfred_eivor.",
    ]
    # layout
    lab_w = 400
    val_w = W - 2 * margin - lab_w
    rows = []
    for lab, val in company:
        vl = wrap(dd, val, f_cell, val_w - 28)
        rows.append((lab, vl, max(38, 14 + len(vl) * 25)))
    company_h = sum(r[2] for r in rows)
    cols = [500, 330, 230, 250, (W - 2 * margin) - 500 - 330 - 230 - 250]
    p_wrapped = []
    for p in partners:
        cells = [wrap(dd, v, f_cell, c - 24) for v, c in zip(p, cols)]
        h = 16 + max(len(c) for c in cells) * 25
        p_wrapped.append((cells, h))
    partners_h = 54 + sum(h for _, h in p_wrapped)
    title = "Receita Federal CNPJ open data (via mirrors) — CAMEXIM CAPTURA EXPORTACAO E IMPORTACAO LTDA"
    subtitle = "Belém (Pará), CNPJ 63.883.748/0001-08 — partners ALFRED SCHONBERGER (1991) and EIVOR TERESIA MARGARETA SCHONBERGER (1996); company inapta 2018. Rendered table, not a Receita screenshot."
    title_lines = wrap(dd, title, f_title, W - 2 * margin)
    sub_lines = wrap(dd, subtitle, f_sub, W - 2 * margin)
    foot_wrapped = []
    for fl in foot_lines:
        foot_wrapped.extend(wrap(dd, fl, f_foot, W - 2 * margin))
    top = 34
    H = (top + len(title_lines) * 42 + 8 + len(sub_lines) * 28 + 30 + 38 + company_h + 40 + 36 + partners_h + 30
         + len(foot_wrapped) * 25 + 34)
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    yy = top
    for ln in title_lines:
        d.text((margin, yy), ln, font=f_title, fill=(24, 28, 34)); yy += 42
    yy += 8
    for ln in sub_lines:
        d.text((margin, yy), ln, font=f_sub, fill=(70, 76, 84)); yy += 28
    yy += 16
    # company table
    x0 = margin; x1 = x0 + lab_w; x2 = W - margin
    d.rectangle([x0, yy, x2, yy + 38], fill=(238, 232, 216))
    d.line([x0, yy, x2, yy], fill=(120, 104, 72), width=2)
    d.text((x0 + 14, yy + 7), "Informações da empresa (as captured)", font=f_head, fill=(40, 34, 24))
    d.line([x1, yy, x1, yy + 38], fill=(196, 188, 172), width=1)
    yy += 38
    company_rows_top = yy
    for i, (lab, vl, h) in enumerate(rows):
        fill = (252, 250, 245) if i % 2 == 0 else (255, 255, 255)
        d.rectangle([x0, yy, x2, yy + h], fill=fill)
        d.line([x0, yy, x2, yy], fill=(196, 188, 172), width=1)
        d.text((x0 + 14, yy + 8), lab, font=f_label, fill=(40, 34, 24))
        ty = yy + 8
        for ln in vl:
            d.text((x1 + 14, ty), ln, font=f_cell, fill=(24, 28, 34)); ty += 25
        yy += h
    d.line([x0, yy, x2, yy], fill=(120, 104, 72), width=2)
    d.line([x1, company_rows_top, x1, yy], fill=(196, 188, 172), width=1)
    yy += 32
    d.text((margin, yy), "Quadro de Sócios e Administradores", font=f_sec, fill=(40, 34, 24))
    yy += 40
    # partner table
    heads = ["Nome", "Qualificação", "Entrada na sociedade", "Faixa etária", "Tipo"]
    x = x0
    d.rectangle([x0, yy, x2, yy + 40], fill=(238, 232, 216))
    for htxt, c in zip(heads, cols):
        d.text((x + 12, yy + 8), htxt, font=f_head, fill=(40, 34, 24))
        x += c
    d.line([x0, yy, x2, yy], fill=(120, 104, 72), width=2)
    yy += 40
    partner_rows_top = yy
    for i, (cells, h) in enumerate(p_wrapped):
        fill = (252, 250, 245) if i % 2 == 0 else (255, 255, 255)
        d.rectangle([x0, yy, x2, yy + h], fill=fill)
        d.line([x0, yy, x2, yy], fill=(196, 188, 172), width=1)
        x = x0
        for cl, c in zip(cells, cols):
            ty = yy + 8
            for ln in cl:
                d.text((x + 12, ty), ln, font=f_cell, fill=(24, 28, 34)); ty += 25
            x += c
        yy += h
    d.line([x0, yy, x2, yy], fill=(120, 104, 72), width=2)
    # vertical separators partner table
    x = x0
    for c in cols[:-1]:
        x += c
        d.line([x, partner_rows_top, x, yy], fill=(196, 188, 172), width=1)
    yy += 24
    for ln in foot_wrapped:
        d.text((margin, yy), ln, font=f_foot, fill=(74, 74, 74)); yy += 25
    out_png = os.path.join(ROOT, "research", "schonberger", "evidence_fredi_brazil_pass2",
                           "camexim_cnpj_render_alfred_eivor_2026-12-25.png")
    im.save(out_png, "PNG", optimize=True)
    print("WROTE", out_png, im.size)
    return im


def main():
    save_doc(Image.open(os.path.join(EU, "ancestry_alfredo.png")),
             "docs/ancestry_rio_alfredo_schonberger_search_2026-12-25.jpg", 1600, 88)
    save_doc(Image.open(os.path.join(EU, "descopera_jeno_marriage.png")),
             "docs/descopera_oradea_marriages_1913-1914_jeno_index.jpg", 1600, 88)
    save_doc(Image.open(os.path.join(EU, "descopera_gabriella.png")),
             "docs/descopera_oradea_births_1916-1918_gabriella_index.jpg", 1600, 88)
    ap = render_apesp_table()
    ap.save(os.path.join(SITE, "docs", "apesp_delegacia_alfred_3273460_madeleine_2062279.png"), "PNG", optimize=True)
    # thumbnail for the APESP render
    thumb = resize_to(ap.copy(), 480)
    thumb.save(os.path.join(SITE, "thumbs", "apesp_delegacia_alfred_3273460_madeleine_2062279.jpg"), "JPEG", quality=80, optimize=True, progressive=True)
    print("WROTE docs/apesp_delegacia_alfred_3273460_madeleine_2062279.png", ap.size,
          os.path.getsize(os.path.join(SITE, "docs", "apesp_delegacia_alfred_3273460_madeleine_2062279.png")) // 1024, "KB; thumb", thumb.size)
    seg = Image.open(os.path.join(BR, "segerstedt_live_ps01_275_redacted_2026-12-25.png"))
    save_doc(seg, "docs/segerstedt_alfredo_schonberger_eivor_redacted_2026-12-25.jpg", 1600, 88, crop_white=True)
    cx = render_camexim_table()
    cx.save(os.path.join(SITE, "docs", "camexim_cnpj_alfred_eivor_belem_2026-12-25.png"), "PNG", optimize=True)
    cthumb = resize_to(cx.copy(), 480)
    cthumb.save(os.path.join(SITE, "thumbs", "camexim_cnpj_alfred_eivor_belem_2026-12-25.jpg"), "JPEG", quality=80, optimize=True, progressive=True)
    print("WROTE docs/camexim_cnpj_alfred_eivor_belem_2026-12-25.png", cx.size,
          os.path.getsize(os.path.join(SITE, "docs", "camexim_cnpj_alfred_eivor_belem_2026-12-25.png")) // 1024, "KB; thumb", cthumb.size)
    # Europe pass-2 register images (read directly from Descoperă PDFs; no huge PDFs copied)
    save_doc(Image.open(os.path.join(EP2, "marriage_entry141_crop_p005.png")),
             "docs/schonberger_marriage_1914_entry141.jpg", 1800, 86)
    save_doc(Image.open(os.path.join(EP2, "gabriella_entry385_full_p017.png")),
             "docs/schonberger_gabriella_1918_entry385.jpg", 1800, 86)
    save_doc(Image.open(os.path.join(EP2, "magdolna_entry431_full_p034.png")),
             "docs/schonberger_magdolna_1916_entry431.jpg", 1800, 86)


if __name__ == "__main__":
    main()
