"""Elefante, Parte 1 (BICHOS INSANOS #27). Formato v3 + ESTRATÉGIA DA SEMANA 07/12 (15–20 s, 1º quadro legível com
objeto concreto — o elefante de perfil com a tromba erguida —, selo visual sem fala, opinião da MAIA).
Convite sem a palavra proibida.
Fatos (Scholastic Science World "Tremendous Trunks" 2021: tromba com ~40 mil músculos, sem ossos nem articulações,
levanta mais de 700 libras (~318 kg) e pega sementinhas; Smithsonian Magazine 2021 / Schulz et al., J. R. Soc. Interface
2021 (Georgia Tech): a tromba suga ~3 litros de água por segundo, puxando ar a ~530 km/h).
Os desenhos elefante/chao/selo/SERIE e as cores são importados pela P2."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, sol, O
import idioma

SERIE = "BICHOS INSANOS #27"
CINZA = (150, 150, 165); CINZA2 = (115, 115, 132); ROSA = (235, 165, 170); MARFIM = (250, 245, 225)
SAV1 = (240, 175, 70); SAV2 = (90, 40, 10)
AGUA = (70, 170, 220)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def chao(d, y=1150, cor=(190, 140, 70)):
    d.rectangle([0, y, 1080, 1300], fill=cor, outline=O, width=6)
    for i in range(7):
        x = 40 + i * 160
        d.line([(x, y + 40 + (i % 2) * 30), (x + 50, y + 40 + (i % 2) * 30)], fill=(150, 105, 50), width=6)


def tromba_pts(x0, y0, s, L, curva):
    """Pontos da tromba saindo da cabeça. curva 0 = pendurada, 1 = erguida em S, -1 = no chão (encostada)."""
    pts = []
    n = 14
    for i in range(n + 1):
        u = i / n
        if curva >= 0:
            # pendurada -> erguida
            xa = x0 + L * (40 + 60 * u) * s
            ya = y0 + 320 * u * s
            xb = x0 + L * (90 + 140 * u - 60 * u * u) * s
            yb = y0 + (120 * u - 420 * u * u) * s
            xx = xa + (xb - xa) * curva
            yy = ya + (yb - ya) * curva
        else:
            k = -curva
            xa = x0 + L * (40 + 60 * u) * s
            ya = y0 + 320 * u * s
            xb = x0 + L * (60 + 50 * u + 90 * u * u) * s
            yb = y0 + (360 * u) * s
            xx = xa + (xb - xa) * k
            yy = ya + (yb - ya) * k
        pts.append((xx, yy))
    return pts


def elefante(d, cx, cy, s, T, lado=1, curva=0.0, orelha=0.0, inclina=0.0, pe_up=0.0, olho_fechado=False):
    """Elefante de perfil; (cx, cy) = centro do corpo. lado 1 = cabeça à direita. Retorna ponta da tromba."""
    L = lado
    w = max(4, int(8 * s))
    dy = inclina * 30 * s  # inclina pra frente
    # pernas (de trás primeiro)
    for k, (px, up) in enumerate([(-150, 0), (130, pe_up), (-90, 0), (190, 0)]):
        x = cx + px * s * L
        top = cy + 60 * s + (dy if px > 0 else -dy * 0.3)
        bot = cy + 300 * s - up * 70 * s
        cor = CINZA2 if k < 2 else CINZA
        d.rounded_rectangle([x - 45 * s, top, x + 45 * s, bot], radius=int(20 * s), fill=cor, outline=O, width=w)
        for j in range(3):
            d.arc([x - 40 * s + j * 27 * s, bot - 22 * s, x - 18 * s + j * 27 * s, bot - 4 * s], 180, 360, fill=MARFIM, width=max(2, int(5 * s)))
    # rabo
    rx = cx - 250 * s * L
    d.line([(rx, cy - 40 * s), (rx - 40 * s * L, cy + 90 * s)], fill=O, width=max(3, int(8 * s)))
    # corpo
    d.ellipse([cx - 270 * s, cy - 170 * s - dy * 0.3, cx + 270 * s, cy + 160 * s + dy], fill=CINZA, outline=O, width=w)
    # cabeça
    hx, hy = cx + 250 * s * L, cy - 90 * s + dy
    d.ellipse([hx - 130 * s, hy - 130 * s, hx + 130 * s, hy + 120 * s], fill=CINZA, outline=O, width=w)
    # orelha (abana)
    ow = 150 + 30 * orelha
    ox = hx - 70 * s * L
    if L == 1:
        box = [ox - ow * s, hy - 150 * s, ox + 40 * s, hy + 130 * s]
    else:
        box = [ox - 40 * s, hy - 150 * s, ox + ow * s, hy + 130 * s]
    d.ellipse(box, fill=CINZA2, outline=O, width=w)
    ib = [box[0] + 25 * s, box[1] + 30 * s, box[2] - 25 * s, box[3] - 30 * s]
    d.ellipse(ib, fill=ROSA, outline=None)
    # tromba
    pts = tromba_pts(hx + 60 * s * L, hy + 20 * s, s, L, curva)
    larg = [int((70 - 40 * i / (len(pts) - 1)) * s) for i in range(len(pts))]
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i + 1]], fill=O, width=larg[i] + 2 * w)
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i + 1]], fill=CINZA, width=larg[i])
        d.ellipse([pts[i][0] - larg[i] / 2, pts[i][1] - larg[i] / 2, pts[i][0] + larg[i] / 2, pts[i][1] + larg[i] / 2], fill=CINZA)
    for i in range(2, len(pts) - 1, 2):  # anéis
        x, y = pts[i]
        r = larg[i] * 0.42
        d.line([(x - r, y - r * 0.2), (x + r, y + r * 0.2)], fill=CINZA2, width=max(2, int(4 * s)))
    # presa
    tx, ty = hx + 70 * s * L, hy + 70 * s
    d.polygon([(tx, ty), (tx + 90 * s * L, ty + 40 * s), (tx + 20 * s * L, ty + 30 * s)], fill=MARFIM, outline=O)
    # olho
    ex, ey = hx + 40 * s * L, hy - 30 * s
    if olho_fechado:
        d.arc([ex - 18 * s, ey - 10 * s, ex + 18 * s, ey + 14 * s], 0, 180, fill=O, width=max(3, int(6 * s)))
    else:
        d.ellipse([ex - 16 * s, ey - 18 * s, ex + 16 * s, ey + 18 * s], fill=(255, 255, 255), outline=O, width=max(3, int(5 * s)))
        d.ellipse([ex - 7 * s, ey - 6 * s, ex + 7 * s, ey + 10 * s], fill=O)
    return pts[-1]


def musculos(d, pts, T, n=40):
    """Risquinhos vermelhos piscando ao longo da tromba (fibras musculares)."""
    for i in range(n):
        j = (i * 7) % (len(pts) - 1)
        x0, y0 = pts[j]; x1, y1 = pts[j + 1]
        u = (i % 5) / 5
        x = x0 + (x1 - x0) * u; y = y0 + (y1 - y0) * u
        if math.sin(T * 6 + i) > 0:
            d.line([(x - 10, y - 6), (x + 10, y + 6)], fill=(230, 70, 80), width=5)


def g_tromba(d, img, t, T, label=True):
    etiqueta(d)
    chao(d)
    c = 0.85 + 0.15 * math.sin(T * 2)
    elefante(d, 430, 860, 0.95, T, curva=c, orelha=math.sin(T * 3))
    pts = tromba_pts(430 + 250 * 0.95 + 60 * 0.95, 860 - 90 * 0.95 + 20 * 0.95, 0.95, 1, c)
    musculos(d, pts, T)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1235, "ZERO OSSO NA TROMBA", int(50 * k) + 1, AMARELO)


def c_pega(d, img, t, T):
    selo(d)
    chao(d, 1120, (120, 160, 80))
    g = ease(min(1, max(0, t - 0.2) / 1.2))
    ponta = elefante(d, 380, 840, 0.85, T, curva=-g, orelha=0.3 * math.sin(T * 3))
    # sementinha e tronco
    d.ellipse([ponta[0] - 12, ponta[1] - 8, ponta[0] + 12, ponta[1] + 8], fill=(150, 100, 40), outline=O, width=3)
    tx = 870
    lift = 120 * ease(min(1, max(0, t - 1.4) / 1.0))
    d.rounded_rectangle([tx - 150, 1040 - lift, tx + 150, 1100 - lift], radius=26, fill=(140, 90, 50), outline=O, width=6)
    d.ellipse([tx + 120, 1040 - lift, tx + 170, 1100 - lift], fill=(200, 150, 90), outline=O, width=5)
    rotulo(d, tx, 930 - lift, "+300 KG", 54, AMARELO)
    rotulo(d, ponta[0], 1168, "SEMENTE", 34, (255, 255, 255))
    k = pop(min(1, max(0, t - 1.6) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1235, "DA SEMENTE AO TRONCO", int(50 * k) + 1, (255, 255, 255))


def c_canudo(d, img, t, T):
    selo(d)
    # lago
    d.rectangle([0, 1080, 1080, 1300], fill=AGUA, outline=O, width=6)
    for i in range(6):
        x = 50 + i * 180
        d.arc([x, 1110 + (i % 2) * 40, x + 110, 1140 + (i % 2) * 40], 200, 340, fill=(200, 235, 250), width=5)
    ponta = elefante(d, 720, 820, 0.8, T, lado=-1, curva=-1.0)
    # água subindo pela tromba (bolinhas azuis)
    pts = tromba_pts(720 - 250 * 0.8 - 60 * 0.8, 820 - 90 * 0.8 + 20 * 0.8, 0.8, -1, -1.0)
    for i in range(6):
        u = ((T * 1.8 + i / 6) % 1)
        j = int((1 - u) * (len(pts) - 1))
        x, y = pts[j]
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(140, 220, 255), outline=O, width=3)
    k = pop(min(1, max(0, t - 0.4) / 0.5))
    if k > 0.05:
        rotulo(d, 300, 540, "3 LITROS", int(80 * k) + 1, (140, 230, 255))
        rotulo(d, 300, 615, "POR SEGUNDO", int(48 * k) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 1.8) / 0.5))
    if k2 > 0.05:
        rotulo(d, 540, 1235, "UM CANUDO GIGANTE!", int(52 * k2) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_tromba(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="40 MIL!", titulo_y=400, desenho=g_tromba, fundo=(SAV1, SAV2),
         fala="Esse nariz tem uns quarenta mil músculos, e nenhum osso!"),
    dict(tipo="fato", titulo="ELEFANTE", desenho=c_pega, fundo=((110, 170, 220), (16, 40, 70)),
         fala="É a tromba do elefante! Ela pega de uma sementinha até mais de trezentos quilos."),
    dict(tipo="fato", titulo="O CANUDO", desenho=c_canudo, fundo=((160, 110, 200), (30, 14, 56)),
         fala="E suga três litros de água por segundo! Um canudo gigante!"),
    dict(tipo="cta", titulo="40 MIL!", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520,
         desenho=c_cta, fundo=(SAV1, SAV2),
         fala="Segue a Maia: parte dois às seis, ainda mais louca! Porque esse nariz..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "elefante_p1.mp4"))
