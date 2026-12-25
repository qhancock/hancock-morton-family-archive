#!/usr/bin/env python
"""Query APESP Delegacia de Estrangeiros index (foreigner registration cards, Sao Paulo 1939-1984)."""
import sys, json, urllib.parse, time
sys.path.insert(0, r"C:\Users\Quinn\HancockFamilyHistory\research\schonberger")
import apesp_query as a

REF = "https://web.arquivoestado.sp.gov.br/web/acervo/solicitacao_certidoes/delegacia"


def deleg(nome="", nome_mae="", nome_pai="", nacionalidade="", ano_entrada="", carteira="", numero=""):
    frm = urllib.parse.urlencode({"nome": nome, "nome_mae": nome_mae, "nome_pai": nome_pai,
                                  "nacionalidade": nacionalidade, "ano_entrada": ano_entrada,
                                  "carteira_identidade": carteira, "numero_registro": numero})
    return a.post("pesquisaLivroDelegaciaEstrangeiro", {"frm": frm, "page": 1, "limit": 30}, referer=REF)


if __name__ == "__main__":
    for q in sys.argv[1:]:
        st, tx = deleg(nome=q)
        print("=====", q, st)
        print(tx[:4000])
        time.sleep(1.0)
