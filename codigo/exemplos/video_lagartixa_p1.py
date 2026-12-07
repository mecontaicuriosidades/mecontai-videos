"""Lagartixa, Parte 1 (BICHOS INSANOS #22). Formato v3 + ESTRATÉGIA DA SEMANA 07/12
(15–20 s, 1º quadro legível com objeto concreto, selo visual sem fala, opinião da MAIA). Convite sem a palavra proibida.
Fatos (Autumn et al., "Adhesive force of a single gecko foot-hair", Nature 405:681, 2000; comunicado UC Berkeley
07/06/2000; Wikipedia "Gecko feet"): as lagartixas (gekkonídeos, como a lagartixa-de-parede) andam no vidro e no teto
de cabeça pra baixo sem cola nem ventosa; nos dedos há milhões de pelinhos microscópicos (cerdas, que se dividem em
centenas de pontinhas) que grudam pela atração entre moléculas (forças de van der Waals); em teoria, todas as cerdas
de uma lagartixa grande (tokay) juntas aguentariam cerca de 130 kg. Os desenhos lagartixa/selo/SERIE e as cores são
importados pela P2."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "BICHOS INSANOS #22"
TETO1 = (150, 110, 70); TETO2 = (40, 26, 16)
PELE = (205, 190, 140); PELE2 = (160, 140, 95); PINTA = (120, 100, 65)
LAMPADA = (255, 235, 150)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def _pata(d, x, y, ang, s, cor=PELE):
    """Pata com 5 dedos de pontas largas (almofadas adesivas)."""
    for k in range(5):
        a = ang + (k - 2) * 0.38
        x1, y1 = x + math.cos(a) * 46 * s, y + math.sin(a) * 46 * s
        d.line([(x, y), (x1, y1)], fill=O, width=max(4, int(14 * s)))
        d.line([(x, y), (x1, y1)], fill=cor, width=max(2, int(8 * s)))
        r = 11 * s
        d.ellipse([x1 - r, y1 - r, x1 + r, y1 + r], fill=cor, outline=O, width=max(2, int(4 * s)))


def lagartixa(d, cx, cy, s, T, ang=0.0, anda=True, cor=PELE, cor2=PELE2, rabo=True):
    """Lagartixa vista de cima (cabeça para cima quando ang=0). ang em rad gira o corpo."""
    ca, sa = math.cos(ang), math.sin(ang)

    def P(x, y):
        return (cx + (x * ca - y * sa) * s, cy + (x * sa + y * ca) * s)

    fase = math.sin(T * 6) if anda else 0.0
    # rabo ondulado
    if rabo:
        pts = [P(14 * math.sin(i / 3 + T * 4 * (1 if anda else 0)) * (i / 10), 90 + i * 16) for i in range(16)]
        for i in range(len(pts) - 1):
            w = max(3, int((30 - i * 1.7) * s))
            d.line([pts[i], pts[i + 1]], fill=O, width=w + 6)
        for i in range(len(pts) - 1):
            w = max(2, int((30 - i * 1.7) * s))
            d.line([pts[i], pts[i + 1]], fill=cor, width=w)
    # pernas (dianteiras e traseiras, alternando)
    for lado in (-1, 1):
        for yy, fs in ((-45, 1), (70, -1)):
            off = 18 * fase * fs * lado
            jx, jy = P(lado * 40, yy)
            px, py = P(lado * 95, yy - 25 + off)
            d.line([(jx, jy), (px, py)], fill=O, width=max(5, int(24 * s)))
            d.line([(jx, jy), (px, py)], fill=cor, width=max(3, int(16 * s)))
            base = 0.0 if lado == 1 else math.pi
            _pata(d, px, py, ang + base + (-lado * 0.6 if yy < 0 else lado * 0.6), s, cor)
    # corpo
    corpo = [P(50 * math.cos(a), 105 * math.sin(a) + 10) for a in [i * math.pi / 18 for i in range(36)]]
    d.polygon(corpo, fill=cor, outline=O)
    d.line(corpo + [corpo[0]], fill=O, width=max(3, int(6 * s)))
    for (px, py) in ((-18, -30), (15, 0), (-10, 35), (20, 60), (-20, 75)):
        x, y = P(px, py)
        r = 7 * s
        d.ellipse([x - r, y - r, x + r, y + r], fill=PINTA)
    # cabeça
    cab = [P(42 * math.cos(a), 50 * math.sin(a) - 125) for a in [i * math.pi / 18 for i in range(36)]]
    d.polygon(cab, fill=cor, outline=O)
    d.line(cab + [cab[0]], fill=O, width=max(3, int(6 * s)))
    for lado in (-1, 1):
        ex, ey = P(lado * 34, -135)
        r = 15 * s
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(235, 200, 90), outline=O, width=max(2, int(4 * s)))
        d.line([(ex, ey - r * 0.8), (ex, ey + r * 0.8)], fill=O, width=max(2, int(4 * s)))


def lampada(d, x, y, T):
    d.line([(x, 480), (x, y - 50)], fill=O, width=6)
    r = 46 + 4 * math.sin(T * 5)
    for k in range(3):
        rr = r + 30 + k * 26
        d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=(255, 235, 150, 60), width=6)
    d.ellipse([x - r, y - r, x + r, y + r], fill=LAMPADA, outline=O, width=5)


def teto(d):
    # tábuas do teto vistas de baixo
    for i in range(6):
        y = 520 + i * 125
        d.line([(0, y), (1080, y)], fill=(110, 78, 48), width=5)


def g_teto(d, img, t, T, label=True):
    etiqueta(d)
    teto(d)
    lampada(d, 860, 640, T)
    y = 820 - 30 * math.sin(T * 0.8)
    lagartixa(d, 450, y, 1.3, T, ang=0.2)
    # setinha de gravidade: ela está de cabeça pra baixo
    rotulo(d, 860, 830, "TETO", 46, (255, 255, 255))
    seta(d, 860, 900, 860, 1040, cor=(255, 120, 120), w=12)
    rotulo(d, 860, 1080, "GRAVIDADE", 36, (255, 150, 150))
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1215, "SEM COLA NENHUMA", int(58 * k) + 1, AMARELO)


def c_pelinhos(d, img, t, T):
    selo(d)
    # dedo grande com lamelas à esquerda
    cx, cy = 300, 850
    d.rounded_rectangle([cx - 110, cy - 260, cx + 110, cy + 260], radius=100, fill=PELE, outline=O, width=8)
    for i in range(9):
        y = cy - 200 + i * 50
        d.arc([cx - 95, y - 20, cx + 95, y + 30], 200, 340, fill=PELE2, width=10)
    # lupa
    g = ease(min(1, t / 0.8))
    zx, zy, zr = 760, 830, 230 * g + 1
    d.line([(cx + 90, cy - 40), (zx - zr * 0.8, zy - zr * 0.3)], fill=(255, 255, 255), width=4)
    d.line([(cx + 90, cy + 40), (zx - zr * 0.8, zy + zr * 0.3)], fill=(255, 255, 255), width=4)
    d.ellipse([zx - zr, zy - zr, zx + zr, zy + zr], fill=(240, 230, 200), outline=O, width=10)
    if g > 0.6:
        for i in range(-9, 10):
            x0 = zx + i * 22
            h = math.sqrt(max(0, zr ** 2 - (i * 22) ** 2)) * 0.85
            if h < 20:
                continue
            onda = 6 * math.sin(T * 3 + i)
            d.line([(x0, zy + h), (x0 + onda, zy - h + 40)], fill=PINTA, width=6)
            for k in (-1, 0, 1):
                d.line([(x0 + onda, zy - h + 40), (x0 + onda + k * 10, zy - h + 18)], fill=PINTA, width=3)
    k = pop(min(1, max(0, t - 0.4) / 0.5))
    if k > 0.05:
        rotulo(d, zx, zy + zr + 50, "MILHÕES DE PELINHOS", int(46 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1200, "GRUDAM POR ATRAÇÃO ENTRE MOLÉCULAS", int(40 * k) + 1, AMARELO)


def c_peso(d, img, t, T):
    # lagartixa no teto segurando um peso enorme pendurado
    d.rectangle([0, 470, 1080, 520], fill=(110, 78, 48))
    lagartixa(d, 540, 640, 0.75, T, ang=math.pi, anda=False)
    g = ease(min(1, t / 1.0))
    yb = 760 + 120 * g
    d.line([(540, 560), (540, yb)], fill=(240, 240, 240), width=6)
    d.polygon([(400, yb + 260), (680, yb + 260), (630, yb), (450, yb)], fill=(90, 95, 110), outline=O)
    d.line([(400, yb + 260), (680, yb + 260), (630, yb), (450, yb), (400, yb + 260)], fill=O, width=8)
    rotulo(d, 540, yb + 140, "+100 KG", 74, AMARELO)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 860, 640, "EM TEORIA", int(48 * k) + 1, (255, 255, 255))


def c_cta(d, img, t, T):
    g_teto(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="SEM COLA!", titulo_y=400, desenho=g_teto, fundo=(TETO1, TETO2),
         fala="Essa lagartixa anda no teto de cabeça pra baixo, sem cola!"),
    dict(tipo="fato", titulo="O SEGREDO", desenho=c_pelinhos, fundo=((70, 90, 150), (14, 18, 40)),
         fala="Nos dedos, milhões de pelinhos microscópicos grudam por atração entre moléculas."),
    dict(tipo="fato", titulo="O PESO", desenho=c_peso, fundo=((120, 60, 90), (30, 12, 24)),
         fala="Numa lagartixa grande, aguentariam mais de cem quilos! Eu queria esse pé!"),
    dict(tipo="cta", titulo="SEM COLA!", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520,
         desenho=c_cta, fundo=(TETO1, TETO2),
         fala="Segue a Maia: parte dois às seis, mais louca! Porque essa lagartixa..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "lagartixa_p1.mp4"))
