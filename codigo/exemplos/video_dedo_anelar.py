"""Faz o teste: com o dedo do meio dobrado, o anelar não levanta (CIÊNCIA BIZARRA #25).
Formato v3 + ESTRATÉGIA DA SEMANA 07/12: avulso "FAZ O TESTE" (fato que a pessoa testa agora, sentada, em 5 s,
sem risco), instrução no 1º segundo, 15–20 s, opinião da MAIA, final em loop.
Fatos (anatomia da mão; Wikipedia "Extensor digitorum muscle"; PMC4461641 sobre as conexões intertendíneas;
scienceinsights.org "Why can't I move my ring finger independently?"): o indicador e o mindinho têm, além do
extensor comum dos dedos, um músculo extensor só deles (extensor do indicador e extensor do dedo mínimo); o anelar
depende só do extensor comum, e o tendão dele é ligado por faixas (conexões intertendíneas) aos tendões vizinhos,
principalmente ao do dedo do meio. Com o dedo do meio dobrado embaixo da mão, o tendão comum fica preso e o anelar
quase não consegue levantar. Curiosidade de anatomia, sem conselho de saúde; não forçar."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #25"
ROXO1 = (110, 70, 160); ROXO2 = (24, 12, 44)
MESA = (150, 100, 60); MESA2 = (110, 70, 40)
PELE = (240, 195, 160); PELE2 = (205, 150, 115)
TENDAO = (250, 245, 225)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def dedo(d, x, ybase, comp, larg, ang=0.0, cor=PELE, unha=True):
    """Dedo saindo de (x, ybase) para cima, inclinado ang (rad, positivo = para a direita)."""
    x1 = x + math.sin(ang) * comp
    y1 = ybase - math.cos(ang) * comp
    d.line([(x, ybase), (x1, y1)], fill=O, width=int(larg + 12))
    d.ellipse([x1 - larg / 2 - 6, y1 - larg / 2 - 6, x1 + larg / 2 + 6, y1 + larg / 2 + 6], fill=O)
    d.line([(x, ybase), (x1, y1)], fill=cor, width=int(larg))
    d.ellipse([x1 - larg / 2, y1 - larg / 2, x1 + larg / 2, y1 + larg / 2], fill=cor)
    if unha:
        ux, uy = x + math.sin(ang) * (comp - larg * 0.25), ybase - math.cos(ang) * (comp - larg * 0.25)
        d.ellipse([ux - larg * 0.3, uy - larg * 0.35, ux + larg * 0.3, uy + larg * 0.35], fill=(250, 220, 210), outline=O, width=3)
    return x1, y1


def mao(d, cx, cy, s, T, anelar_sobe=0.0, meio_dobrado=True, indicador=0.0, mindinho=0.0, tendoes=False):
    """Mão direita espalmada na mesa vista de cima (dedos para cima). Valores de 'sobe' em px de levantada."""
    # punho e palma
    d.rounded_rectangle([cx - 150 * s, cy + 120 * s, cx + 150 * s, cy + 420 * s], radius=int(60 * s), fill=PELE, outline=O, width=8)
    d.rounded_rectangle([cx - 210 * s, cy - 150 * s, cx + 210 * s, cy + 200 * s], radius=int(110 * s), fill=PELE, outline=O, width=8)
    # polegar
    dedo(d, cx - 190 * s, cy + 90 * s, 190 * s, 74 * s, ang=-1.05)
    larg = 70 * s
    xs = [cx - 150 * s, cx - 52 * s, cx + 48 * s, cx + 145 * s]
    comps = [250 * s, 280 * s, 260 * s, 200 * s]
    sobes = [indicador, 0, anelar_sobe, mindinho]
    pontas = []
    for i, (x, c, sb) in enumerate(zip(xs, comps, sobes)):
        if i == 1 and meio_dobrado:
            # dedo do meio dobrado embaixo da mão: só o nó aparece
            d.ellipse([x - larg / 2 - 4, cy - 190 * s, x + larg / 2 + 4, cy - 110 * s], fill=PELE2, outline=O, width=6)
            pontas.append((x, cy - 150 * s))
            continue
        ang = (-0.12, 0.0, 0.06, 0.16)[i]
        p = dedo(d, x, cy - 120 * s, c + sb * 0.25, larg, ang=ang, cor=PELE if sb < 5 else (255, 210, 175))
        if sb > 5:
            for k in (-1, 1):
                d.line([(p[0] + k * 50, p[1] - 10), (p[0] + k * 75, p[1] - 40)], fill=(255, 255, 255), width=5)
        pontas.append(p)
    if tendoes:
        # tendões no dorso da mão saindo do punho para cada dedo
        bx = [x for x in xs]
        for x in bx:
            d.line([(cx, cy + 330 * s), (x, cy - 110 * s)], fill=TENDAO, width=max(6, int(14 * s)))
        # faixas que amarram o anelar ao do meio (e ao mindinho)
        for (a, b) in ((1, 2), (2, 3)):
            ya = cy + 20 * s
            fa = (ya - (cy + 330 * s)) / ((cy - 110 * s) - (cy + 330 * s))
            xa = cx + (xs[a] - cx) * fa
            xb = cx + (xs[b] - cx) * fa
            d.line([(xa, ya - 30 * s), (xb, ya + 10 * s)], fill=(255, 120, 120), width=max(6, int(16 * s)))
            d.line([(xa, ya + 10 * s), (xb, ya - 30 * s)], fill=(255, 120, 120), width=max(6, int(16 * s)))
    return pontas


def mesa(d):
    d.rectangle([0, 1090, 1080, 1290], fill=MESA)
    for i in range(4):
        d.line([(0, 1120 + i * 50), (1080, 1120 + i * 50)], fill=MESA2, width=4)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    mesa(d)
    tenta = 6 * abs(math.sin(T * 5))
    pontas = mao(d, 560, 960, 0.75, T, anelar_sobe=tenta)
    px, py = pontas[2]
    seta(d, px + 100, py + 60, px + 100, py - 60, cor=AMARELO, w=12)
    rotulo(d, px + 165, py - 10, "?", 80, AMARELO)
    rotulo(d, pontas[1][0] - 10, pontas[1][1] + 5, "DOBRADO", 30, (255, 255, 255))
    if label:
        k = pop(min(1, max(0, t - 0.2) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1220, "LEVANTA O ANELAR", int(60 * k) + 1, AMARELO)


def c_tendao(d, img, t, T):
    selo(d)
    mao(d, 540, 900, 0.8, T, meio_dobrado=False, tendoes=True)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 850, 960, "AMARRADOS!", int(46 * k) + 1, (255, 140, 140))
        rotulo(d, 540, 1200, "TENDÃO DO ANELAR PRESO AO DO MEIO", int(40 * k) + 1, AMARELO)


def c_extra(d, img, t, T):
    sb = 60 * ease(min(1, t / 0.8))
    pontas = mao(d, 540, 900, 0.8, T, indicador=sb, mindinho=sb, anelar_sobe=0)
    for i, ok in ((0, True), (3, True), (2, False)):
        x, y = pontas[i]
        if ok:
            d.line([(x - 26, y - 90), (x - 6, y - 70), (x + 30, y - 115)], fill=(120, 240, 120), width=12)
        else:
            d.line([(x - 28, y - 110), (x + 28, y - 60)], fill=(255, 90, 90), width=12)
            d.line([(x + 28, y - 110), (x - 28, y - 60)], fill=(255, 90, 90), width=12)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1200, "INDICADOR E MINDINHO: MÚSCULO EXTRA", int(38 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="FAZ O TESTE", titulo_y=400, desenho=g_teste, fundo=(ROXO1, ROXO2),
         fala="Faz isso agora: dobra o dedo do meio embaixo da mão e levanta o anelar!"),
    dict(tipo="fato", titulo="NÃO SOBE!", desenho=c_tendao, fundo=((40, 120, 130), (8, 28, 32)),
         fala="Não sobe! O tendão do anelar é amarrado no do dedo do meio."),
    dict(tipo="fato", titulo="O MOTIVO", desenho=c_extra, fundo=((150, 80, 50), (36, 16, 8)),
         fala="Indicador e mindinho têm músculo extra; ele não. Dedo sem independência!"),
    dict(tipo="cta", titulo="FAZ O TESTE", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(ROXO1, ROXO2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Duvida? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "dedo_anelar.mp4"))
