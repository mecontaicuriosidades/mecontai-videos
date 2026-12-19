"""Borboleta: sente o gosto com os pés e bebe lágrima de tartaruga (BICHOS INSANOS #34). Vídeo ÚNICO do dia (sem Parte 1/2),
"ADIVINHA" A ou B. Resposta certa: A.
Fatos: borboletas têm receptores de gosto nos pés e, ao pousar, testam se a planta serve pros ovos e pras lagartas
(National Geographic, "Butterflies"; Washington State University, Ask Dr. Universe); na Amazônia (rio Tambopata, Peru)
borboletas bebem lágrimas de tartarugas (tracajá, Podocnemis unifilis) atrás de sódio, que o néctar quase não tem
(Live Science 2018, entomólogo Phil Torres)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_cavalo_marinho_p1 import cartao
from video_braco_sobe import membro

SERIE = "BICHOS INSANOS #34"
ASA = (255, 140, 40); ASA2 = (255, 205, 90); CORPO = (70, 50, 90)
CASCO = (96, 120, 60); CASCO2 = (64, 86, 44); PELE = (150, 180, 90); MANCHA = (250, 220, 80)
G1 = (120, 205, 90); G2 = (10, 70, 60)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def borboleta(d, cx, cy, s, T, pes=0.0, tromba=None, voa=False):
    """De lado, olhando pra direita; (cx, cy) = centro do corpo. pes 0..1 = pés acesos. tromba = ponto onde a tromba encosta."""
    f = .72 + .28 * math.sin(T * (16 if voa else 4))
    def asa(ox, dx, h, w, c1, c2):
        base = (cx + ox * s, cy - 10 * s)
        pts = []
        for k in range(25):
            a = math.pi * 2 * k / 24
            px = math.sin(a) * w * (1 - .45 * (1 + math.cos(a)) / 2 * -1 * -1)
            py = (1 - math.cos(a)) / 2
            px = math.sin(a) * w * (.35 + .75 * py)
            pts.append((base[0] + (px + dx * py * f) * s, base[1] - h * py * f * s))
        d.polygon(pts, fill=c1); d.line(pts + pts[:2], fill=O, width=max(5, int(9 * s)), joint="curve")
        q = [(base[0] + (x - base[0]) * .72, base[1] + (y - base[1]) * .72) for x, y in pts]
        d.polygon(q, fill=c2)
        for k in (-.5, 0, .5):
            d.line([base, (base[0] + (dx * f + k * w * 1.2) * s, base[1] - h * .92 * f * s)], fill=O, width=max(3, int(4 * s)))
        for k in (-.55, -.2, .15, .5):
            el(d, base[0] + (dx * f + k * w * 1.25) * s, base[1] - h * (.9 - abs(k) * .16) * f * s, 9 * s, 9 * s, (255, 255, 255), 0)
    asa(20, 60, 270, 105, (225, 105, 30), (255, 170, 60))
    asa(-30, -95, 240, 110, ASA, ASA2)
    for i, x in enumerate((-34, 8, 48)):
        a = (cx + x * s, cy + 18 * s); b = (cx + (x - 16 + i * 14) * s, cy + 66 * s); c = (cx + (x - 22 + i * 26) * s, cy + 112 * s)
        d.line([a, b, c], fill=O, width=max(5, int(11 * s)), joint="curve")
        if pes > .03:
            r = (17 + 5 * math.sin(T * 8 + i)) * s * pes; el(d, c[0], c[1], r, r, (255, 80, 130), max(3, int(5 * s)))
    membro(d, [(cx - 110 * s, cy + 22 * s), (cx + 46 * s, cy)], 34 * s, CORPO)
    for k in (-80, -48, -16): d.line([(cx + k * s, cy + 2 * s), (cx + (k + 4) * s, cy + 30 * s)], fill=(250, 200, 90), width=max(3, int(6 * s)))
    hx, hy = cx + 82 * s, cy - 16 * s
    for k in (0, 1):
        x2, y2 = hx + (46 + k * 46) * s, hy - (106 - k * 24) * s
        d.line([(hx + 6 * s, hy - 24 * s), (hx + (18 + k * 24) * s, hy - 70 * s), (x2, y2)], fill=O, width=max(4, int(7 * s)), joint="curve"); el(d, x2, y2, 9 * s, 9 * s, O, 0)
    el(d, hx, hy, 40 * s, 38 * s, CORPO, max(4, int(7 * s)))
    if T % 3.3 < .12: d.line([(hx, hy - 4 * s), (hx + 28 * s, hy - 4 * s)], fill=(255, 255, 255), width=max(4, int(6 * s)))
    else:
        el(d, hx + 13 * s, hy - 6 * s, 20 * s, 22 * s, (255, 255, 255), max(2, int(4 * s))); el(d, hx + 19 * s, hy - 4 * s, 9 * s, 11 * s, O, 0)
    if tromba:
        m = ((hx + tromba[0]) / 2 + 18 * s, min(hy, tromba[1]) + 4 * s); pts = []
        for k in range(17):
            u = k / 16; pts.append(tuple((1 - u) ** 2 * p + 2 * u * (1 - u) * q + u * u * r for p, q, r in zip((hx + 30 * s, hy + 16 * s), m, tromba)))
        d.line(pts, fill=O, width=int(16 * s), joint="curve"); d.line(pts, fill=(255, 120, 160), width=int(7 * s), joint="curve")
        u = (T * 1.4) % 1; p = pts[int((1 - u) * 16)]; el(d, p[0], p[1], 9 * s, 9 * s, (130, 220, 255), 3)
    else:
        pts = [(hx + (34 + 17 * math.cos(a) * (1 - a / 16)) * s, hy + (30 + 17 * math.sin(a) * (1 - a / 16)) * s) for a in [k * .5 for k in range(22)]]
        d.line(pts, fill=O, width=max(4, int(6 * s)), joint="curve")


def tartaruga(d, cx, cy, s, T, choro=0.0):
    """De lado, cabeça pra direita. Retorna o ponto do olho."""
    w = max(5, int(9 * s))
    for x in (-110, 80): membro(d, [(cx + x * s, cy + 40 * s), (cx + (x - 12) * s, cy + 104 * s)], 58 * s, PELE)
    d.polygon([(cx - 178 * s, cy + 26 * s), (cx - 232 * s, cy + 62 * s), (cx - 160 * s, cy + 58 * s)], fill=PELE, outline=O)
    n = 5 * math.sin(T * 2) * s
    hx, hy = cx + 250 * s, cy - 62 * s + n
    membro(d, [(cx + 130 * s, cy + 30 * s), (hx - 30 * s, hy + 18 * s)], 70 * s, PELE)
    d.chord([cx - 195 * s, cy - 170 * s, cx + 185 * s, cy + 240 * s], 180, 360, fill=CASCO, outline=O, width=w)
    for x, h in ((-100, 78), (-5, 112), (90, 78)):
        p = [(cx + (x + 44 * math.cos(a)) * s, cy + (-h + 14 + 38 * math.sin(a)) * s) for a in [k * math.pi / 3 for k in range(6)]]
        d.polygon(p, fill=CASCO2); d.line(p + p[:2], fill=O, width=max(3, w - 4), joint="curve")
    d.rounded_rectangle([cx - 204 * s, cy + 16 * s, cx + 194 * s, cy + 58 * s], radius=int(20 * s), fill=MANCHA, outline=O, width=w)
    el(d, hx, hy, 76 * s, 60 * s, PELE, w)
    for x, y, r in ((-46, 10, 12), (-30, 34, 9), (-34, -26, 10)): el(d, hx + x * s, hy + y * s, r * s, r * s, MANCHA, 0)
    d.arc([hx + 2 * s, hy - 14 * s, hx + 66 * s, hy + 40 * s], 20, 130, fill=O, width=w)
    ex, ey = hx + 26 * s, hy - 16 * s
    if T % 2.9 < .12 and not choro: d.line([(ex - 18 * s, ey), (ex + 18 * s, ey)], fill=O, width=w)
    else:
        el(d, ex, ey, 22 * s, 24 * s, (255, 255, 255), max(3, w - 4)); el(d, ex + 5 * s, ey + 2 * s, 11 * s, 13 * s, O, 0); el(d, ex + 9 * s, ey - 4 * s, 4 * s, 4 * s, (255, 255, 255), 0)
    if choro:
        el(d, ex, ey + 25 * s, 18 * s, 8 * s, (130, 220, 255), 3)
    return ex, ey


def folha(d, x0, y, x1, h):
    pts = [(x0 + (x1 - x0) * k / 20, y - math.sin(math.pi * k / 20) * h * .25) for k in range(21)] + [(x1 - (x1 - x0) * k / 20, y + math.sin(math.pi * k / 20) * h) for k in range(21)]
    d.polygon(pts, fill=(70, 180, 80)); d.line(pts, fill=O, width=8, joint="curve")
    d.line([(x0 + 20, y + 6), (x1 - 20, y + 6)], fill=(30, 110, 60), width=8)
    for k in range(1, 8):
        x = x0 + (x1 - x0) * k / 8; d.line([(x, y + 6), (x + 46, y + math.sin(math.pi * k / 8) * h * .7)], fill=(30, 110, 60), width=6)


def g_adivinha(d, img, t, T, label=True):
    etiqueta(d)
    cartao(d, 285, 870, "A"); borboleta(d, 270, 985, .86, T)
    cartao(d, 795, 870, "B"); tartaruga(d, 755, 960, .66, T)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 640, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def c_pes(d, img, t, T):
    selo(d)
    folha(d, 120, 1060, 1010, 130)
    d.line([(1005, 1062), (1080, 1030)], fill=O, width=26); d.line([(1005, 1062), (1080, 1030)], fill=(40, 130, 60), width=14)
    k = ease(min(1, t / .8))
    borboleta(d, 450, 935 - 160 * (1 - k), 1.15, T, pes=ease(min(1, max(0, t - .9) / .4)), voa=k < 1)
    k = pop(min(1, max(0, t - 1.2) / .4))
    if k > .05:
        rotulo(d, 820, 800, "SENSORES", int(54 * k) + 1, (255, 170, 200)); rotulo(d, 820, 862, "DE GOSTO!", int(54 * k) + 1, (255, 170, 200))
        seta(d, 760, 905, 620, 1030, (255, 170, 200), 12)
    k = pop(min(1, max(0, t - 3.0) / .4))
    if k > .05: rotulo(d, 540, 1235, "PISOU, PROVOU!", int(60 * k) + 1, AMARELO)


def c_lagrima(d, img, t, T):
    selo(d)
    d.rectangle([0, 1120, 1080, 1920], fill=(40, 130, 160)); d.line([(0, 1120), (1080, 1120)], fill=O, width=8)
    for i in range(7):
        x = (i * 190 + T * 40) % 1260 - 90; d.arc([x, 1150 + i % 3 * 34, x + 90, 1180 + i % 3 * 34], 200, 340, fill=(150, 220, 235), width=7)
    membro(d, [(60, 1140), (960, 1120)], 80, (130, 84, 50))
    s = 1.5
    hx, hy = 330 + 250 * s, 960 - 62 * s
    olho = (hx + 26 * s, hy - 16 * s + 5 * math.sin(T * 2) * s)
    tartaruga(d, 330, 960, s, T, choro=1)
    borboleta(d, hx - 122, hy - 190, .82, T, tromba=(olho[0] + 6, olho[1] - 26) if t > .7 else None)
    u = (T * .7) % 1  # lágrima caindo
    x, y = olho[0] + 36, olho[1] + 38 + u * 190
    d.polygon([(x, y - 30), (x + 17, y + 2), (x - 17, y + 2)], fill=(130, 220, 255)); el(d, x, y + 6, 18, 18, (130, 220, 255), 0)
    k = pop(min(1, max(0, t - 2.3) / .4))
    if k > .05:
        rotulo(d, 900, 640, "TEM", int(54 * k) + 1); rotulo(d, 900, 704, "SAL!", int(70 * k) + 1, (190, 240, 255))
        seta(d, 880, 752, 790, 815, (190, 240, 255), 12)
    k = pop(min(1, max(0, t - 3.6) / .4))
    if k > .05: rotulo(d, 540, 1235, "LANCHE DE LÁGRIMA!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="PISA, PROVA", titulo_y=400, desenho=g_adivinha, fundo=(G1, G2),
         fala="Adivinha: qual desses bichos sente o gosto com os pés? A ou B?"),
    dict(tipo="fato", titulo="É O A!", desenho=c_pes, fundo=((110, 200, 240), (30, 80, 150)),
         fala="É o A! A borboleta pisa na folha e já sabe se ela serve pros filhotes!"),
    dict(tipo="fato", titulo="E O B?", desenho=c_lagrima, fundo=((255, 190, 110), (170, 80, 90)),
         fala="E na Amazônia, elas bebem lágrima de tartaruga, atrás de sal! Que lanche!"),
    dict(tipo="cta", titulo="PISA, PROVA", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(G1, G2),
         fala="Segue a Maia: amanhã tem outro bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "borboleta.mp4"))
