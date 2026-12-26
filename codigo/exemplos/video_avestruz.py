"""Avestruz: cada olho é MAIOR que o cérebro (BICHOS INSANOS #41). Vídeo ÚNICO do dia (sem Parte 1/2), "ADIVINHA" A ou B.
A = elefante (pegadinha: o maior bicho de terra, mas de olho pequeno), B = avestruz. Resposta certa: B.
Fatos: o olho do avestruz tem uns 5 cm (até ~50 mm), o maior olho de um animal terrestre, e é maior que o cérebro dele,
que não passa do tamanho de uma noz (Guinness World Records "Largest eyes for a land animal"; San Diego Zoo Wildlife
Alliance "Ostrich"). Ele NÃO enterra a cabeça na areia: quando se sente ameaçado, deita e encosta a cabeça e o pescoço
no chão, e de longe parece que a cabeça sumiu na areia (San Diego Zoo Wildlife Alliance)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_cavalo_marinho_p1 import cartao
from video_elefante_p1 import elefante

SERIE = "BICHOS INSANOS #41"
PENA = (45, 40, 50); PENA2 = (80, 72, 88); BRANCO = (245, 245, 240)
PELE = (240, 175, 160); PELE2 = (215, 140, 125); BICO = (240, 200, 120)
AREIA = (235, 200, 130); AREIA2 = (205, 165, 95)
F1 = (255, 205, 110); F2 = (200, 100, 40)
NOZ = (170, 120, 70); MIOLO = (250, 180, 190)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def avestruz(d, cx, cy, s, T, lado=1, deitado=0.0, olhao=False):
    """Avestruz de lado; (cx, cy) = centro do corpo. deitado (0..1): corpo baixa e pescoço estica rente ao chão.
    Retorna o centro do olho."""
    w = max(4, int(8 * s))
    L = lado

    def X(x): return cx + L * x * s

    def Y(y): return cy + y * s

    dy = deitado * 150
    # pernas (somem quando deitado)
    if deitado < .6:
        for k, ph in ((-1, 0), (1, math.pi)):
            a = .15 * math.sin(T * 4 + ph) * (1 - deitado)
            hx, hy = X(25 * k), Y(70)
            kx, ky = hx + L * (40 * math.sin(a) + 25) * s, hy + 150 * s
            fx, fy = kx - L * 20 * s, ky + 150 * s * (1 - deitado)
            for e, c in ((12, O), (0, PELE)):
                d.line([(hx, hy), (kx, ky), (fx, fy)], fill=c, width=int((16 + e) * s), joint="curve")
            el(d, fx + L * 25 * s, fy, 35 * s, 12 * s, PELE2, max(3, w - 3))
    # rabo branco
    el(d, X(-150), Y(-10 + dy), 55 * s, 45 * s, BRANCO, w)
    # corpo
    el(d, cx, Y(dy), 160 * s, 105 * s, PENA, w)
    for k in range(4):
        d.arc([X(-120 + k * 50) - 40 * s, Y(dy - 50), X(-120 + k * 50) + 40 * s, Y(dy + 30)], 20, 160, fill=PENA2, width=max(3, w - 3))
    # asa branca
    el(d, X(-20), Y(dy - 20), 80 * s, 40 * s, BRANCO, max(3, w - 2))
    # pescoço
    if deitado < .5:
        pts = [(X(110), Y(-40 + dy)), (X(150 + 10 * math.sin(T * 2)), Y(-200)), (X(170), Y(-360))]
        hx, hy = X(185), Y(-400)
    else:
        pts = [(X(130), Y(dy - 10)), (X(260), Y(dy + 60)), (X(400), Y(dy + 75))]
        hx, hy = X(450), Y(dy + 60)
    for e, c in ((14, O), (0, PELE)):
        d.line(pts, fill=c, width=int((34 + e) * s), joint="curve")
        for x, y in pts:
            r = (34 + e) * s / 2
            d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    # cabeça
    el(d, hx, hy, 55 * s, 45 * s, PELE, w)
    d.polygon([(hx + L * 40 * s, hy - 5 * s), (hx + L * 110 * s, hy + 12 * s), (hx + L * 40 * s, hy + 25 * s)], fill=BICO, outline=O)
    d.line([(hx + L * 40 * s, hy + 10 * s), (hx + L * 100 * s, hy + 14 * s)], fill=O, width=max(2, w - 5))
    # o olhão
    ex, ey = hx + L * 8 * s, hy - 10 * s
    ro = (30 if olhao else 24) * s
    if T % 3.1 < .12 and deitado < .5:
        d.line([(ex - ro, ey), (ex + ro, ey)], fill=O, width=max(3, w - 3))
    else:
        el(d, ex, ey, ro, ro, (255, 255, 255), max(3, w - 3))
        el(d, ex + L * 5 * s, ey + 2 * s, ro * .55, ro * .55, (60, 40, 30), 0)
        el(d, ex + L * 8 * s, ey - 6 * s, ro * .2, ro * .2, (255, 255, 255), 0)
        for k in range(4):  # cílios
            a = math.radians(-150 + k * 30)
            d.line([(ex + math.cos(a) * ro, ey + math.sin(a) * ro), (ex + math.cos(a) * (ro + 14 * s), ey + math.sin(a) * (ro + 14 * s))], fill=O, width=max(2, w - 4))
    return ex, ey


def g_adivinha(d, img, t, T, label=True, resposta=0.0):
    etiqueta(d)
    cartao(d, 285, 870, "A", ok=False if resposta else None, k=resposta)
    elefante(d, 285, 930, .55, T, lado=1, curva=.5 + .3 * math.sin(T * 2))
    cartao(d, 795, 870, "B", ok=True if resposta else None, k=resposta)
    avestruz(d, 760, 900, .55, T, lado=1)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 540, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def noz(d, cx, cy, r):
    el(d, cx, cy, r, r * .85, NOZ, 6)
    d.line([(cx, cy - r * .85), (cx, cy + r * .85)], fill=O, width=5)
    for k in (-1, 1):
        d.arc([cx + k * r * .1 - r * .45, cy - r * .5, cx + k * r * .1 + r * .45, cy + r * .5], 0, 360, fill=(120, 80, 45), width=4)


def c_resposta(d, img, t, T):
    selo(d)
    ex, ey = avestruz(d, 300, 960, .9, T, lado=1, olhao=True)
    r = 60 + 6 * math.sin(T * 6)
    d.ellipse([ex - r, ey - r, ex + r, ey + r], outline=AMARELO, width=8)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05: rotulo(d, 300, 1250, "O AVESTRUZ!", int(56 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 1.4) / .5))
    if k > .05:
        # comparação: olho x cérebro (do tamanho de uma noz)
        bx, by = 830, 760
        el(d, bx, by, 95 * k, 95 * k, (255, 255, 255), 7)
        el(d, bx + 18 * k, by + 5 * k, 50 * k, 50 * k, (60, 40, 30), 0)
        el(d, bx + 30 * k, by - 25 * k, 16 * k, 16 * k, (255, 255, 255), 0)
        rotulo(d, bx, by + 135, "OLHO: ~5 CM", int(44 * k) + 1, AMARELO)
        noz(d, bx, 1010, 48 * k)
        rotulo(d, bx, 1095, "CÉREBRO", int(44 * k) + 1, MIOLO)
    k = pop(min(1, max(0, t - 3.0) / .4))
    if k > .05: rotulo(d, 760, 1170, "MENOR QUE O OLHO!", int(44 * k) + 1, AMARELO)


def c_mito(d, img, t, T):
    selo(d)
    d.rectangle([0, 1000, 1080, 1300], fill=AREIA)
    for i in range(9):
        x = 60 + i * 120
        d.arc([x - 40, 1040 + (i % 3) * 60, x + 40, 1080 + (i % 3) * 60], 200, 340, fill=AREIA2, width=5)
    dt = ease(min(1, max(0, t - .3) / 1.0))
    avestruz(d, 260, 900, .95, T, lado=1, deitado=dt)
    k = pop(min(1, max(0, t - .2) / .4))
    if k > .05:
        # placa "cabeça na areia" riscada
        rotulo(d, 540, 590, "CABEÇA NA AREIA?", int(54 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 1.3) / .4))
    if k > .05:
        d.line([(250, 640), (830, 560)], fill=O, width=26); d.line([(250, 640), (830, 560)], fill=(230, 50, 50), width=14)
        rotulo(d, 540, 700, "MITO!", int(70 * k) + 1, (255, 90, 90))
    k = pop(min(1, max(0, t - 2.3) / .4))
    if k > .05: rotulo(d, 720, 900, "SÓ DEITA NO CHÃO", int(50 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 3.4) / .4))
    if k > .05: rotulo(d, 540, 1238, "ESCONDE-ESCONDE DE MESTRE!", int(48 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="QUE OLHO!", titulo_y=400, desenho=g_adivinha, fundo=(F1, F2),
         fala="Adivinha: qual desses bichos tem o olho maior que o próprio cérebro? A ou B?"),
    dict(tipo="fato", titulo="É O B!", desenho=c_resposta, fundo=((170, 225, 255), (40, 110, 190)),
         fala="É o B! O avestruz! Cada olho tem uns cinco centímetros, e o cérebro é menor que ele!"),
    dict(tipo="fato", titulo="A AREIA", desenho=c_mito, fundo=((255, 180, 150), (190, 70, 60)),
         fala="E ele não enterra a cabeça na areia: só deita o pescoço no chão, e de longe parece. Esconde-esconde de mestre!"),
    dict(tipo="cta", titulo="QUE OLHO!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "avestruz.mp4"))
