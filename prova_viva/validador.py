from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ResultadoCenario:
    nome: str
    ok: bool
    detalhes: list[str]


def validar(nome: str, esperado: dict, resposta: dict) -> ResultadoCenario:
    detalhes: list[str] = []
    if resposta.get("status") != esperado.get("status"):
        detalhes.append(f"status esperado {esperado.get('status')}, recebido {resposta.get('status')}")

    corpo = resposta.get("body", {})
    for campo in esperado.get("campos_obrigatorios", []):
        if campo not in corpo:
            detalhes.append(f"campo ausente no body: {campo}")

    return ResultadoCenario(nome, not detalhes, detalhes or ["cenario passou"])


def gerar_markdown(resultados: list[ResultadoCenario]) -> str:
    linhas = ["# relatorio de testes", ""]
    for resultado in resultados:
        marcador = "OK" if resultado.ok else "FALHA"
        linhas.append(f"## {resultado.nome} - {marcador}")
        for detalhe in resultado.detalhes:
            linhas.append(f"- {detalhe}")
        linhas.append("")
    return "\n".join(linhas)
