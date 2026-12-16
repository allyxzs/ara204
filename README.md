# ARA 204 · Conversas Difíceis

![Demonstração do ARA 204](assets/demo.gif)

<p align="center"><img src="assets/logo.svg" width="120" alt="Logo do ARA 204"></p>

> **Diálogos delicados com respeito e clareza.** Prepare a conversa antes: termômetro de tensão, roteiro em seis etapas com falas sugeridas e os riscos de linguagem que fazem a outra pessoa se fechar.

O ARA 204 é um agente **local e privado** da família ARA (Comunicação & Comunidades). Roda só na sua máquina, em `127.0.0.1:2040`, sem rede externa, sem CDN, sem telemetria e só com a biblioteca padrão do Python. O que você prepara aqui não sai do seu computador.

## O que ele faz

- **Termômetro de tensão** (0–100): parte da relação (chefia, parceiro, família, amigo, cliente…) e sobe com absolutos (“sempre/nunca”), rótulos e ultimatos; desce quando há fatos concretos, sentimentos nomeados e objetivo claro.
- **Roteiro em etapas verticais**: abertura segura → fato observável → impacto em primeira pessoa (“eu me sinto…”) → escuta de verdade → pedido concreto → acordo com revisão. Cada etapa traz objetivo, fala sugerida, o que evitar e a tensão estimada naquele momento (a curva sobe no fato/impacto e desce na escuta/acordo).
- **Riscos de linguagem** detectados na sua própria descrição, com a troca recomendada.
- **Checklist + plano B**: como pausar com respeito se a conversa esquentar — e voltar.
- **Segredos mascarados**: senha/token na entrada são escondidos (`•••`) em toda a saída.
- **Página roxa escura** de vidro fosco, com o roteiro como linha do tempo vertical e o termômetro como herói lateral.

![Print da interface](assets/print.png)

![Gráfico da tensão por etapa](assets/grafico.svg)

## Exemplo conferido (demo)

```console
$ ./bin/ara204 demo
Demo determinística (dados fictícios, referência fixa 2026-12-16)

ARA 204 · Conversas Difíceis — tema: os prazos do relatório semanal (relação: colega)
Termômetro de tensão: 43/100 (moderada)
Roteiro em etapas:
  1. Abertura segura (tensão 25) — sinalizar cuidado e pedir permissão para o tema
     Fala: “Posso falar com você sobre os prazos do relatório semanal, Rafael? É importante para mim e quero resolver junto, sem briga.”
     Evitar: começar com acusação ou pegar a pessoa de surpresa
  2. Fato observável (tensão 49) — descrever o que aconteceu, sem interpretar intenção
     Fala: “O que eu observei foi: nas últimas três semanas o relatório chegou na sexta à noite, depois do combinado de quinta.”
     Evitar: absolutos (sempre/nunca) e rótulos sobre a pessoa
  3. Impacto em primeira pessoa (tensão 53) — dizer como isso afeta você, sem culpar
     Fala: “Quando isso acontece, eu me sinto sobrecarregado e isso atrapalha o que combinamos.”
     Evitar: “você me faz sentir…” — troque por “eu me sinto…”
  4. Escuta de verdade (tensão 37) — ouvir o outro lado antes de propor
     Fala: “Como você vê essa situação? Quero entender o seu lado antes de a gente decidir qualquer coisa.”
     Evitar: interromper ou já rebater a primeira frase
  5. Pedido concreto (tensão 29) — um pedido específico, possível e com prazo
     Fala: “Você topa enviar a primeira versão até quinta às 16h, ou me avisar na quarta se atrasar? Se não der assim, o que funcionaria para você?”
     Evitar: pedido vago (“seja mais responsável”) ou ultimato
  6. Acordo e próximo passo (tensão 17) — fechar com combinado verificável e agradecimento
     Fala: “Então combinamos isso e revisamos na próxima semana, pode ser? Obrigado por conversar comigo.”
     Evitar: sair sem combinado ou sem data para revisar
Riscos de linguagem:
  - nenhum risco de linguagem detectado
Sugestões:
  - seu limite, dito com calma: “se atrasar de novo, vou precisar escalar o prazo com a liderança”
```

## Como rodar

Requer Python 3.12+ (só biblioteca padrão).

```console
./bin/ara204 demo                          # demonstração offline
./bin/ara204 planejar exemplo/conversa.json
./bin/ara204 grafico assets/grafico.svg    # regenera o gráfico (determinístico)
./bin/ara204 serve                         # página em http://127.0.0.1:2040
./bin/ara204 --version
make check                                 # testes + gráfico byte a byte + demo + exemplo
```

A entrada do `planejar` é um JSON com `tema`, `relacao`, `pessoa`, `objetivo`, `fatos[]`, `sentimentos[]`, `pedido` e `limite` (veja `exemplo/conversa.json`).

## API local (JSON)

| Rota | Descrição |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara204","porta":2040}` |
| `GET /api/demo` | plano da conversa de demonstração |
| `POST /api/planejar` | corpo com tema/relação/fatos/sentimentos/pedido → tensão, etapas, riscos, checklist e plano B |

## Testes

11 testes (`python3 -m unittest discover -s tests`): roteiro completo, absolutos/rótulos aumentando a tensão, avisos sem fatos/pedido, base por relação, mascaramento, demo/gráfico determinísticos e servidor (health, demo, POST, JSON ruim, página). CI em `ubuntu-24.04` roda testes, demo, exemplo e confere o gráfico byte a byte.

## Privacidade e limites honestos

- Preparação 100% local: nenhuma conversa é gravada, enviada ou analisada fora da sua máquina.
- O termômetro é uma heurística de preparação, não uma medida da outra pessoa.
- **Isto não substitui ajuda profissional.** Em situações de violência, abuso, risco ou sofrimento intenso, procure apoio especializado (terapia, mediação, serviços de proteção) em vez de tentar resolver sozinho(a) com um roteiro.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
