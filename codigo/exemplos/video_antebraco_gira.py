"""Faz o teste: dedos na parte de fora do cotovelo e gira a mão — sente um osso rodando (CIÊNCIA BIZARRA #75).
Teste de COTOVELO/ANTEBRAÇO, sozinho e sem objeto, contagem 3-2-1, sem força nem dor.
Fatos: o antebraço tem 2 ossos, o rádio (lado do polegar) e a ulna; girar a palma pra baixo (pronação) gira a cabeça do
rádio, que fica na parte de fora do cotovelo (Northwestern University, Ortho Teaching: "forearm pronation, which rotates the
radial head"); na pronação a ponta do rádio passa por cima da ulna, cruzando os dois ossos; com a palma pra cima (supinação)
eles ficam lado a lado (UBC Zoology, "Pronation / Supination": pronation "moves the distal end of the radius across the
ulna"; Kenhub "Pronation and supination")."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #75"
F1 = (130, 120, 230); F2 = (50, 30, 140)
PELE = (240, 190, 150); PELE2 = (205, 150, 110); MANGA = (240, 120, 60)
OSSO = (248, 242, 225); RADIO = (255, 210, 90); ULNA = (140, 220, 255)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def mao_aberta(d, cx, cy, s, gira, cor=PELE):
    """Mão aberta de frente, apontando pra cima; gira (-1..1): 1 = palma pra cima (mostra a palma), -1 = costas da mão."""
    larg = 70 + 55 * abs(gira)
    d.rounded_rectangle([cx - larg * s, cy - 70 * s, cx + larg * s, cy + 80 * s], radius=int(45 * s), fill=cor, outline=O, width=7)
    n = 4
    for i in range(n):
        x = cx + (-larg + 22 + i * (2 * larg - 44) / (n - 1)) * s
        h = (95, 115, 108, 85)[i]
        d.rounded_rectangle([x - 17 * s, cy - (70 + h) * s, x + 17 * s, cy - 50 * s], radius=int(17 * s), fill=cor, outline=O, width=6)
        if gira < 0:  # unhas = costas da mão
            el(d, x, cy - (70 + h - 20) * s, 9 * s, 11 * s, (255, 225, 220), 3)
    tx = cx + (larg + 15) * s * (1 if gira >= 0 else -1)
    d.rounded_rectangle([min(tx, cx + larg * s * (1 if gira >= 0 else -1)) - 10 * s, cy - 40 * s,
                         max(tx, cx + larg * s * (1 if gira >= 0 else -1)) + 30 * s, cy + 10 * s], radius=int(22 * s), fill=cor, outline=O, width=6)
    if gira > .2:
        d.arc([cx - 50 * s, cy - 20 * s, cx + 50 * s, cy + 60 * s], 200, 340, fill=PELE2, width=5)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    g = math.sin(T * 2.2)
    # antebraço em pé, cotovelo embaixo
    membro(d, [(560, 1180), (560, 870)], 120, PELE)
    d.rounded_rectangle([430, 1160, 690, 1300], radius=40, fill=MANGA, outline=O, width=7)
    mao_aberta(d, 560, 790, 1.0, g)
    # dedos da outra mão encostados na parte de fora do cotovelo
    for j in range(3):
        y = 1070 + j * 40
        d.rounded_rectangle([630, y - 16, 790, y + 16], radius=16, fill=PELE2, outline=O, width=5)
    r = 40 + 5 * math.sin(T * 8)
    d.ellipse([620 - r, 1110 - r, 620 + r, 1110 + r], outline=AMARELO, width=7)
    seta(d, 380, 720, 380, 840, (255, 255, 255), 10)
    seta(d, 740, 840, 740, 720, (255, 255, 255), 10)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1250, "DEDOS AQUI E GIRA A MÃO!", int(52 * k) + 1, AMARELO)


def ossos(d, cx, top, bot, s, cruza, T):
    """Os 2 ossos do antebraço; cruza (0..1): 0 lado a lado (palma pra cima), 1 rádio cruzando por cima da ulna."""
    sep = 70 * s
    # ulna fica parada
    ux0, ux1 = cx + sep, cx + sep
    rx0 = cx - sep  # cabeça do rádio (no cotovelo) gira no lugar
    rx1 = cx - sep + 2 * sep * cruza
    d.line([(ux0, bot), (ux1, top)], fill=O, width=int(56 * s)); d.line([(ux0, bot), (ux1, top)], fill=ULNA, width=int(42 * s))
    el(d, ux0, bot, 36 * s, 30 * s, ULNA, 6)
    d.line([(rx0, bot), (rx1, top)], fill=O, width=int(56 * s)); d.line([(rx0, bot), (rx1, top)], fill=RADIO, width=int(42 * s))
    # cabeça do rádio girando (risquinho que roda)
    el(d, rx0, bot, 38 * s, 32 * s, RADIO, 6)
    a = T * 3 * (1 if cruza > .5 else -1)
    d.line([(rx0 - math.cos(a) * 28 * s, bot - math.sin(a) * 10 * s), (rx0 + math.cos(a) * 28 * s, bot + math.sin(a) * 10 * s)], fill=O, width=5)
    el(d, rx1, top, 40 * s, 30 * s, RADIO, 6)
    return rx0, bot


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    cr = (math.sin(T * 2.2) + 1) / 2
    d.rounded_rectangle([370, 640, 710, 1180], radius=150, fill=PELE, outline=O, width=7)
    hx, hy = ossos(d, 540, 720, 1100, 1.0, cr, T)
    r = 55 + 6 * math.sin(T * 6)
    d.ellipse([hx - r, hy - r, hx + r, hy + r], outline=AMARELO, width=8)
    k = pop(min(1, u / .4))
    if k > .05: rotulo(d, 540, 560, "OSSO RODANDO!", int(60 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, u - 1.2) / .4))
    if k > .05: rotulo(d, 540, 1235, "CABEÇA DO RÁDIO", int(58 * k) + 1, AMARELO)


def c_x(d, img, t, T):
    selo(d)
    k1 = pop(min(1, max(0, t - .2) / .4))
    # esquerda: palma pra cima, ossos lado a lado
    d.rounded_rectangle([110, 700, 430, 1130], radius=140, fill=PELE, outline=O, width=7)
    ossos(d, 270, 760, 1070, .85, 0.0, T)
    mao_aberta(d, 270, 650, .55, 1.0)
    if k1 > .05:
        rotulo(d, 270, 1180, "PALMA PRA CIMA", int(42 * k1) + 1, (255, 255, 255))
        rotulo(d, 270, 1235, "LADO A LADO", int(42 * k1) + 1, ULNA)
    k2 = pop(min(1, max(0, t - 2.0) / .4))
    if k2 > .05:
        d.rounded_rectangle([650, 700, 970, 1130], radius=140, fill=PELE, outline=O, width=7)
        ossos(d, 810, 760, 1070, .85, 1.0, T)
        mao_aberta(d, 810, 650, .55, -1.0)
        rotulo(d, 810, 1180, "PALMA PRA BAIXO", int(42 * k2) + 1, (255, 255, 255))
        rotulo(d, 810, 1235, "CRUZOU!", int(46 * k2) + 1, RADIO)
    k3 = pop(min(1, max(0, t - 3.4) / .4))
    if k3 > .05:
        rotulo(d, 540, 900, "X", int(130 * k3) + 1, AMARELO, traduzir=False)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="GIRA ISSO!", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: dedos na parte de fora do cotovelo e gira a mão!"),
    dict(tipo="fato", titulo="SENTIU?", desenho=c_contagem, fundo=((255, 200, 120), (200, 100, 30)),
         fala="Três, dois, um... sentiu um osso rodando? É a cabeça do rádio, um dos dois ossos do antebraço!"),
    dict(tipo="fato", titulo="UM X", desenho=c_x, fundo=((140, 220, 210), (20, 110, 110)),
         fala="Palma pra cima, os dois ossos ficam lado a lado. Palma pra baixo, o rádio cruza por cima do outro. Um X no braço!"),
    dict(tipo="cta", titulo="GIRA ISSO!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Duvida? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "antebraco_gira.mp4"))
