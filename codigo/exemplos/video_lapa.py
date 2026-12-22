"""Lapa: o dente mais forte da natureza fica na língua de um caramujo do mar (BICHOS INSANOS #37). Vídeo ÚNICO do dia
(sem Parte 1/2), "ADIVINHA" A ou B. A = tubarão, B = lapa. Resposta certa: B.
Fatos: os dentes da lapa (Patella vulgata) são o material biológico mais forte já medido, mais resistentes que a seda de
aranha, que tinha o recorde (Barber et al., Journal of the Royal Society Interface, 2015; Royal Society; National Geographic;
Physics Today); os dentes ficam numa fita da língua chamada rádula, são milhares de dentinhos microscópicos, e a lapa raspa
as algas da rocha raspando a própria pedra (Countryfile "limpet species guide"; National Geographic 2015)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_cavalo_marinho_p1 import cartao

SERIE = "BICHOS INSANOS #37"
TUB = (125, 140, 160); TUB2 = (215, 225, 235)
CONCHA = (215, 170, 110); CONCHA2 = (160, 110, 60); CORPO = (240, 200, 150)
PEDRA = (110, 110, 125); PEDRA2 = (80, 80, 95); ALGA = (90, 180, 90)
LINGUA = (235, 120, 140); DENTE = (190, 95, 50)
F1 = (90, 200, 220); F2 = (20, 70, 120)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def tubarao(d, cx, cy, s, T, lado=1):
    """Tubarão de perfil com a boca cheia de dentes; (cx, cy) = centro do corpo."""
    w = max(5, int(8 * s)); L = lado
    cy = cy + 6 * math.sin(T * 2.6) * s
    tx = cx - L * 190 * s
    a = 14 * math.sin(T * 5) * s
    d.polygon([(tx + L * 20 * s, cy), (tx - L * 70 * s, cy - 90 * s + a), (tx - L * 40 * s, cy), (tx - L * 70 * s, cy + 70 * s + a)],
              fill=TUB, outline=O, width=w)
    d.polygon([(cx - L * 30 * s, cy - 70 * s), (cx - L * 70 * s, cy - 170 * s), (cx + L * 50 * s, cy - 72 * s)], fill=TUB, outline=O, width=w)
    el(d, cx, cy, 200 * s, 78 * s, TUB, w)
    d.chord([cx - 180 * s, cy - 10 * s, cx + 190 * s, cy + 76 * s], 0, 180, fill=TUB2)
    # boca aberta com dentes
    bx = cx + L * 120 * s
    d.polygon([(bx - L * 30 * s, cy + 20 * s), (bx + L * 75 * s, cy + 5 * s), (bx + L * 75 * s, cy + 50 * s)], fill=(120, 30, 50), outline=O)
    for k in range(4):
        x = bx - L * 15 * s + L * k * 22 * s
        d.polygon([(x, cy + 14 * s), (x + L * 10 * s, cy + 32 * s), (x + L * 20 * s, cy + 11 * s)], fill=(255, 255, 255), outline=O)
    for k in range(3):
        g = cx + L * (40 - k * 22) * s
        d.arc([g - 10 * s, cy - 30 * s, g + 10 * s, cy + 10 * s], 280, 80, fill=O, width=max(3, w - 3))
    ex, ey = cx + L * 130 * s, cy - 25 * s
    el(d, ex, ey, 12 * s, 13 * s, O, 0); el(d, ex + L * 4 * s, ey - 4 * s, 4 * s, 4 * s, (255, 255, 255), 0)


def lapa(d, cx, cy, s, T, olhos=True):
    """Lapa: concha em forma de chapéu chinês grudada na pedra; (cx, cy) = base da concha."""
    w = max(5, int(8 * s))
    el(d, cx, cy + 6 * s, 150 * s, 22 * s, CORPO, w)
    pts = [(cx - 160 * s, cy), (cx - 40 * s, cy - 150 * s), (cx + 10 * s, cy - 160 * s), (cx + 160 * s, cy)]
    d.polygon(pts, fill=CONCHA, outline=O, width=w)
    for k in range(-3, 4):  # costelas da concha
        d.line([(cx + k * 6 * s - 10 * s, cy - 150 * s), (cx + k * 44 * s, cy - 4 * s)], fill=CONCHA2, width=max(3, w - 3))
    d.line([(cx - 120 * s, cy - 50 * s), (cx + 120 * s, cy - 50 * s)], fill=CONCHA2, width=max(3, w - 4))
    if olhos:
        for sx in (-1, 1):
            x = cx + sx * 46 * s; y = cy - 70 * s
            if T % 3.0 < .12: d.line([(x - 14 * s, y), (x + 14 * s, y)], fill=O, width=w)
            else: el(d, x, y, 16 * s, 19 * s, (255, 255, 255), max(3, w - 3)); el(d, x, y + 4 * s, 8 * s, 9 * s, O, 0)


def pedra(d, y, T):
    d.chord([-200, y - 90, 1280, y + 500], 180, 360, fill=PEDRA, outline=O, width=8)
    d.rectangle([0, y + 160, 1080, 1920], fill=PEDRA)
    for k in range(6):
        x = 90 + k * 180
        d.arc([x - 50, y + 20 + (k % 2) * 50, x + 50, y + 60 + (k % 2) * 50], 200, 340, fill=PEDRA2, width=7)


def g_adivinha(d, img, t, T, label=True, resposta=0.0):
    etiqueta(d)
    cartao(d, 285, 870, "A", ok=False if resposta else None, k=resposta)
    d.rectangle([60, 960, 510, 1130], fill=(40, 120, 190))
    tubarao(d, 285, 900, .95, T)
    cartao(d, 795, 870, "B", ok=True if resposta else None, k=resposta)
    d.rectangle([570, 990, 1020, 1130], fill=PEDRA)
    d.line([(570, 990), (1020, 990)], fill=O, width=7)
    lapa(d, 795, 990, .95, T)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 540, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def c_resposta(d, img, t, T):
    selo(d)
    pedra(d, 1010, T)
    lapa(d, 540, 1010, 2.0, T)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05:
        rotulo(d, 540, 560, "LAPA: UM CARAMUJO DO MAR", int(46 * k) + 1, (255, 230, 190))
    k = pop(min(1, max(0, t - 1.8) / .4))
    if k > .05:
        rotulo(d, 540, 1180, "MAIS FORTE QUE", int(52 * k) + 1, AMARELO)
        rotulo(d, 540, 1245, "TEIA DE ARANHA!", int(52 * k) + 1, AMARELO)
    brilhos(d, 540, 870, 260, T, n=6)


def radula(d, x0, y0, x1, T, prog):
    """Fita da língua (rádula) vista de perto, com fileiras de dentinhos."""
    xe = x0 + (x1 - x0) * prog
    d.rounded_rectangle([x0, y0 - 70, max(x0 + 40, xe), y0 + 70], radius=40, fill=LINGUA, outline=O, width=8)
    n = int((xe - x0) / 46)
    for i in range(n):
        x = x0 + 30 + i * 46
        for j in (-1, 0, 1):
            y = y0 + j * 40
            d.polygon([(x - 14, y + 12), (x, y - 16), (x + 14, y + 12)], fill=DENTE, outline=O)


def c_lingua(d, img, t, T):
    selo(d)
    pedra(d, 1060, T)
    # algas na pedra sendo raspadas
    for k in range(5):
        x = 140 + k * 200
        if x > 200 + 160 * t: d.ellipse([x - 50, 1030, x + 50, 1070], fill=ALGA, outline=O, width=5)
    lapa(d, 210 + 160 * min(t, 4), 1060, .8, T, olhos=True)
    k = pop(min(1, max(0, t - .2) / .4))
    if k > .05: rotulo(d, 540, 560, "DENTES NA LÍNGUA", int(54 * k) + 1, (255, 200, 210))
    radula(d, 90, 760, 990, T, ease(min(1, t / 1.4)))
    k = pop(min(1, max(0, t - 1.4) / .4))
    if k > .05: rotulo(d, 540, 900, "MILHARES DE DENTINHOS", int(48 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 2.4) / .4))
    if k > .05: rotulo(d, 540, 1238, "ESCOVA DE PEDRA!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="QUE DENTE!", titulo_y=400, desenho=g_adivinha, fundo=(F1, F2),
         fala="Adivinha: qual desses bichos tem o dente mais forte da natureza? A ou B?"),
    dict(tipo="fato", titulo="É O B!", desenho=c_resposta, fundo=((250, 170, 90), (160, 60, 40)),
         fala="É o B! A lapa, um caramujo do mar. O dente dela é mais forte que teia de aranha!"),
    dict(tipo="fato", titulo="NA LÍNGUA", desenho=c_lingua, fundo=((170, 120, 230), (50, 25, 110)),
         fala="E os dentes ficam na língua: são milhares, e ela raspa a comida até da pedra!"),
    dict(tipo="cta", titulo="QUE DENTE!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem outro bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "lapa.mp4"))
