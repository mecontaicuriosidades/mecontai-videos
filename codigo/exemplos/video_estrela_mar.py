"""Estrela-do-mar que põe o estômago pra fora pra comer (BICHOS INSANOS #32). Vídeo ÚNICO do dia (sem Parte 1/2),
"ADIVINHA" A ou B (decisão de 16/12/2026). Resposta certa: A.
Fatos: a estrela abre um pouquinho a concha do mexilhão com os pezinhos, empurra o estômago pela fresta, digere a presa
lá dentro e puxa o estômago de volta (University of Texas Marine Science Institute "Liquid Lunch"; Washington State
University "Ask Dr. Universe", 2022; Smithsonian Ocean "Echinoderms"); não tem cérebro centralizado e usa água do mar no
lugar do sangue (NOAA National Ocean Service "Are starfish really fish?"). Caranguejo (B) é só a alternativa errada."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_cavalo_marinho_p1 import cartao
from video_braco_sobe import membro

SERIE = "BICHOS INSANOS #32"
LAR = (255, 140, 60); LAR2 = (255, 190, 110); ROSA = (255, 130, 165); ROSA2 = (225, 80, 125)
AZUL = (60, 74, 130); AZUL2 = (110, 130, 200); CARNE = (255, 200, 130); VERM = (240, 80, 70)
F1 = (130, 110, 235); F2 = (28, 14, 90)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def estrela(d, cx, cy, s, T, pontas=None, feliz=True, estomago=0.0):
    """Estrela de 5 braços com carinha. pontas = lista opcional de 5 (x, y) relativos (braços que abraçam a concha)."""
    if pontas is None:
        pontas = []
        for i in range(5):
            a = math.radians(-90 + i * 72 + 5 * math.sin(T * 2 + i))
            pontas.append((math.cos(a) * 195, math.sin(a) * 195))
    N = 16
    for e, c in ((8, O), (0, LAR)):
        for (px, py) in pontas:
            for k in range(N + 1):
                u = k / N; r = (78 * (1 - u) + 27 * u) * s + e
                x = cx + px * s * u; y = cy + py * s * u
                d.ellipse([x - r, y - r, x + r, y + r], fill=c)
        r = 100 * s + e; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    for (px, py) in pontas:  # bolinhas
        for k, u in enumerate((.56, .74, .9)):
            r = (13 - k * 3) * s; x = cx + px * s * u; y = cy + py * s * u
            d.ellipse([x - r, y - r, x + r, y + r], fill=LAR2)
    for sx in (-1, 1):
        ex, ey = cx + sx * 38 * s, cy - 22 * s; r = 25 * s
        if T % 2.9 < .12:
            d.line([(ex - r, ey), (ex + r, ey)], fill=O, width=int(8 * s))
        else:
            d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(255, 255, 255), outline=O, width=max(2, int(5 * s)))
            d.ellipse([ex - 10 * s, ey - 4 * s, ex + 12 * s, ey + 18 * s], fill=O)
    if estomago > .03:
        estomago_fora(d, [(cx, cy + 45 * s), (cx + 6 * s, cy + (45 + 105 * estomago) * s)], 78 * s * (0.5 + .5 * estomago), T)
    elif feliz:
        d.chord([cx - 36 * s, cy + 2 * s, cx + 36 * s, cy + 62 * s], 0, 180, fill=(120, 30, 50), outline=O, width=max(2, int(5 * s)))


def estomago_fora(d, pts, r, T):
    """Saco rosa largo, cheio de dobras, que sai da boca e se espalha feito um lençol. r = meia largura embaixo."""
    (x0, y0), (x1, y1) = pts
    b = math.sin(T * 4) * r * .05; alt = y1 - y0
    topo = r * .62
    lob = [(x1 + (k - 2) * r * .5 + b, y1 + (0, r * .16, r * .24, r * .16, 0)[k] + math.sin(T * 5 + k) * r * .05) for k in range(5)]
    for e, c in ((8, O), (0, ROSA)):
        d.polygon([(x0 - topo - e, y0), (x0 + topo + e, y0), (x1 + r * 1.2 + b + e, y1), (x1 - r * 1.2 + b - e, y1)], fill=c)
        d.ellipse([x0 - topo - e, y0 - r * .3 - e, x0 + topo + e, y0 + r * .3 + e], fill=c)
        for x, y in lob:
            q = r * .36 + e; d.ellipse([x - q, y - q, x + q, y + q], fill=c)
    for k in (-1, 0, 1):  # dobras
        d.line([(x0 + k * topo * .5, y0 + alt * .12), (x1 + k * r * .5 + b, y1 + r * .12)], fill=ROSA2, width=max(4, int(r * .08)))


def caranguejo(d, cx, cy, s, T):
    w = max(3, int(6 * s)); V = (235, 75, 70)
    for sx in (-1, 1):
        for k in range(3):
            f = math.sin(T * 6 + k) * 6
            membro(d, [(cx + sx * 80 * s, cy + (20 + k * 22) * s), (cx + sx * 150 * s, cy + (10 + k * 34) * s + f), (cx + sx * 168 * s, cy + (62 + k * 30) * s)], 15 * s, V)
        px, py = cx + sx * 138 * s, cy - (112 + 8 * math.sin(T * 5 + sx)) * s
        membro(d, [(cx + sx * 80 * s, cy - 14 * s), (cx + sx * 140 * s, cy - 44 * s), (px, py + 30 * s)], 24 * s, V)
        g = 26 + 14 * abs(math.sin(T * 5))
        d.pieslice([px - 50 * s, py - 50 * s, px + 50 * s, py + 50 * s], -90 + g, 270 - g, fill=V, outline=O, width=w)
        membro(d, [(cx + sx * 32 * s, cy - 60 * s), (cx + sx * 32 * s, cy - 88 * s)], 10 * s, V)
        ex, ey = cx + sx * 32 * s, cy - 106 * s; r = 23 * s
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(255, 255, 255), outline=O, width=max(2, int(4 * s)))
        d.ellipse([ex - 10 * s, ey - 8 * s, ex + 10 * s, ey + 14 * s], fill=O)
    d.ellipse([cx - 112 * s, cy - 72 * s, cx + 112 * s, cy + 88 * s], fill=V, outline=O, width=w)
    d.arc([cx - 42 * s, cy - 20 * s, cx + 42 * s, cy + 42 * s], 15, 165, fill=O, width=w)


def concha(d, cx, cy, s, abre, vazia=False):
    """Mexilhão em pé, abrindo pra cima em V. abre = graus de cada lado. (cx, cy) = base."""
    if not vazia:
        d.ellipse([cx - 62 * s, cy - 210 * s, cx + 62 * s, cy - 40 * s], fill=CARNE, outline=O, width=7)
    for sx in (-1, 1):
        a = math.radians(abre) * sx
        pts = []
        for k in range(25):
            u = k / 24
            if u < .72:
                v = u / .72; x = sx * math.sin(math.pi * v * .93) * 118 + sx * 6; y = -v * 300
            else:
                v = (u - .72) / .28; x = sx * (math.sin(math.pi * .93) * 118 + 6) * (1 - v); y = -300 * (1 - v)
            pts.append((cx + (x * math.cos(a) - y * math.sin(a)) * s, cy + (x * math.sin(a) + y * math.cos(a)) * s))
        d.polygon(pts, fill=AZUL, outline=O); d.line(pts + [pts[0]], fill=O, width=9, joint="curve")
        for q in (.5, .75):
            p2 = []
            for k in range(3, 22):
                v = k / 24; x = sx * (math.sin(math.pi * v) * 112 * q + 8); y = -v * 270 - 8
                p2.append((cx + (x * math.cos(a) - y * math.sin(a)) * s, cy + (x * math.sin(a) + y * math.cos(a)) * s))
            d.line(p2, fill=AZUL2, width=6)


def areia(d, T, y=1130, cor=(235, 200, 130)):
    d.rectangle([0, y, 1080, 1920], fill=cor); d.line([(0, y), (1080, y)], fill=O, width=8)
    for x in (90, 300, 520, 800, 980):
        d.ellipse([x, y + 60, x + 26, y + 74], fill=(205, 165, 100))
    for i in range(6):
        u = (T * .3 + i / 6) % 1; x = 80 + i * 185; yy = y - u * 560; r = 8 + i % 3 * 5
        d.ellipse([x - r, yy - r, x + r, yy + r], outline=(210, 240, 255), width=5)


def g_adivinha(d, img, t, T, label=True):
    etiqueta(d)
    cartao(d, 285, 870, "A"); estrela(d, 295, 905, .84, T)
    cartao(d, 795, 870, "B"); caranguejo(d, 795, 930, 1.08, T)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 640, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def c_concha(d, img, t, T):
    selo(d); areia(d, T, 1120)
    g = ease(min(1, max(0, t - 1.7) / 1.3)); ab = 6 + 17 * ease(min(1, max(0, t - .6) / 1.0))
    concha(d, 540, 1150, 1.15, ab)
    sx = 205 + ab * 2
    pts = [(0, -165), (-sx, -70), (-sx + 20, 190), (sx - 20, 190), (sx, -70)]
    estrela(d, 540, 690, 1.0, T, pontas=pts, feliz=g < .05)
    if g > .05:
        estomago_fora(d, [(540, 742), (540, 742 + 190 * g)], 58 + 34 * g, T)
        k = pop(min(1, max(0, t - 2.0) / .4))
        if k > .05:
            rotulo(d, 880, 860, "ESTÔMAGO!", int(50 * k) + 1, ROSA)
            seta(d, 830, 895, 660, 915, ROSA, 12)
    k = pop(min(1, max(0, t - .9) / .4))
    if k > .05: rotulo(d, 540, 1225, "PELA FRESTA DA CONCHA", int(52 * k) + 1, AMARELO)


def cerebro(d, cx, cy, s):
    for e, c in ((7, O), (0, (250, 170, 190))):
        for x, y, r in ((-46, 4, 40), (-18, -28, 42), (24, -28, 42), (50, 6, 38), (14, 22, 42), (-20, 22, 42)):
            q = r * s + e; d.ellipse([cx + x * s - q, cy + y * s - q, cx + x * s + q, cy + y * s + q], fill=c)
    for a, b, c_, e in ((-50, -30, 0, 10), (0, -40, 50, 0), (-30, 0, 30, 44)):
        d.arc([cx + a * s, cy + b * s, cx + c_ * s, cy + e * s], 160, 350, fill=(210, 100, 130), width=int(7 * s))


def c_volta(d, img, t, T):
    selo(d); areia(d, T, 1120, (240, 180, 150))
    g = 1 - ease(min(1, max(0, t - .7) / 1.4))
    concha(d, 830, 1135, .8, 20, vazia=True)
    estrela(d, 350, 840, 1.22, T, estomago=g, feliz=g < .05)
    if g > .05:
        seta(d, 560, 1090, 560, 950, (255, 255, 255), 14)
    k = pop(min(1, max(0, t - .5) / .4))
    if k > .05: rotulo(d, 855, 800, "PUXA DE VOLTA!", int(42 * k) + 1, ROSA)
    k = pop(min(1, max(0, t - 2.5) / .4))
    if k > .05:
        cerebro(d, 850, 620, 1.1 * k)
        for a, b in (((-80, -70), (80, 70)), ((80, -70), (-80, 70))):
            for c, w in ((O, 30), (VERM, 18)):
                d.line([(850 + a[0] * k, 620 + a[1] * k), (850 + b[0] * k, 620 + b[1] * k)], fill=c, width=w)
    k = pop(min(1, max(0, t - 4.2) / .4))
    if k > .05: rotulo(d, 540, 1225, "MARMITA AO CONTRÁRIO!", int(54 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="PRA FORA!", titulo_y=400, desenho=g_adivinha, fundo=(F1, F2),
         fala="Adivinha: qual desses bichos põe o estômago pra fora pra comer? A ou B?"),
    dict(tipo="fato", titulo="É O A!", desenho=c_concha, fundo=((70, 190, 220), (10, 60, 110)),
         fala="É o A! A estrela-do-mar abre a concha e enfia o estômago lá dentro!"),
    dict(tipo="fato", titulo="SEM CÉREBRO", desenho=c_volta, fundo=((240, 120, 130), (96, 24, 74)),
         fala="Digere ali mesmo e puxa ele de volta! E nem cérebro ela tem. Marmita ao contrário!"),
    dict(tipo="cta", titulo="PRA FORA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem outro bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "estrela_mar.mp4"))
