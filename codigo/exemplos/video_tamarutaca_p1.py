"""Camarão-louva-a-deus, Parte 1 (BICHOS INSANOS #19). Formato v3 + ESTRATÉGIA DA SEMANA 30/11
(15–20 s, 1 fato + 1 virada, selo visual sem fala, 1 frase de opinião da MAIA). Convite sem a palavra proibida.
Fatos (Patek, Korff & Caldwell, Nature 2004 "Deadly strike mechanism of a mantis shrimp"; UC Berkeley News
21/04/2004; National Geographic): o camarão-louva-a-deus (tamarutaca; ex.: Odontodactylus scyllarus) golpeia
com o apêndice em forma de clava a até ~23 m/s (≈80 km/h) debaixo d'água, com aceleração comparável à de uma
bala calibre 22; o braço é travado e carregado como uma mola (mola em forma de sela) e solto de uma vez; o golpe
é tão rápido que forma bolhas de cavitação que estouram logo depois, então a presa leva 2 impactos."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "BICHOS INSANOS #19"
MAR1 = (20, 120, 140); MAR2 = (4, 26, 40)
VERDE = (60, 190, 120); VERDE2 = (30, 120, 80); LARANJA = (255, 120, 60); AZUL = (70, 140, 255)
AREIA = (210, 185, 130)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def tamarutaca(d, cx, cy, s, T, golpe=0.0, lado=1):
    """Camarão-louva-a-deus de lado. golpe 0 = clava dobrada, 1 = esticada (soco). lado=1 cabeça à direita."""
    L = lado
    # cauda e segmentos (da cauda até a cabeça)
    segs = 7
    for i in range(segs):
        x = cx - L * (260 - i * 55) * s
        y = cy + math.sin(T * 3 + i * 0.6) * 6 * s
        cor = VERDE if i % 2 == 0 else VERDE2
        d.ellipse([x - 45 * s, y - 55 * s, x + 45 * s, y + 55 * s], fill=cor, outline=O, width=5)
    # leque da cauda
    tx = cx - L * 310 * s
    for k, (dy, c) in enumerate(((-60, AZUL), (0, LARANJA), (60, AZUL))):
        d.polygon([(tx, cy), (tx - L * 90 * s, cy + (dy - 35) * s), (tx - L * 90 * s, cy + (dy + 35) * s)],
                  fill=c, outline=O)
    # perninhas
    for i in range(5):
        x = cx - L * (180 - i * 50) * s
        mv = math.sin(T * 10 + i) * 8 * s
        d.line([(x, cy + 50 * s), (x + mv, cy + 100 * s)], fill=LARANJA, width=max(3, int(8 * s)))
    # cabeça
    hx = cx + L * 150 * s
    d.ellipse([hx - 70 * s, cy - 65 * s, hx + 70 * s, cy + 60 * s], fill=VERDE, outline=O, width=5)
    # olhos em haste
    for k, dx in enumerate((10, 45)):
        ex = hx + L * dx * s
        ey = cy - 120 * s + k * 10 * s
        d.line([(hx + L * (dx - 10) * s, cy - 50 * s), (ex, ey)], fill=VERDE2, width=max(3, int(10 * s)))
        d.ellipse([ex - 26 * s, ey - 20 * s, ex + 26 * s, ey + 20 * s], fill=(250, 210, 80), outline=O, width=4)
        d.line([(ex - 24 * s, ey), (ex + 24 * s, ey)], fill=O, width=max(2, int(5 * s)))
    # antenas
    for k in (0, 1):
        ax = hx + L * 60 * s
        d.line([(ax, cy - 30 * s), (ax + L * 140 * s, cy - (130 - k * 60) * s + math.sin(T * 4 + k) * 10 * s)],
               fill=LARANJA, width=max(2, int(5 * s)))
    # braço-clava: ombro na parte de baixo da cabeça
    ox, oy = hx + L * 30 * s, cy + 40 * s
    ang = math.radians(100 - 100 * golpe)  # 100° (dobrado pra baixo) -> 0° (esticado pra frente)
    ex, ey = ox + L * math.cos(ang) * 110 * s, oy + math.sin(ang) * 110 * s
    d.line([(ox, oy), (ex, ey)], fill=LARANJA, width=max(4, int(26 * s)))
    # antebraço/clava
    ang2 = ang - math.radians(150 - 150 * golpe)
    fx, fy = ex + L * math.cos(ang2) * 100 * s, ey + math.sin(ang2) * 100 * s
    d.line([(ex, ey), (fx, fy)], fill=(255, 90, 90), width=max(4, int(30 * s)))
    d.ellipse([fx - 30 * s, fy - 30 * s, fx + 30 * s, fy + 30 * s], fill=(255, 70, 110), outline=O, width=5)
    d.ellipse([ex - 18 * s, ey - 18 * s, ex + 18 * s, ey + 18 * s], fill=LARANJA, outline=O, width=4)
    return fx, fy


def concha(d, x, y, s, rachada=False):
    """Caranguejo genérico (carapaça) que leva o soco."""
    d.ellipse([x - 110 * s, y - 70 * s, x + 110 * s, y + 70 * s], fill=(200, 80, 60), outline=O, width=6)
    for k in (-1, 1):
        for i in range(3):
            d.line([(x + k * 90 * s, y + 20 * s + i * 15 * s), (x + k * 160 * s, y + 60 * s + i * 25 * s)],
                   fill=(170, 60, 45), width=max(3, int(10 * s)))
    d.ellipse([x - 40 * s, y - 100 * s, x - 20 * s, y - 75 * s], fill=O)
    d.ellipse([x + 20 * s, y - 100 * s, x + 40 * s, y - 75 * s], fill=O)
    if rachada:
        d.line([(x - 60 * s, y - 50 * s), (x - 10 * s, y), (x - 40 * s, y + 30 * s), (x + 10 * s, y + 60 * s)],
               fill=O, width=max(3, int(7 * s)))


def fundo_mar(d, T):
    d.rectangle([0, 1120, 1080, 1300], fill=AREIA)
    for i in range(10):
        f = (T * 0.3 + i * 0.1) % 1
        x = 80 + i * 100
        y = 1100 - f * 500
        d.ellipse([x - 8, y - 8, x + 8, y + 8], outline=(200, 240, 255), width=3)


def bolhas_impacto(d, x, y, T, n=7, r=70):
    for i in range(n):
        a = i * 2 * math.pi / n + T * 2
        rr = r * (0.6 + 0.4 * ((T * 3 + i * 0.3) % 1))
        bx, by = x + math.cos(a) * rr, y + math.sin(a) * rr
        d.ellipse([bx - 14, by - 14, bx + 14, by + 14], outline=(220, 250, 255), width=4)


def g_soco(d, img, t, T, label=True):
    etiqueta(d)
    fundo_mar(d, T)
    # ciclo de soco: dobra, solta rápido
    ciclo = (T * 0.9) % 1
    golpe = 1.0 if ciclo > 0.75 else ease(ciclo / 0.75) * 0.15
    fx, fy = tamarutaca(d, 400, 900, 0.95, T, golpe=golpe)
    concha(d, 860, 1000, 0.8, rachada=golpe > 0.5)
    if golpe > 0.5:
        for k in range(4):
            d.line([(fx - 160 - k * 30, fy - 40 + k * 25), (fx - 60 - k * 30, fy - 40 + k * 25)],
                   fill=(255, 255, 255), width=6)
        bolhas_impacto(d, 790, 980, T)
        rotulo(d, 800, 760, "POW!", 70, AMARELO)
    if label:
        k = pop(min(1, max(0, t - 0.5) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1210, "DEBAIXO D'ÁGUA!", int(60 * k) + 1, (150, 240, 255))


def c_mola(d, img, t, T):
    selo(d)
    fundo_mar(d, T)
    # braço grande em close, com a mola carregando e soltando
    carga = (T * 0.8) % 1
    solto = carga > 0.8
    tamarutaca(d, 320, 880, 0.75, T, golpe=1.0 if solto else 0.0)
    # mola desenhada
    mx, my = 760, 820
    comp = 60 if not solto else 160
    voltas = 7
    pts = []
    for i in range(voltas * 2 + 1):
        x = mx - 120 + i * (comp + 120) / (voltas * 2)
        y = my + (-40 if i % 2 else 40)
        pts.append((x, y))
    d.line(pts, fill=(200, 200, 220), width=10)
    d.rectangle([mx - 150, my - 60, mx - 120, my + 60], fill=(120, 120, 140), outline=O, width=4)
    rotulo(d, 760, 700, "TRAVA..." if not solto else "SOLTA!", 56, AMARELO if solto else (255, 255, 255))
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1210, "O BRAÇO É UMA MOLA", int(52 * k) + 1, (150, 240, 255))


def c_duplo(d, img, t, T):
    fundo_mar(d, T)
    concha(d, 620, 960, 1.0, rachada=True)
    # punho chegando
    d.ellipse([200, 860, 300, 960], fill=(255, 70, 110), outline=O, width=6)
    d.line([(60, 910), (200, 910)], fill=(255, 90, 90), width=34)
    # bolhas de vapor crescendo e estourando
    f = (T * 1.2) % 1
    if f < 0.6:
        r = 20 + f * 120
        for i, (bx, by) in enumerate(((380, 880), (420, 960), (360, 1000))):
            d.ellipse([bx - r * (0.6 + i * 0.2), by - r * (0.6 + i * 0.2), bx + r * (0.6 + i * 0.2),
                       by + r * (0.6 + i * 0.2)], outline=(220, 250, 255), width=6)
    else:
        brilhos(d, 400, 940, 110, T, n=10, cor=(220, 250, 255))
        rotulo(d, 400, 940, "PLOC!", 64, (220, 250, 255))
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 330, 700, "1: O SOCO", int(50 * k) + 1, AMARELO)
        rotulo(d, 760, 700, "2: AS BOLHAS", int(50 * k) + 1, (150, 240, 255))
        rotulo(d, 540, 1210, "BOLHAS DE VAPOR ESTOURAM", int(46 * k) + 1, (255, 255, 255))


def c_cta(d, img, t, T):
    g_soco(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="80 KM/H!", titulo_y=400, desenho=g_soco, fundo=(MAR1, MAR2),
         fala="Esse camarão dá um soco a oitenta por hora, debaixo d'água!"),
    dict(tipo="fato", titulo="LOUVA-A-DEUS", desenho=c_mola, fundo=((30, 90, 120), (6, 20, 32)),
         fala="É o camarão-louva-a-deus: o braço trava feito mola e solta."),
    dict(tipo="fato", titulo="SOCO DUPLO", desenho=c_duplo, fundo=((50, 60, 120), (10, 12, 30)),
         fala="A água faz bolhas que estouram: a presa apanha duas vezes. Combo de boxeador!"),
    dict(tipo="cta", titulo="80 KM/H!", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520, desenho=c_cta,
         fundo=(MAR1, MAR2),
         fala="Segue a Maia pra parte dois às seis, ainda mais louca! Porque esse camarão..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "tamarutaca_p1.mp4"))
