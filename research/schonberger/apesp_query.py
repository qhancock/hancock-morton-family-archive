#!/usr/bin/env python
"""Query APESP Memoria do Imigrante public search endpoints (Hospedaria, Lista de Bordo, Delegacia)."""
import sys, json, urllib.parse, urllib.request, gzip, io, time

BASE = "https://web.arquivoestado.sp.gov.br/web/acervo/memoria_imigrante/"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"


def post(path, data, referer="https://web.arquivoestado.sp.gov.br/web/acervo/solicitacao_certidoes/hospedaria"):
    body = urllib.parse.urlencode(data, encoding="utf-8").encode("utf-8")
    req = urllib.request.Request(BASE + path, data=body, headers={
        "User-Agent": UA, "X-Requested-With": "XMLHttpRequest", "Referer": referer,
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "Accept": "application/json, text/javascript, */*; q=0.01",
        "Accept-Encoding": "gzip, deflate",
    })
    try:
        r = urllib.request.urlopen(req, timeout=90)
        raw = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            raw = gzip.decompress(raw)
        return r.status, raw.decode("utf-8", "replace")
    except Exception as e:
        return None, "ERR " + repr(e)


def hospedaria(sobrenome="", nome="", ano="", vapor="", limit=20, page=1):
    frm = urllib.parse.urlencode({"nome": nome, "sobrenome": sobrenome, "vapor_pesq": vapor,
                                  "ano_pesq": ano, "familia_pesq": "", "livro_pesq": ""})
    return post("pesquisaLivroHospedaria", {"frm": frm, "page": page, "limit": limit})


def lista_bordo(navio="", nome="", sobrenome="", ano="", limit=20, page=1):
    # field names to be confirmed from page
    frm = urllib.parse.urlencode({"navio": navio, "nome": nome, "sobrenome": sobrenome, "ano": ano})
    return post("pesquisaListaBordo", {"frm": frm, "page": page, "limit": limit},
                referer="https://web.arquivoestado.sp.gov.br/web/acervo/solicitacao_certidoes/lista_passageiros_pesquisa")


if __name__ == "__main__":
    mode = sys.argv[1]
    for val in sys.argv[2:]:
        if mode == "hosp":
            st, tx = hospedaria(sobrenome=val)
        elif mode == "hospnome":
            st, tx = hospedaria(nome=val, sobrenome="Schonberger")
        else:
            st, tx = lista_bordo(sobrenome=val)
        print("=====", mode, val, st)
        print(tx[:3000])
        time.sleep(1.0)
