"""Camarão-louva-a-deus, Parte 2 (BICHOS INSANOS #19). Formato v3 + ESTRATÉGIA DA SEMANA 30/11 (15–20 s).
Fatos (Thoen, How, Chiou & Marshall, Science 2014 "A different form of color vision in mantis shrimp";
Univ. of Queensland news 2014; National Geographic "The mantis shrimp sees like a satellite"): o
camarão-louva-a-deus tem 12 tipos de fotorreceptores de cor (nós temos 3) e enxerga também ultravioleta;
mesmo assim, nos testes ele não distinguiu cores próximas (diferença de ~12–25 nm) que humanos separam fácil:
ele parece reconhecer as cores rápido, como um scanner, em vez de compará-las. Importa desenhos de
video_tamarutaca_p1."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma
from video_tamarutaca_p1 import tamarutaca, selo, fundo_mar, SERIE, VERDE, VERDE2, LARANJA

RECIFE1 = (120, 60, 140); RECIFE2 = (26, 10, 34)
CORES12 = [(140, 0, 255), (90, 60, 255), (40, 120, 255), (0, 190, 255), (0, 230, 180), (60, 220, 80),
           (170, 230, 40), (250, 230, 30), (255, 170, 20), (255, 110, 30), (240, 50, 40), (200, 20, 80)]


def etiqueta(d, parte="P2"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def olho_grande(d, cx, cy, s, T):
    """Olho do camarão em close: haste, globo com a faixa do meio colorida."""
    d.rounded_rectangle([cx - 40 * s, cy + 120 * s, cx + 40 * s, cy + 280 * s], radius=int(30 * s), fill=VERDE2,
                        outline=O, width=6)
    d.ellipse([cx - 170 * s, cy - 130 * s, cx + 170 * s, cy + 150 * s], fill=(250, 200, 80), outline=O, width=7)
    # faixa central com as 12 cores, piscando
    n = 12
    w = 300 * s / n
    for i in range(n):
        x0 = cx - 150 * s + i * w
        k = 0.7 + 0.3 * math.sin(T * 4 + i * 0.7)
        c = tuple(int(v * k) for v in CORES12[i])
        d.rectangle([x0, cy - 22 * s, x0 + w, cy + 22 * s], fill=c)
    d.rectangle([cx - 150 * s, cy - 22 * s, cx + 150 * s, cy + 22 * s], outline=O, width=4)
    # pupila escura dupla (aparência de "olho que olha")
    d.ellipse([cx - 60 * s, cy - 95 * s, cx - 20 * s, cy - 55 * s], fill=O)
    d.ellipse([cx - 60 * s, cy + 60 * s, cx - 20 * s, cy + 100 * s], fill=O)


def humano_olho(d, cx, cy, s):
    d.ellipse([cx - 110 * s, cy - 60 * s, cx + 110 * s, cy + 60 * s], fill=(255, 255, 255), outline=O, width=6)
    d.ellipse([cx - 45 * s, cy - 45 * s, cx + 45 * s, cy + 45 * s], fill=(120, 80, 40), outline=O, width=4)
    d.ellipse([cx - 18 * s, cy - 18 * s, cx + 18 * s, cy + 18 * s], fill=O)


def g_olho(d, img, t, T, label=True):
    etiqueta(d)
    olho_grande(d, 540, 800, 1.15, T)
    if label:
        k = pop(min(1, max(0, t - 0.5) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1220, "12 TIPOS DE SENSOR DE COR", int(54 * k) + 1, AMARELO)


def c_comparar(d, img, t, T):
    selo(d)
    # esquerda: humano com 3 cores; direita: camarão com 12 + UV
    humano_olho(d, 280, 700, 1.0)
    for i, c in enumerate(((60, 90, 255), (60, 220, 80), (240, 50, 40))):
        d.rectangle([180 + i * 70, 800, 240 + i * 70, 860], fill=c, outline=O, width=4)
    rotulo(d, 280, 920, "VOCÊ: 3", 56, (255, 255, 255))
    tamarutaca(d, 820, 690, 0.42, T)
    for i in range(12):
        x = 620 + (i % 6) * 68
        y = 800 + (i // 6) * 64
        d.rectangle([x, y, x + 56, y + 52], fill=CORES12[i], outline=O, width=3)
    rotulo(d, 820, 960, "ELE: 12", 56, AMARELO)
    k = pop(min(1, max(0, t - 0.4) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1100, "O DO SOCO A 80 KM/H", int(48 * k) + 1, (150, 240, 255))
        rotulo(d, 540, 1180, "+ LUZ ULTRAVIOLETA", int(48 * k) + 1, (200, 140, 255))


def c_teste(d, img, t, T):
    # teste: dois cartões de cor quase iguais; humano acerta, camarão fica em dúvida
    c1, c2 = (240, 120, 40), (250, 140, 40)
    d.rounded_rectangle([170, 640, 470, 900], radius=24, fill=c1, outline=O, width=7)
    d.rounded_rectangle([610, 640, 910, 900], radius=24, fill=c2, outline=O, width=7)
    fundo_mar(d, T)
    tamarutaca(d, 520, 1020, 0.45, T)
    # interrogações piscando sobre o camarão
    if int(T * 3) % 2 == 0:
        rotulo(d, 700, 960, "?", 90, AMARELO, traduzir=False)
        rotulo(d, 780, 920, "?", 70, AMARELO, traduzir=False)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 590, "CORES PARECIDAS", int(52 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1210, "ELE CONFUNDE!", int(56 * k) + 1, (255, 120, 120))


def c_cta(d, img, t, T):
    g_olho(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="SUPEROLHO", titulo_y=400, desenho=g_olho, fundo=(RECIFE1, RECIFE2),
         fala="Esse camarão tem doze tipos de sensor de cor no olho!"),
    dict(tipo="fato", titulo="LOUVA-A-DEUS", desenho=c_comparar, fundo=((30, 90, 120), (6, 20, 32)),
         fala="É o camarão-louva-a-deus, o do soco. A gente tem três; ele vê até ultravioleta."),
    dict(tipo="fato", titulo="A VIRADA", desenho=c_teste, fundo=((110, 60, 40), (28, 14, 10)),
         fala="Mas num teste, confundiu cores que a gente separa fácil. Olho de scanner!"),
    dict(tipo="cta", titulo="SUPEROLHO", titulo_y=400, subtitulo="Parte 1 no perfil", subtitulo_y=520,
         desenho=c_cta, fundo=(RECIFE1, RECIFE2),
         fala="Segue pra ver o próximo Bichos Insanos amanhã! Porque esse camarão..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "tamarutaca_p2.mp4"))
