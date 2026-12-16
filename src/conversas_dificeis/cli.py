"""CLI do ARA 204 · Conversas Difíceis."""
from __future__ import annotations

import json
import sys

from .core import demo_texto, formatar, grafico_svg, planejar
from .server import servir

VERSAO = "1.0.0"
USO = """ARA 204 · Conversas Difíceis — diálogos delicados com respeito e clareza

Uso:
  ara204 demo                        demonstração determinística offline
  ara204 planejar <arquivo.json>     planeja a partir de {"tema","relacao","fatos","sentimentos","pedido",...}
  ara204 grafico [saida.svg]         gera o gráfico SVG da tensão por etapa
  ara204 serve                       página local em http://127.0.0.1:2040
  ara204 --version                   versão

Tudo roda local e privado: nada sai da sua máquina."""


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    comando = args[0] if args else "ajuda"
    if comando in ("--version", "-v"):
        print(f"ara204 {VERSAO}")
    elif comando == "demo":
        sys.stdout.write(demo_texto())
    elif comando == "planejar":
        if len(args) < 2:
            print("uso: ara204 planejar <arquivo.json>", file=sys.stderr)
            return 2
        with open(args[1], encoding="utf-8") as f:
            entrada = json.load(f)
        sys.stdout.write(formatar(planejar(entrada)))
    elif comando == "grafico":
        saida = args[1] if len(args) >= 2 else "assets/grafico.svg"
        with open(saida, "w", encoding="utf-8") as f:
            f.write(grafico_svg())
        print(f"gráfico escrito em {saida}")
    elif comando == "serve":
        servir()
    else:
        print(USO)
        return 0 if comando in ("ajuda", "--help") else 2
    return 0
