"""Núcleo do ARA 204 · Conversas Difíceis.

Planeja um diálogo delicado com respeito e clareza: estima a tensão,
monta um roteiro em etapas (abertura → fato → impacto → escuta →
pedido → acordo), aponta riscos de linguagem e sugere frases em
primeira pessoa. Tudo local, determinístico e offline; segredos que
aparecerem na entrada são mascarados na saída.
"""
from __future__ import annotations

import re

_RE_SEGREDO_KV = re.compile(r"\b(senha|token|api[_-]?key|segredo|secret)\s*[:=]\s*\S+", re.I)
_RE_SEGREDO_SK = re.compile(r"\bsk-[A-Za-z0-9_-]{8,}\b")
_RE_BEARER = re.compile(r"\bbearer\s+[A-Za-z0-9._-]{8,}", re.I)

ABSOLUTOS = ["sempre", "nunca", "toda vez", "ninguém", "ninguem", "todo mundo", "jamais"]
ROTULOS = ["preguiçoso", "preguicoso", "egoísta", "egoista", "incompetente",
           "irresponsável", "irresponsavel", "folgado", "manipulador"]
AMEACAS = ["se não", "se nao", "ou então", "ou entao", "vou embora", "acabou",
           "você vai ver", "voce vai ver", "última chance", "ultima chance"]

TENSAO_BASE = {
    "chefia": 66, "cliente": 58, "parceiro": 62, "parceira": 62,
    "familia": 60, "família": 60, "amigo": 45, "amiga": 45,
    "colega": 52, "vizinho": 50, "vizinha": 50,
}


def mascarar(texto: str) -> tuple[str, int]:
    n = 0

    def kv(m: re.Match) -> str:
        nonlocal n
        n += 1
        trecho = m.group(0)
        i = max(trecho.find(":"), trecho.find("="))
        return trecho[: i + 1] + " •••"

    def troca(rotulo: str):
        def f(_m: re.Match) -> str:
            nonlocal n
            n += 1
            return rotulo
        return f

    texto = _RE_SEGREDO_KV.sub(kv, texto)
    texto = _RE_SEGREDO_SK.sub(troca("•••"), texto)
    texto = _RE_BEARER.sub(troca("Bearer •••"), texto)
    return texto, n


def _limpar(valor, contador: list[int]) -> str:
    texto, n = mascarar(str(valor or "").strip())
    contador[0] += n
    return texto


def _lista(valor, contador: list[int]) -> list[str]:
    if isinstance(valor, str):
        valor = [v for v in valor.split("\n") if v.strip()]
    return [_limpar(v, contador) for v in (valor or []) if str(v).strip()]


def _contem(texto: str, termos: list[str]) -> list[str]:
    return [t for t in termos if t in texto]


def planejar(entrada: dict) -> dict:
    """Monta o plano da conversa a partir da entrada (dict JSON)."""
    contador = [0]
    tema = _limpar(entrada.get("tema"), contador) or "um assunto importante"
    relacao = _limpar(entrada.get("relacao"), contador).lower() or "colega"
    objetivo = _limpar(entrada.get("objetivo"), contador)
    fatos = _lista(entrada.get("fatos"), contador)
    sentimentos = _lista(entrada.get("sentimentos"), contador)
    pedido = _limpar(entrada.get("pedido"), contador)
    limite = _limpar(entrada.get("limite"), contador)
    pessoa = _limpar(entrada.get("pessoa"), contador)

    tudo = " ".join([tema, objetivo, pedido, limite, *fatos, *sentimentos]).lower()
    absolutos = _contem(tudo, ABSOLUTOS)
    rotulos = _contem(tudo, ROTULOS)
    ameacas = _contem(tudo, AMEACAS)

    tensao = TENSAO_BASE.get(relacao, 55)
    tensao += 7 * len(absolutos) + 10 * len(rotulos) + 9 * len(ameacas)
    if not fatos:
        tensao += 8
    if not pedido:
        tensao += 6
    if sentimentos:
        tensao -= 5
    if objetivo:
        tensao -= 4
    tensao = max(5, min(97, tensao))
    nivel = "baixa" if tensao < 40 else "moderada" if tensao < 65 else "alta" if tensao < 85 else "muito alta"

    fato1 = fatos[0] if fatos else "o que aconteceu na última vez (descreva só o fato, sem rótulo)"
    sentimento1 = sentimentos[0] if sentimentos else "preocupado(a)"
    pedido_txt = pedido or "combinarmos um próximo passo concreto, com prazo"
    nome = f", {pessoa}" if pessoa else ""

    # Curva de tensão por etapa: sobe no fato/impacto, desce na escuta/acordo.
    curva = [max(5, tensao - 18), min(97, tensao + 6), min(97, tensao + 10),
             max(5, tensao - 6), max(5, tensao - 14), max(5, tensao - 26)]
    etapas = [
        {"titulo": "Abertura segura", "tensao": curva[0],
         "objetivo": "sinalizar cuidado e pedir permissão para o tema",
         "fala": f"Posso falar com você sobre {tema}{nome}? É importante para mim e quero resolver junto, sem briga.",
         "evitar": "começar com acusação ou pegar a pessoa de surpresa"},
        {"titulo": "Fato observável", "tensao": curva[1],
         "objetivo": "descrever o que aconteceu, sem interpretar intenção",
         "fala": f"O que eu observei foi: {fato1}.",
         "evitar": "absolutos (sempre/nunca) e rótulos sobre a pessoa"},
        {"titulo": "Impacto em primeira pessoa", "tensao": curva[2],
         "objetivo": "dizer como isso afeta você, sem culpar",
         "fala": f"Quando isso acontece, eu me sinto {sentimento1} e isso atrapalha o que combinamos.",
         "evitar": "“você me faz sentir…” — troque por “eu me sinto…”"},
        {"titulo": "Escuta de verdade", "tensao": curva[3],
         "objetivo": "ouvir o outro lado antes de propor",
         "fala": "Como você vê essa situação? Quero entender o seu lado antes de a gente decidir qualquer coisa.",
         "evitar": "interromper ou já rebater a primeira frase"},
        {"titulo": "Pedido concreto", "tensao": curva[4],
         "objetivo": "um pedido específico, possível e com prazo",
         "fala": f"Você topa {pedido_txt}? Se não der assim, o que funcionaria para você?",
         "evitar": "pedido vago (“seja mais responsável”) ou ultimato"},
        {"titulo": "Acordo e próximo passo", "tensao": curva[5],
         "objetivo": "fechar com combinado verificável e agradecimento",
         "fala": "Então combinamos isso e revisamos na próxima semana, pode ser? Obrigado por conversar comigo.",
         "evitar": "sair sem combinado ou sem data para revisar"},
    ]

    riscos, sugestoes = [], []
    if absolutos:
        riscos.append("absolutos na sua descrição: " + ", ".join(absolutos))
        sugestoes.append("troque sempre/nunca por um episódio concreto com data")
    if rotulos:
        riscos.append("rótulos sobre a pessoa: " + ", ".join(rotulos))
        sugestoes.append("descreva o comportamento, não o caráter da pessoa")
    if ameacas:
        riscos.append("tom de ultimato: " + ", ".join(ameacas))
        sugestoes.append("separe limite (o que você fará) de ameaça (punir o outro)")
    if not fatos:
        riscos.append("nenhum fato concreto listado")
        sugestoes.append("anote 1–2 episódios observáveis antes da conversa")
    if not pedido:
        riscos.append("pedido ainda não formulado")
        sugestoes.append("formule um pedido específico e negociável")
    if limite:
        sugestoes.append(f"seu limite, dito com calma: “{limite}”")
    if contador[0]:
        riscos.append("segredo detectado e mascarado na saída")
        sugestoes.append("não leve senha/token para a conversa; use um cofre de senhas")
    if not riscos:
        riscos.append("nenhum risco de linguagem detectado")
    if not sugestoes:
        sugestoes.append("você está pronto(a): escolha um momento calmo e privado")

    return {
        "tema": tema, "relacao": relacao, "tensao": tensao, "nivel": nivel,
        "etapas": etapas, "riscos": riscos, "sugestoes": sugestoes,
        "checklist": [
            "escolher momento calmo, privado e sem pressa",
            "levar os fatos anotados (episódios, não rótulos)",
            "falar em primeira pessoa (“eu me sinto…”)",
            "ouvir até o fim antes de responder",
            "fechar com combinado concreto e data de revisão",
        ],
        "plano_b": ("Se a tensão passar do ponto, pause com respeito: "
                    "“Quero continuar, mas preciso de 20 minutos para esfriar a cabeça. "
                    "Voltamos às [hora combinada], pode ser?” — e volte mesmo."),
        "segredos_mascarados": contador[0],
    }


ENTRADA_DEMO = {
    "tema": "os prazos do relatório semanal",
    "relacao": "colega",
    "pessoa": "Rafael",
    "objetivo": "combinar um prazo que os dois consigam cumprir",
    "fatos": ["nas últimas três semanas o relatório chegou na sexta à noite, depois do combinado de quinta"],
    "sentimentos": ["sobrecarregado"],
    "pedido": "enviar a primeira versão até quinta às 16h, ou me avisar na quarta se atrasar",
    "limite": "se atrasar de novo, vou precisar escalar o prazo com a liderança",
}


def formatar(plano: dict) -> str:
    linhas = [
        f"ARA 204 · Conversas Difíceis — tema: {plano['tema']} (relação: {plano['relacao']})",
        f"Termômetro de tensão: {plano['tensao']}/100 ({plano['nivel']})",
        "Roteiro em etapas:",
    ]
    for i, e in enumerate(plano["etapas"], 1):
        linhas.append(f"  {i}. {e['titulo']} (tensão {e['tensao']}) — {e['objetivo']}")
        linhas.append(f"     Fala: “{e['fala']}”")
        linhas.append(f"     Evitar: {e['evitar']}")
    linhas.append("Riscos de linguagem:")
    linhas += [f"  - {r}" for r in plano["riscos"]]
    linhas.append("Sugestões:")
    linhas += [f"  - {s}" for s in plano["sugestoes"]]
    linhas.append("Checklist:")
    linhas += [f"  [ ] {c}" for c in plano["checklist"]]
    linhas.append("Plano B: " + plano["plano_b"])
    linhas.append(f"Segredos mascarados: {plano['segredos_mascarados']}")
    return "\n".join(linhas) + "\n"


def demo_texto() -> str:
    return ("Demo determinística (dados fictícios, referência fixa 2026-12-16)\n\n"
            + formatar(planejar(ENTRADA_DEMO)))


def grafico_svg() -> str:
    plano = planejar(ENTRADA_DEMO)
    etapas = plano["etapas"]
    pontos = []
    for i, e in enumerate(etapas):
        x = 90 + i * 108
        y = 300 - round(e["tensao"] * 2.2)
        pontos.append((x, y, e))
    linha = " ".join(f"{x},{y}" for x, y, _ in pontos)
    partes = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="720" height="400" viewBox="0 0 720 400">',
        '<rect width="720" height="400" rx="24" fill="#150826"/>',
        '<text x="36" y="52" font-family="sans-serif" font-size="24" font-weight="700" fill="#f3eaff">ARA 204 · Conversas Difíceis</text>',
        '<text x="36" y="80" font-family="sans-serif" font-size="14" fill="#b79ce0">Tensão estimada ao longo do roteiro da demo</text>',
        f'<polyline points="{linha}" fill="none" stroke="#c084fc" stroke-width="4" stroke-linejoin="round"/>',
    ]
    for x, y, e in pontos:
        partes.append(f'<circle cx="{x}" cy="{y}" r="9" fill="#a855f7" stroke="#f3eaff" stroke-width="2"/>')
        partes.append(f'<text x="{x}" y="{y - 18}" font-family="sans-serif" font-size="15" font-weight="700" fill="#e9d5ff" text-anchor="middle">{e["tensao"]}</text>')
        rotulo = e["titulo"].split()[0]
        partes.append(f'<text x="{x}" y="340" font-family="sans-serif" font-size="13" fill="#b79ce0" text-anchor="middle">{rotulo}</text>')
    partes.append(f'<text x="36" y="378" font-family="sans-serif" font-size="13" fill="#b79ce0">Tensão geral: {plano["tensao"]}/100 ({plano["nivel"]}) · gerado pelo próprio ara204 (comando grafico)</text>')
    partes.append("</svg>")
    return "\n".join(partes) + "\n"
