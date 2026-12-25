#!/usr/bin/env python
"""Query APESP Delegacia de Estrangeiros index, page through results, and save raw JSON."""
import sys, json, urllib.parse, time, os
sys.path.insert(0, r"C:\Users\Quinn\HancockFamilyHistory\research\schonberger")
import apesp_query as a

REF = "https://web.arquivoestado.sp.gov.br/web/acervo/solicitacao_certidoes/delegacia"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "search_log")
os.makedirs(OUT, exist_ok=True)


def deleg_page(nome="", page=1, limit=30, **kw):
    d = {"nome": nome, "nome_mae": kw.get("nome_mae", ""), "nome_pai": kw.get("nome_pai", ""),
         "nacionalidade": kw.get("nacionalidade", ""), "ano_entrada": kw.get("ano_entrada", ""),
         "carteira_identidade": "", "numero_registro": kw.get("numero_registro", "")}
    frm = urllib.parse.urlencode(d)
    for attempt in range(4):
        st, tx = a.post("pesquisaLivroDelegaciaEstrangeiro", {"frm": frm, "page": page, "limit": limit}, referer=REF)
        if st == 200:
            try:
                return json.loads(tx)
            except Exception:
                pass
        time.sleep(3 + attempt * 3)
    return {"status": False, "raw": tx[:500]}


def all_deleg(nome="", **kw):
    res = []
    page = 1
    while True:
        j = deleg_page(nome, page=page, limit=30, **kw)
        if not j.get("status"):
            print("  no/err for", nome, page, str(j)[:200])
            break
        res.extend(j.get("dados") or [])
        tp = int(j.get("total_paginas") or 1)
        if page >= tp:
            print("  ", nome, "total_registro", j.get("total_registro"), "fetched", len(res), "pages", tp)
            break
        page += 1
        time.sleep(1.5)
    return res


if __name__ == "__main__":
    for q in sys.argv[1:]:
        rows = all_deleg(q)
        fn = os.path.join(OUT, "apesp_delegacia_" + "".join(c if c.isalnum() else "_" for c in q) + ".json")
        with open(fn, "w", encoding="utf-8") as f:
            json.dump(rows, f, ensure_ascii=False, indent=1)
        for r in rows:
            print(" | ".join(str(r.get(k, "")) for k in ["id_estrangeiro_pk", "nome_completo_original", "estado_civil", "numero_certificado", "numero_registro", "nacionalidade_original", "nome_completo_pai_original", "nome_completo_mae_original", "ano_entrada_alterado", "numero_pagina"]))
        time.sleep(2)
