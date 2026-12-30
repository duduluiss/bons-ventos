"""Atualiza os pontos de balneabilidade da Lagoa da Conceição a partir do IMA/SC."""
import json
import os
import ssl
import urllib.request
from datetime import datetime

URL = "https://balneabilidade.ima.sc.gov.br/relatorio/mapa"
OUT_JSON = os.path.join(os.path.dirname(__file__), "..", "data", "balneabilidade.json")
OUT_JS = os.path.join(os.path.dirname(__file__), "..", "data", "balneabilidade.js")


def main():
    ctx = ssl.create_default_context()
    req = urllib.request.Request(
        URL,
        data=b"{}",
        method="POST",
        headers={
            "User-Agent": "Mozilla/5.0",
            "Accept": "application/json",
            "Content-Type": "application/json",
            "Origin": "https://balneabilidade.ima.sc.gov.br",
            "Referer": "https://balneabilidade.ima.sc.gov.br/",
        },
    )
    with urllib.request.urlopen(req, timeout=60, context=ctx) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    pts = [
        {
            "ponto": p.get("PONTO_NOME"),
            "local": p.get("LOCALIZACAO"),
            "lat": float(p["LATITUDE"]),
            "lon": float(p["LONGITUDE"]),
            "ultima_coleta": p.get("ULTIMA_COLETA"),
            "condicao": p.get("CONDICAO"),
        }
        for p in data
        if p.get("MUNICIPIO") == "Florianópolis"
        and p.get("BALNEARIO") == "Lagoa da Conceição"
    ]

    ativos = [p for p in pts if p["condicao"] in ("PRÓPRIO", "IMPRÓPRIO")]
    proprios = sum(1 for p in ativos if p["condicao"] == "PRÓPRIO")

    payload = {
        "fonte": "IMA/SC (balneabilidade.ima.sc.gov.br)",
        "atualizado_em": datetime.now().isoformat(timespec="seconds"),
        "resumo": {
            "proprios": proprios,
            "improprios": len(ativos) - proprios,
            "suspensos": len(pts) - len(ativos),
            "total_ativos": len(ativos),
        },
        "pontos": sorted(pts, key=lambda x: x["ponto"] or ""),
    }

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    with open(OUT_JS, "w", encoding="utf-8") as f:
        f.write("window.IMA_BALNEABILIDADE = ")
        json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")

    print(
        f"OK: {proprios}/{len(ativos)} próprios "
        f"({payload['resumo']['suspensos']} suspenso) -> {OUT_JSON}"
    )
    for p in payload["pontos"]:
        print(f"  {p['ponto']:9s} | {p['condicao']:15s} | {p['ultima_coleta']} | {p['local']}")


if __name__ == "__main__":
    main()
