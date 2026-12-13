"""Girafa, Parte 1 (BICHOS INSANOS #28). Formato v3 + ESTRATÉGIA DA SEMANA 07/12 (15–20 s, 1º quadro legível com
objeto concreto — a girafa de perfil com a língua escura pra fora —, selo visual sem fala, opinião da MAIA).
Convite sem a palavra proibida.
Fatos (Giraffe Conservation Foundation "How long is a giraffe's tongue? What color is it?": língua de 45–50 cm,
roxo-escura/azulada/preta, a cor provavelmente protege contra queimadura de sol porque ela passa boa parte do dia
comendo; língua preênsil que se enrola nos galhos de acácia entre os espinhos; IFLScience e ZME Science sobre a cor).
Os desenhos girafa/acacia/chao/selo/SERIE e as cores são importados pela P2."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, sol, O
import idioma

SERIE = "BICHOS INSANOS #28"
AMAR = (242, 192, 92); MANCHA = (165, 95, 40); CASCO = (70, 50, 40)
LINGUA = (60, 42, 92); LINGUA2 = (50, 30, 80)
FOLHA = (90, 170, 70); FOLHA2 = (50, 110, 40); GALHO = (110, 75, 45)
CEU1 = (120, 200, 240); CEU2 = (20, 60, 110)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def chao(d, y=1200, cor=(200, 160, 80)):
    d.rectangle([0, y, 1080, 1300], fill=cor, outline=O, width=6)
    for i in range(6):
        x = 60 + i * 180
        d.line([(x, y + 35 + (i % 2) * 25), (x + 40, y + 20 + (i % 2) * 25)], fill=(120, 150, 60), width=6)


def _manchas(d, pts, s):
    for (x, y, r) in pts:
        d.polygon([(x - r * s, y), (x - r * 0.4 * s, y - r * 0.8 * s), (x + r * 0.7 * s, y - r * 0.6 * s),
                   (x + r * s, y + r * 0.2 * s), (x + r * 0.3 * s, y + r * 0.9 * s), (x - r * 0.6 * s, y + r * 0.7 * s)],
                  fill=MANCHA)


def girafa(d, cx, cy, s, T, lado=1, lingua=0.0, olho_fechado=False, pescoco_raiox=False, mastiga=0.0):
    """Girafa de perfil; (cx, cy) = centro do corpo; lado 1 = cabeça à direita.
    lingua 0..1 = quanto a língua sai. Retorna (boca_x, boca_y, ponta_lingua_x, ponta_lingua_y)."""
    L = lado
    w = max(4, int(7 * s))
    X = lambda dx: cx + dx * s * L
    # pernas (de trás pra frente)
    for k, px in enumerate([-140, 95, -95, 140]):
        x = X(px)
        cor = (220, 172, 80) if k < 2 else AMAR
        d.rounded_rectangle([x - 18 * s, cy + 40 * s, x + 18 * s, cy + 250 * s], radius=int(10 * s), fill=cor, outline=O, width=w)
        d.rectangle([x - 18 * s, cy + 232 * s, x + 18 * s, cy + 252 * s], fill=CASCO, outline=O, width=max(2, int(4 * s)))
    # rabo
    d.line([(X(-185), cy - 40 * s), (X(-215), cy + 90 * s)], fill=O, width=max(3, int(6 * s)))
    d.ellipse([X(-215) - 12 * s, cy + 80 * s, X(-215) + 12 * s, cy + 115 * s], fill=O)
    # corpo
    d.ellipse([cx - 195 * s, cy - 95 * s, cx + 195 * s, cy + 95 * s], fill=AMAR, outline=O, width=w)
    _manchas(d, [(X(-110), cy - 20 * s, 34), (X(-30), cy + 30 * s, 30), (X(50), cy - 30 * s, 32), (X(120), cy + 25 * s, 26),
                 (X(-60), cy - 60 * s, 20), (X(10), cy - 70 * s, 18)], s)
    # pescoço
    neck = [(X(80), cy - 70 * s), (X(185), cy - 10 * s), (X(275), cy - 420 * s), (X(200), cy - 445 * s)]
    d.polygon(neck, fill=AMAR, outline=O)
    d.line(neck + [neck[0]], fill=O, width=w)
    # crina
    for i in range(9):
        u = i / 9
        x0 = X(90 + 110 * u); y0 = cy - (85 + 360 * u) * s
        d.line([(x0, y0), (x0 - 16 * s * L, y0 - 10 * s)], fill=(140, 80, 35), width=max(3, int(7 * s)))
    if pescoco_raiox:
        # 7 vértebras grandes dentro do pescoço
        for i in range(7):
            u = (i + 0.5) / 7
            x = X(140 + 95 * u); y = cy - (40 + 390 * u) * s
            d.rounded_rectangle([x - 26 * s, y - 24 * s, x + 26 * s, y + 24 * s], radius=int(10 * s), fill=(250, 248, 235), outline=O, width=max(3, int(5 * s)))
    else:
        _manchas(d, [(X(160), cy - 90 * s, 22), (X(185), cy - 180 * s, 20), (X(210), cy - 270 * s, 18), (X(232), cy - 355 * s, 16)], s)
    # cabeça
    hx, hy = X(255), cy - 470 * s
    if L == 1:
        box = [hx - 50 * s, hy - 42 * s, hx + 115 * s, hy + 36 * s]
    else:
        box = [hx - 115 * s, hy - 42 * s, hx + 50 * s, hy + 36 * s]
    # ossicones
    for ox in (-25, 5):
        x = hx + ox * s * L
        d.line([(x, hy - 30 * s), (x - 6 * s * L, hy - 95 * s)], fill=O, width=max(5, int(16 * s)))
        d.line([(x, hy - 30 * s), (x - 6 * s * L, hy - 95 * s)], fill=AMAR, width=max(3, int(9 * s)))
        d.ellipse([x - 6 * s * L - 13 * s, hy - 110 * s, x - 6 * s * L + 13 * s, hy - 84 * s], fill=CASCO, outline=O, width=max(2, int(4 * s)))
    # orelha
    ex0 = hx - 55 * s * L
    d.ellipse([ex0 - 34 * s, hy - 40 * s, ex0 + 34 * s, hy - 14 * s], fill=AMAR, outline=O, width=max(3, int(5 * s)))
    d.ellipse(box, fill=AMAR, outline=O, width=w)
    # focinho mais claro
    fx = hx + 92 * s * L
    d.ellipse([fx - 30 * s, hy - 26 * s, fx + 30 * s, hy + 34 * s], fill=(250, 220, 150), outline=None)
    d.ellipse([fx + 4 * s * L - 6 * s, hy - 14 * s, fx + 4 * s * L + 6 * s, hy - 2 * s], fill=O)  # narina
    # olho
    ox, oy = hx + 20 * s * L, hy - 12 * s
    if olho_fechado:
        d.arc([ox - 14 * s, oy - 8 * s, ox + 14 * s, oy + 12 * s], 0, 180, fill=O, width=max(3, int(5 * s)))
    else:
        d.ellipse([ox - 14 * s, oy - 15 * s, ox + 14 * s, oy + 15 * s], fill=(255, 255, 255), outline=O, width=max(3, int(4 * s)))
        d.ellipse([ox - 6 * s, oy - 6 * s, ox + 7 * s, oy + 9 * s], fill=O)
        for (a, b) in ((-12, -18), (0, -21), (12, -18)):  # cílios
            d.line([(ox + a * s, oy - 14 * s), (ox + a * 1.3 * s, oy + b * 1.25 * s)], fill=O, width=max(2, int(3 * s)))
    # boca e língua
    mx, my = hx + 110 * s * L, hy + 18 * s
    tx, ty = mx, my
    if lingua > 0.02:
        n = 12
        Lz = 230 * lingua
        pts = []
        for i in range(n + 1):
            u = i / n
            pts.append((mx + Lz * u * s * L, my + (-70 * math.sin(u * math.pi * 0.9) * lingua + 10 * u + 6 * math.sin(T * 6 + u * 4) * u) * s))
        for i in range(n):
            d.line([pts[i], pts[i + 1]], fill=O, width=int((30 - 8 * i / n) * s) + 2 * w)
        for i in range(n):
            wd = int((30 - 8 * i / n) * s)
            d.line([pts[i], pts[i + 1]], fill=LINGUA, width=wd)
            d.ellipse([pts[i][0] - wd / 2, pts[i][1] - wd / 2, pts[i][0] + wd / 2, pts[i][1] + wd / 2], fill=LINGUA)
        tx, ty = pts[-1]
        d.ellipse([tx - 15 * s, ty - 15 * s, tx + 15 * s, ty + 15 * s], fill=LINGUA, outline=O, width=max(2, int(4 * s)))
    else:
        d.line([(mx - 30 * s * L, my), (mx, my - 4 * s + mastiga * 6 * s)], fill=O, width=max(3, int(5 * s)))
    return mx, my, tx, ty


def acacia(d, x, y, s, T, espinhos=True, folhas=True):
    """Galho de acácia horizontal saindo da direita, com espinhos e tufos de folhas."""
    d.line([(x, y), (1100, y - 40 * s)], fill=O, width=int(34 * s))
    d.line([(x, y), (1100, y - 40 * s)], fill=GALHO, width=int(22 * s))
    for i in range(5):
        u = i / 5
        bx = x + (1100 - x) * u; by = y - 40 * s * u
        if espinhos:
            for k in (-1, 1):
                d.polygon([(bx + 10 * s, by), (bx + 20 * s, by), (bx + 14 * s, by + k * 48 * s)], fill=(245, 240, 225), outline=O)
        if folhas and i % 2 == 0:
            for j in range(5):
                a = j * 1.25 + T * 0.5
                fx = bx + 30 * s + math.cos(a) * 34 * s; fy = by - 30 * s + math.sin(a) * 22 * s
                d.ellipse([fx - 20 * s, fy - 12 * s, fx + 20 * s, fy + 12 * s], fill=FOLHA if j % 2 else FOLHA2, outline=O, width=max(2, int(3 * s)))


def g_lingua(d, img, t, T, label=True):
    etiqueta(d)
    chao(d)
    lg = 0.85 + 0.15 * math.sin(T * 2.5)
    mx, my, tx, ty = girafa(d, 360, 990, 0.8, T, lingua=lg)
    # régua de 50 cm embaixo da língua
    if label:
        k = pop(min(1, max(0, t - 0.2) / 0.4))
        if k > 0.05:
            d.line([(mx + 8, my + 70), (mx + 190, my + 70)], fill=(255, 255, 255), width=6)
            for xx in (mx + 8, mx + 190):
                d.line([(xx, my + 52), (xx, my + 88)], fill=(255, 255, 255), width=6)
            rotulo(d, mx + 100, my + 125, "50 CM", int(52 * k) + 1, AMARELO)
        k2 = pop(min(1, max(0, t - 0.6) / 0.5))
        if k2 > 0.05:
            rotulo(d, 640, 1240, "QUASE PRETA!", int(54 * k2) + 1, (210, 170, 255))


def c_galho(d, img, t, T):
    selo(d)
    chao(d, 1200, (180, 150, 80))
    acacia(d, 600, 700, 1.0, T)
    g = ease(min(1, max(0, t - 0.2) / 1.0))
    girafa(d, 250, 1000, 0.85, T, lingua=0.35 + 0.55 * g)
    k = pop(min(1, max(0, t - 1.2) / 0.5))
    if k > 0.05:
        rotulo(d, 820, 880, "ENTRE OS ESPINHOS", int(42 * k) + 1, (255, 255, 255))
        rotulo(d, 820, 945, "PEGA AS FOLHAS!", int(48 * k) + 1, AMARELO)


def c_sol(d, img, t, T):
    selo(d)
    sol(d, 870, 620, 100, T)
    for i in range(6):  # raios descendo
        u = (T * 0.8 + i / 6) % 1
        x = 820 - u * 250; y = 700 + u * 180
        d.line([(x, y), (x - 40, y + 30)], fill=(255, 220, 80), width=8)
    # cabeça grande de perto com a língua pra fora
    girafa(d, 120, 1420, 1.6, T, lingua=0.75, mastiga=0)
    k = pop(min(1, max(0, t - 0.6) / 0.5))
    if k > 0.05:
        rotulo(d, 790, 1010, "PROTEGE DO SOL?", int(50 * k) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 2.0) / 0.5))
    if k2 > 0.05:
        rotulo(d, 540, 1240, "LÍNGUA BRONZEADA!", int(52 * k2) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_lingua(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="50 CM!", titulo_y=400, desenho=g_lingua, fundo=(CEU1, CEU2),
         fala="Essa língua tem cinquenta centímetros, e é quase preta!"),
    dict(tipo="fato", titulo="GIRAFA", desenho=c_galho, fundo=((240, 150, 90), (80, 26, 10)),
         fala="É a girafa! Ela enrola a língua entre os espinhos e arranca as folhas."),
    dict(tipo="fato", titulo="PROTETOR?", desenho=c_sol, fundo=((110, 190, 150), (14, 50, 40)),
         fala="E a cor escura deve proteger do sol, porque ela come o dia todo. Língua bronzeada!"),
    dict(tipo="cta", titulo="50 CM!", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520,
         desenho=c_cta, fundo=(CEU1, CEU2),
         fala="Segue a Maia: parte dois às seis, ainda mais louca! Porque essa língua..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "girafa_p1.mp4"))
