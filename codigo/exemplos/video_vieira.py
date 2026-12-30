"""Vieira: até 200 OLHOS na borda da concha (BICHOS INSANOS #45). Vídeo ÚNICO do dia (sem Parte 1/2), "ADIVINHA" A ou B.
A = aranha (pegadinha: tem 8 olhos, muitos pra um bicho pequeno), B = vieira (resposta certa).
Estratégia de 28/12: parte do corpo num lugar absurdo (olhos na borda da concha).
Fatos: a vieira tem até ~200 olhos na borda do manto, cada um com ~1 mm; o olho não usa lente: no fundo há um ESPELHO
curvo feito de milhões de cristais quadrados de guanina, encaixados como azulejos, que foca a luz na retina
(Palmer et al., Science 2017, "The image-forming mirror in the eye of the scallop"; Science News 30/11/2017;
Weizmann Institute "Mirror Images"). Como um telescópio de espelho."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_cavalo_marinho_p1 import cartao

SERIE = "BICHOS INSANOS #45"
F1 = (230, 120, 70); F2 = (120, 30, 60)
CONCHA = (250, 200, 150); CONCHA2 = (220, 150, 110); MANTO = (240, 120, 110)
OLHO = (40, 110, 255); ARANHA = (80, 60, 55); ARANHA2 = (120, 95, 80); CRISTAL = (200, 240, 255)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def vieira(d, cx, cy, s, T, abre=0.0, brilho=0.0, n=26):
    """Vieira vista de frente: leque com a articulação embaixo; (cx, cy) = centro do leque.
    abre (0..1) mostra a borda do manto com a fileira de olhos azuis em volta do leque.
    Devolve a lista de posições dos olhos."""
    w = max(4, int(7 * s))
    L = 230 * s
    hx, hy = cx, cy + 110 * s  # articulação
    a0, a1 = math.radians(205), math.radians(335)
    borda = lambda a, extra=0: (hx + math.cos(a) * (L + extra + 9 * s * math.cos(a * 22)),
                                 hy + math.sin(a) * (L + extra + 9 * s * math.cos(a * 22)))
    N = 60
    olhos = []
    if abre > .02:
        pts = [(hx, hy)] + [borda(a0 + (a1 - a0) * i / N, 34 * s * abre) for i in range(N + 1)]
        d.polygon(pts, fill=MANTO, outline=O)
        d.line(pts[1:], fill=O, width=w)
        for i in range(n):
            a = a0 + (a1 - a0) * (i + .5) / n
            ex, ey = borda(a, 20 * s * abre)
            r = (9 + 2 * math.sin(T * 4 + i)) * s * abre
            el(d, ex, ey, r + 3 * s, r + 3 * s, (255, 255, 255), max(2, w - 4))
            el(d, ex, ey, r, r, OLHO, 0)
            if brilho > .02:
                el(d, ex - r * .35, ey - r * .35, r * .35, r * .35, (220, 250, 255), 0)
            olhos.append((ex, ey))
    pts = [(hx, hy)] + [borda(a0 + (a1 - a0) * i / N) for i in range(N + 1)]
    d.polygon(pts, fill=CONCHA, outline=O)
    d.line(pts + [pts[0]], fill=O, width=w)
    for i in range(1, 10):
        a = a0 + (a1 - a0) * i / 10
        x, y = borda(a, -6 * s)
        d.line([(hx, hy), (x, y)], fill=CONCHA2, width=max(3, w - 2))
    # orelhinhas da articulação
    d.polygon([(hx - 80 * s, hy + 5 * s), (hx - 15 * s, hy - 40 * s), (hx, hy + 30 * s)], fill=CONCHA2, outline=O)
    d.polygon([(hx + 80 * s, hy + 5 * s), (hx + 15 * s, hy - 40 * s), (hx, hy + 30 * s)], fill=CONCHA2, outline=O)
    return olhos


def aranha(d, cx, cy, s, T):
    """Aranha de frente com 8 olhos; (cx, cy) = centro do corpo."""
    w = max(4, int(7 * s))
    for k in (-1, 1):
        for i in range(4):
            mov = 6 * math.sin(T * 5 + i) * s
            a = math.radians(-35 + i * 28)
            jx, jy = cx + k * math.cos(a) * 120 * s, cy + math.sin(a) * 70 * s - 40 * s + mov
            fx, fy = cx + k * math.cos(a) * 190 * s, cy + math.sin(a) * 70 * s + 70 * s
            d.line([(cx + k * 30 * s, cy), (jx, jy), (fx, fy)], fill=O, width=int(16 * s), joint="curve")
            d.line([(cx + k * 30 * s, cy), (jx, jy), (fx, fy)], fill=ARANHA2, width=int(8 * s), joint="curve")
    el(d, cx, cy + 70 * s, 70 * s, 80 * s, ARANHA, w)
    el(d, cx, cy - 20 * s, 60 * s, 52 * s, ARANHA2, w)
    for (ox, oy, r) in ((-18, -30, 12), (18, -30, 12), (-42, -24, 8), (42, -24, 8), (-10, -50, 7), (10, -50, 7), (-30, -46, 6), (30, -46, 6)):
        el(d, cx + ox * s, cy + oy * s, r * s, r * s, O, 0)
        el(d, cx + (ox - r * .3) * s, cy + (oy - r * .3) * s, r * .35 * s, r * .35 * s, (255, 255, 255), 0)


def g_adivinha(d, img, t, T, label=True, resposta=0.0):
    etiqueta(d)
    cartao(d, 285, 870, "A", ok=False if resposta else None, k=resposta)
    aranha(d, 285, 870, .72, T)
    cartao(d, 795, 870, "B", ok=True if resposta else None, k=resposta)
    vieira(d, 795, 900, .62, T, abre=.5 + .4 * math.sin(T * 2))
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 540, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def c_resposta(d, img, t, T):
    selo(d)
    ab = ease(min(1, max(0, t - .4) / .8))
    olhos = vieira(d, 540, 960, 1.25, T, abre=ab, n=30)
    k = pop(min(1, max(0, t - .2) / .4))
    if k > .05: rotulo(d, 540, 520, "A VIEIRA!", int(66 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 1.8) / .4))
    if k > .05 and olhos:
        ex, ey = olhos[len(olhos) // 3]
        seta(d, 170, 1110, ex - 10, ey + 15, AMARELO, 12)
        rotulo(d, 200, 1170, "OLHOS!", int(54 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 3.0) / .4))
    if k > .05: rotulo(d, 760, 1200, "ATÉ 200!", int(56 * k) + 1, AMARELO)


def olho_espelho(d, cx, cy, r, T, k):
    """Corte do olho: espelho curvo de cristais quadradinhos no fundo, raios de luz voltando pro centro."""
    el(d, cx, cy, r, r, (20, 40, 90), 8)
    # espelho em arco (fundo do olho) com azulejos
    for i in range(14):
        a = math.radians(30 + 120 * i / 13)
        x, y = cx + math.cos(a) * r * .82, cy + math.sin(a) * r * .82
        q = r * .09
        d.rectangle([x - q, y - q, x + q, y + q], fill=CRISTAL, outline=O, width=3)
    # retina no meio
    el(d, cx, cy + r * .1, r * .28, r * .14, (240, 120, 160), 4)
    # raios de luz entrando por cima e refletindo no espelho
    for j, dx in enumerate((-.45, 0, .45)):
        u = min(1, max(0, k * 1.6 - j * .15))
        if u <= 0: continue
        x0, y0 = cx + dx * r, cy - r * 1.3
        bx, by = cx + dx * r * .9, cy + math.sqrt(max(0, 1 - (dx * .9) ** 2)) * r * .78
        d.line([(x0, y0), (x0 + (bx - x0) * min(1, u * 2), y0 + (by - y0) * min(1, u * 2))], fill=AMARELO, width=8)
        if u > .5:
            v = (u - .5) * 2
            d.line([(bx, by), (bx + (cx - bx) * v, by + (cy + r * .1 - by) * v)], fill=AMARELO, width=8)


def c_espelho(d, img, t, T):
    selo(d)
    k = min(1, max(0, t - .6) / 1.8)
    olho_espelho(d, 540, 900, 250, T, k)
    k1 = pop(min(1, max(0, t - .2) / .4))
    if k1 > .05: rotulo(d, 540, 520, "SEM LENTE!", int(62 * k1) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 2.2) / .4))
    if k2 > .05:
        seta(d, 880, 1120, 720, 1020, AMARELO, 12)
        rotulo(d, 830, 1180, "ESPELHO DE CRISTAIS", int(42 * k2) + 1, CRISTAL)
    k3 = pop(min(1, max(0, t - 4.0) / .4))
    if k3 > .05: rotulo(d, 540, 1245, "OLHO DE TELESCÓPIO!", int(52 * k3) + 1, AMARELO)


def c_cta(d, img, t, T): g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="200 OLHOS!", titulo_y=400, desenho=g_adivinha, fundo=(F1, F2),
         fala="Adivinha: qual desses bichos tem os olhos na borda da concha? A ou B?"),
    dict(tipo="fato", titulo="É O B!", desenho=c_resposta, fundo=((190, 235, 255), (30, 110, 170)),
         fala="É o B! A vieira! Ela tem até duzentos olhinhos azuis na borda da concha, cada um do tamanho de um grão de areia grosso!"),
    dict(tipo="fato", titulo="ESPELHO", desenho=c_espelho, fundo=((60, 40, 120), (15, 10, 50)),
         fala="E tem mais: o olho dela não tem lente. Lá no fundo tem um espelho, feito de milhões de cristais quadradinhos! Olho de telescópio!"),
    dict(tipo="cta", titulo="200 OLHOS!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "vieira.mp4"))
