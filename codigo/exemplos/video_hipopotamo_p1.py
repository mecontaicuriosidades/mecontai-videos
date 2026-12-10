"""Hipopótamo, Parte 1 (BICHOS INSANOS #25). Formato v3 + ESTRATÉGIA DA SEMANA 07/12 (15–20 s, 1º quadro legível com
objeto concreto — o hipopótamo com gotas vermelhas na pele —, selo visual sem fala, opinião da MAIA). Convite sem a
palavra proibida.
Fatos (Saikawa et al., "The red sweat of the hippopotamus", Nature 429:363, 2004; Nature News 27/05/2004 "Hippo sweat
contains natural sunscreen"; Science News "Red Sweat: Hippo skin oozes antibiotic sunscreen"; Wikipedia
"Hipposudoric acid"): a pele do hipopótamo solta um líquido que fica vermelho e depois alaranjado (o "suor de sangue"),
mas não é sangue nem suor de verdade; tem dois pigmentos, um vermelho (ácido hipossudórico) e um laranja
(norhipossudórico), que absorvem a luz ultravioleta (protetor solar) e o vermelho ainda freia bactérias.
Os desenhos hipopotamo/selo/SERIE e as cores são importados pela P2."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, sol, O
import idioma

SERIE = "BICHOS INSANOS #25"
SAV1 = (245, 175, 80); SAV2 = (90, 40, 10)
PELE = (150, 125, 140); PELE2 = (115, 92, 108); BARRIGA = (215, 160, 165); BOCA = (200, 90, 110)
VERM = (220, 40, 40); LARANJA = (250, 140, 30); CAPIM = (170, 140, 50)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def gotas(d, cx, cy, s, T, n=12, prog=1.0, larg=230, alt=90):
    """Gotinhas vermelhas/laranja escorrendo na pele."""
    for i in range(int(n * prog)):
        a = i * 2.39
        rr = 0.25 + 0.75 * ((i * 41) % 100) / 100
        x = cx + math.cos(a) * larg * s * rr
        y = cy + math.sin(a) * alt * s * rr + ((T * 25 + i * 13) % 30) * s
        k = (12 + (i % 3) * 4) * s
        cor = VERM if i % 3 else LARANJA
        d.polygon([(x, y - k * 1.6), (x - k, y), (x + k, y)], fill=cor)
        d.ellipse([x - k, y - k, x + k, y + k], fill=cor, outline=O, width=max(2, int(3 * s)))


def hipopotamo(d, cx, cy, s, T, lado=1, boca=0.0, olho_fechado=False, pernas=True, anda=0.0, cor=PELE, cor2=PELE2):
    """Hipopótamo de perfil, cabeça para o lado 'lado' (1 = direita). (cx, cy) = centro do corpo."""
    w = max(3, int(7 * s))
    L = lado
    # pernas curtas e grossas
    if pernas:
        for i, px in enumerate((-150, -70, 90, 165)):
            sw = anda * math.sin(T * 4 + i * math.pi / 2) * 18 * s
            x = cx + px * s * L + sw
            d.rounded_rectangle([x - 36 * s, cy + 60 * s, x + 36 * s, cy + 190 * s], radius=int(18 * s), fill=cor2, outline=O, width=w)
            for k in (-1, 0, 1):
                d.ellipse([x + k * 20 * s - 9 * s, cy + 175 * s, x + k * 20 * s + 9 * s, cy + 192 * s], fill=(90, 70, 80))
    # rabinho
    tx = cx - 245 * s * L
    d.line([(tx, cy - 20 * s), (tx - 30 * s * L, cy + 20 * s)], fill=O, width=int(16 * s))
    # corpo (barril)
    d.ellipse([cx - 250 * s, cy - 140 * s, cx + 250 * s, cy + 150 * s], fill=cor, outline=O, width=w)
    d.chord([cx - 220 * s, cy - 20 * s, cx + 220 * s, cy + 150 * s], 20, 160, fill=BARRIGA)
    # cabeça
    hx = cx + 270 * s * L
    hy = cy - 40 * s
    # pescoço
    d.ellipse([hx - 110 * s, hy - 100 * s, hx + 110 * s, hy + 110 * s], fill=cor, outline=O, width=w)
    # focinho grande (mandíbula de baixo abre)
    fx = hx + 120 * s * L
    ab = boca * 70 * s
    d.rounded_rectangle([min(fx - 70 * s * L, fx + 90 * s * L), hy + 20 * s + ab * 0.3, max(fx - 70 * s * L, fx + 90 * s * L), hy + 110 * s + ab],
                        radius=int(40 * s), fill=cor2, outline=O, width=w)
    if boca > 0.05:
        d.rounded_rectangle([min(fx - 50 * s * L, fx + 80 * s * L), hy + 40 * s, max(fx - 50 * s * L, fx + 80 * s * L), hy + 60 * s + ab],
                            radius=int(20 * s), fill=BOCA, outline=O, width=max(2, int(4 * s)))
        for k in (0, 1):
            dx = fx + (60 - k * 90) * s * L
            d.polygon([(dx - 10 * s, hy + 60 * s + ab), (dx + 10 * s, hy + 60 * s + ab), (dx, hy + 25 * s + ab * 0.4)], fill=(250, 245, 230), outline=O)
    d.rounded_rectangle([min(fx - 80 * s * L, fx + 100 * s * L), hy - 60 * s, max(fx - 80 * s * L, fx + 100 * s * L), hy + 60 * s],
                        radius=int(55 * s), fill=cor, outline=O, width=w)
    # narinas no topo do focinho
    for k in (0, 1):
        nx = fx + (50 + k * 30) * s * L
        d.ellipse([nx - 10 * s, hy - 52 * s, nx + 10 * s, hy - 38 * s], fill=(60, 40, 50))
    # olhos no alto da cabeça
    ex, ey = hx + 25 * s * L, hy - 95 * s
    d.ellipse([ex - 32 * s, ey - 30 * s, ex + 32 * s, ey + 26 * s], fill=cor, outline=O, width=w)
    if olho_fechado:
        d.arc([ex - 18 * s, ey - 12 * s, ex + 18 * s, ey + 12 * s], 10, 170, fill=O, width=max(3, int(5 * s)))
    else:
        d.ellipse([ex - 16 * s, ey - 16 * s, ex + 16 * s, ey + 16 * s], fill=(255, 255, 255), outline=O, width=max(2, int(3 * s)))
        d.ellipse([ex - 8 * s + 4 * s * L, ey - 8 * s, ex + 8 * s + 4 * s * L, ey + 8 * s], fill=(20, 14, 10))
    # orelhinhas
    ox = hx - 40 * s * L
    d.ellipse([ox - 18 * s, hy - 140 * s, ox + 18 * s, hy - 100 * s], fill=cor2, outline=O, width=max(2, int(4 * s)))
    return hx, hy


def chao(d, y=1180):
    d.rectangle([0, y, 1080, 1300], fill=CAPIM, outline=O, width=6)
    for i in range(14):
        x = 30 + i * 78
        d.line([(x, y), (x - 12, y - 34)], fill=(120, 100, 30), width=6)
        d.line([(x + 10, y), (x + 20, y - 28)], fill=(120, 100, 30), width=6)


def g_suor(d, img, t, T, label=True):
    etiqueta(d)
    sol(d, 910, 640, 62, T, rosto=False)
    chao(d)
    hipopotamo(d, 430, 900, 1.05, T, boca=0.0)
    gotas(d, 430, 860, 1.05, T, n=16)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1235, "PARECE SANGUE?!", int(62 * k) + 1, AMARELO)


def c_pigmentos(d, img, t, T):
    selo(d)
    # dois gotões: vermelho e laranja
    for i, (x, cor, txt) in enumerate(((330, VERM, "VERMELHO"), (750, LARANJA, "LARANJA"))):
        k = pop(min(1, max(0, t - 0.2 - i * 0.5) / 0.5))
        if k < 0.05:
            continue
        r = 150 * k
        y = 760 + 8 * math.sin(T * 2 + i)
        d.polygon([(x, y - r * 1.9), (x - r * 0.95, y - r * 0.2), (x + r * 0.95, y - r * 0.2)], fill=cor, outline=O)
        d.ellipse([x - r, y - r, x + r, y + r], fill=cor, outline=O, width=7)
        d.ellipse([x - r * 0.5, y - r * 0.55, x - r * 0.15, y - r * 0.2], fill=(255, 230, 210))
        rotulo(d, x, y + 220, txt, 52, cor if i else (255, 120, 110))
    k = pop(min(1, max(0, t - 1.2) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1150, "NÃO É SANGUE", int(66 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1235, "NEM SUOR DE VERDADE", int(46 * k) + 1, AMARELO)


def c_protetor(d, img, t, T):
    selo(d)
    sol(d, 180, 560, 80, T, rosto=True)
    # cabeça grande do hipopótamo à direita, gotas e escudo
    hipopotamo(d, 430, 980, 0.95, T, pernas=False)
    gotas(d, 430, 950, 0.95, T, n=14)
    g = ease(min(1, t / 1.0))
    # raios do sol batendo no escudo
    for k in range(3):
        y0 = 600 + k * 60
        x1 = 260 + 280 * g
        d.line([(250, y0), (x1, y0 + 120)], fill=(255, 220, 60), width=10)
    if t > 0.9:
        sx, sy = 600, 730
        d.polygon([(sx - 90, sy - 90), (sx + 90, sy - 90), (sx + 90, sy + 10), (sx, sy + 110), (sx - 90, sy + 10)],
                  fill=(60, 180, 230), outline=O)
        d.line([(sx - 40, sy), (sx - 5, sy + 40), (sx + 50, sy - 40)], fill=(255, 255, 255), width=14)
        rotulo(d, 860, 700, "PROTETOR", 44, (140, 230, 255))
        rotulo(d, 860, 750, "SOLAR", 44, (140, 230, 255))
    k = pop(min(1, max(0, t - 1.8) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1150, "+ FREIA BACTÉRIAS", int(52 * k) + 1, (170, 240, 120))
        rotulo(d, 540, 1235, "PROTETOR DE FÁBRICA!", int(46 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_suor(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="VERMELHO!", titulo_y=400, desenho=g_suor, fundo=(SAV1, SAV2),
         fala="Esse bicho sua vermelho, parece sangue!"),
    dict(tipo="fato", titulo="HIPOPÓTAMO", desenho=c_pigmentos, fundo=((120, 90, 170), (26, 14, 50)),
         fala="É o hipopótamo. Mas não é sangue: é um líquido com pigmento vermelho e laranja!"),
    dict(tipo="fato", titulo="O SEGREDO", desenho=c_protetor, fundo=((80, 160, 200), (10, 34, 60)),
         fala="Ele funciona como protetor solar e ainda freia bactérias. Protetor de fábrica!"),
    dict(tipo="cta", titulo="VERMELHO!", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520,
         desenho=c_cta, fundo=(SAV1, SAV2),
         fala="Segue a Maia: parte dois às seis, ainda mais louca! Porque esse bicho..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "hipopotamo_p1.mp4"))
