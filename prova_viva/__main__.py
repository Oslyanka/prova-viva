from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

from .validador import gerar_markdown, validar


def main(argv: list[str] | None = None) -> int:
    args = argv or sys.argv[1:]
    if len(args) != 1:
        print("uso: python -m prova_viva caminho/cenarios.json", file=sys.stderr)
        return 2

    cenarios = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    resultados = []
    for cenario in cenarios:
        resposta = _executar(cenario)
        resultados.append(validar(cenario["nome"], cenario["esperado"], resposta))

    print(gerar_markdown(resultados))
    return 0


def _executar(cenario: dict) -> dict:
    dados = None
    if "body" in cenario:
        dados = json.dumps(cenario["body"]).encode("utf-8")
    req = urllib.request.Request(cenario["url"], data=dados, method=cenario.get("metodo", "GET"))
    req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req, timeout=5) as resposta:
        body = json.loads(resposta.read().decode("utf-8") or "{}")
        return {"status": resposta.status, "body": body}
