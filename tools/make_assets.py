#!/usr/bin/env python3
"""Gera logo.svg, print.png e demo.gif do ARA 204 (PIL, offline)."""
import os

from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
os.makedirs(RAIZ, exist_ok=True)
FUNDO, ROXO, CLARO, TEXTO, MUTED = (13, 5, 24), (168, 85, 247), (192, 132, 252), (243, 234, 255), (183, 156, 224)


def fonte(tamanho, negrito=False):
    caminho = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if negrito else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(caminho, tamanho) if os.path.exists(caminho) else ImageFont.load_default()


def logo():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c084fc"/><stop offset="1" stop-color="#7c3aed"/></linearGradient></defs>
<rect x="14" y="14" width="212" height="212" rx="52" fill="#150826"/>
<path d="M46 58h92a18 18 0 0 1 18 18v40a18 18 0 0 1-18 18h-52l-32 28v-28h-8a18 18 0 0 1-18-18V76a18 18 0 0 1 18-18z" fill="url(#g)" opacity=".95"/>
<path d="M104 118h92a18 18 0 0 1 18 18v34a18 18 0 0 1-18 18h-8v24l-30-24h-54a18 18 0 0 1-18-18v-34a18 18 0 0 1 18-18z" fill="#e9d5ff" opacity=".9"/>
</svg>
"""
    with open(os.path.join(RAIZ, "logo.svg"), "w", encoding="utf-8") as f:
        f.write(svg)


ETAPAS = [
    ("Abertura segura", "Posso falar sobre os prazos do relatório?"),
    ("Fato observável", "Chegou sexta à noite, combinado era quinta."),
    ("Impacto (eu)", "Eu me sinto sobrecarregado quando atrasa."),
    ("Escuta de verdade", "Como você vê essa situação?"),
    ("Pedido concreto", "Topa enviar até quinta às 16h?"),
    ("Acordo", "Combinado — revisamos na próxima semana."),
]


def tela(progresso=1.0):
    img = Image.new("RGB", (1200, 760), FUNDO)
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(90, 0, -6):
        d.ellipse([1100 - i * 3, -i * 3, 1100 + i * 3, i * 3], fill=(168, 85, 247, 4))
    d.rounded_rectangle([36, 30, 96, 90], 18, fill=ROXO)
    d.text((66, 60), "204", font=fonte(24, True), fill=(255, 255, 255), anchor="mm")
    d.text((112, 38), "Conversas Difíceis", font=fonte(30, True), fill=TEXTO)
    d.text((112, 74), "diálogos delicados com respeito e clareza", font=fonte(18), fill=MUTED)
    d.rounded_rectangle([900, 38, 1164, 82], 22, outline=(150, 100, 210))
    d.text((1032, 60), "local · privado · 2040", font=fonte(17), fill=(216, 180, 254), anchor="mm")
    # formulário
    d.rounded_rectangle([36, 120, 400, 700], 26, fill=(216, 180, 254, 18), outline=(216, 180, 254, 50))
    campos = [("TEMA", "os prazos do relatório"), ("RELAÇÃO", "colega · Rafael"),
              ("FATO", "chegou sexta, combinado\n era quinta"), ("SENTIMENTO", "sobrecarregado"),
              ("PEDIDO", "primeira versão até\nquinta às 16h")]
    y = 146
    for rotulo, valor in campos:
        d.text((62, y), rotulo, font=fonte(14, True), fill=MUTED)
        altura = 76 if "\n" in valor else 52
        d.rounded_rectangle([62, y + 24, 374, y + 24 + altura], 14, fill=(10, 4, 24, 160), outline=(216, 180, 254, 60))
        d.multiline_text((80, y + 36), valor, font=fonte(19), fill=TEXTO, spacing=5)
        y += altura + 48
    # roteiro vertical
    d.line([462, 140, 462, 680], fill=ROXO, width=4)
    visiveis = max(1, round(len(ETAPAS) * progresso))
    for i, (titulo, fala) in enumerate(ETAPAS[:visiveis]):
        y = 124 + i * 96
        d.ellipse([446, y, 478, y + 32], fill=ROXO)
        d.text((462, y + 16), str(i + 1), font=fonte(16, True), fill=(255, 255, 255), anchor="mm")
        d.rounded_rectangle([496, y - 6, 940, y + 78], 18, fill=(216, 180, 254, 18), outline=(216, 180, 254, 45))
        d.text((518, y + 6), titulo, font=fonte(20, True), fill=TEXTO)
        d.text((518, y + 40), fala, font=fonte(17), fill=(233, 213, 255))
    # termômetro
    d.rounded_rectangle([972, 120, 1164, 700], 26, fill=(216, 180, 254, 18), outline=(216, 180, 254, 50))
    d.text((1068, 150), "TENSÃO", font=fonte(15, True), fill=MUTED, anchor="mm")
    tensao = 43
    d.rounded_rectangle([1040, 182, 1096, 560], 28, fill=(255, 255, 255, 18), outline=(216, 180, 254, 80))
    altura = int(378 * tensao / 100 * progresso)
    if altura > 8:
        d.rounded_rectangle([1040, 560 - altura, 1096, 560], 28, fill=ROXO)
    d.text((1068, 606), str(int(tensao * progresso)), font=fonte(54, True), fill=TEXTO, anchor="mm")
    d.text((1068, 656), "moderada", font=fonte(18), fill=MUTED, anchor="mm")
    return img


def main():
    logo()
    tela(1.0).save(os.path.join(RAIZ, "print.png"))
    quadros = [tela(p / 11).resize((800, 507)) for p in range(12)]
    quadros += [quadros[-1]] * 6
    quadros[0].save(os.path.join(RAIZ, "demo.gif"), save_all=True, append_images=quadros[1:],
                    duration=130, loop=0, optimize=True)
    print("assets do ara204 gerados em", RAIZ)


if __name__ == "__main__":
    main()
