"""Faz o teste: abre a mão e estica o POLEGAR pra trás — aparece um buraquinho na base do polegar, perto do pulso
(tabaqueira anatômica) (CIÊNCIA BIZARRA #84). VAGA OUTLIER (estratégia de 28/12): família MÚSCULO E TENDÃO DO PULSO
(como o tendão do pulso, 3.111 views), com um teste NOVO. Sozinho e sem objeto, contagem 3-2-1, sem risco.
Fatos: a "tabaqueira anatômica" é a depressão triangular no lado do polegar do dorso do punho, que aparece com o polegar
estendido; fica entre os tendões do extensor longo do polegar (de um lado) e do extensor curto + abdutor longo do polegar
(do outro). O nome vem do costume antigo de colocar tabaco em pó (rapé) ali para cheirar (Wikipedia "Anatomical
snuffbox"; NCBI StatPearls NBK482228 "Anatomy, Shoulder and Upper Limb, Hand Anatomical Snuff Box"; Kenhub;
TeachMeAnatomy). Diferente do vídeo do tendão do palmar longo (11/12), que é na parte de dentro do pulso."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #84"
F1 = (70, 90, 200); F2 = (20, 25, 90)
PELE = (225, 165, 120); PELE2 = (175, 115, 80); BURACO = (130, 80, 55); MANGA = (230, 80, 90)
TEND = (255, 235, 190); CAIXA = (200, 160, 60)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def membro(d, pts, larg, cor):
    d.line(pts, fill=O, width=int(larg + 12), joint="curve")
    d.line(pts, fill=cor, width=int(larg), joint="curve")
    for x, y in (pts[0], pts[-1]):
        el(d, x, y, larg / 2, larg / 2, cor, 0)


def mao_dorso(d, cx, cy, s, T, estica=0.0, buraco=0.0, tendoes=0.0):
    """Mão direita vista pelas costas, dedos pra cima, polegar do lado ESQUERDO da tela.
    (cx, cy) = centro das costas da mão. estica (0..1) abre o polegar pra trás; buraco (0..1) mostra a tabaqueira.
    Devolve (x, y) do buraquinho."""
    w = max(4, int(7 * s))
    X = lambda x: cx + x * s
    Y = lambda y: cy + y * s
    # antebraço com manga
    d.rounded_rectangle([X(-95), Y(110), X(105), Y(480)], radius=int(40 * s), fill=PELE, outline=O, width=w)
    d.rounded_rectangle([X(-115), Y(330), X(125), Y(520)], radius=int(30 * s), fill=MANGA, outline=O, width=w)
    # dedos
    for i, (fx, h) in enumerate(((-75, 205), (-25, 235), (25, 225), (72, 180))):
        mexe = 4 * math.sin(T * 3 + i) * s
        membro(d, [(X(fx), Y(-60)), (X(fx * 1.05), Y(-60 - h) + mexe)], 44 * s, PELE)
        el(d, X(fx * 1.05), Y(-60 - h + 28) + mexe, 13 * s, 16 * s, (255, 220, 210), max(2, w - 4))
    # costas da mão
    d.rounded_rectangle([X(-105), Y(-95), X(110), Y(150)], radius=int(60 * s), fill=PELE, outline=O, width=w)
    for fx in (-70, -22, 26, 72):
        d.line([(X(fx), Y(-40)), (X(fx * .6), Y(90))], fill=PELE2, width=max(3, w - 3))
    # polegar: base no canto inferior esquerdo, abre pra fora/trás
    ang = math.radians(115 + 40 * estica)
    bx, by = X(-95), Y(95)
    jx, jy = bx + math.cos(ang) * 120 * s, by - math.sin(ang) * 120 * s
    tx, ty = jx + math.cos(ang + .15) * 105 * s, jy - math.sin(ang + .15) * 105 * s
    membro(d, [(bx, by), (jx, jy), (tx, ty)], 66 * s, PELE)
    el(d, tx - math.cos(ang) * 20 * s, ty + math.sin(ang) * 20 * s, 14 * s, 16 * s, (255, 220, 210), max(2, w - 4))
    # tabaqueira: entre dois tendões, do polegar até o punho
    hx, hy = X(-100), Y(150)
    if buraco > .02 or tendoes > .02:
        k = max(buraco, tendoes)
        t1 = [(jx + 15 * s, jy + 10 * s), (X(-70), Y(200))]
        t2 = [(jx - 15 * s, jy + 5 * s), (X(-125), Y(185))]
        el(d, hx, hy, 34 * s * k, 52 * s * k, BURACO, 0)
        for tt in (t1, t2):
            d.line(tt, fill=TEND if tendoes > .02 else PELE2, width=max(5, int(12 * s)))
    return hx, hy


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    e = .5 + .5 * math.sin(T * 2.5) if label else 1.0
    bx, by = mao_dorso(d, 590, 900, 1.05, T, estica=e, buraco=e if label else 1.0)
    if label:
        k = pop(min(1, max(0, t - .5) / .5))
        if k > .05:
            seta(d, 200, 1080, bx - 35, by + 15, AMARELO, 12)
            rotulo(d, 190, 1130, "OLHA AQUI!", int(50 * k) + 1, AMARELO)
        k = pop(min(1, max(0, t - .9) / .5))
        if k > .05: rotulo(d, 540, 1245, "ESTICA O POLEGAR PRA TRÁS!", int(48 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    e = ease(min(1, u / .6))
    tend = ease(min(1, max(0, u - 2.4) / .4))
    bx, by = mao_dorso(d, 600, 900, 1.05, T, estica=e, buraco=e, tendoes=tend)
    r = (50 + 8 * math.sin(T * 6))
    if u > .7: d.ellipse([bx - r, by - r, bx + r, by + r], outline=AMARELO, width=8)
    k = pop(min(1, max(0, u - .6) / .4))
    if k > .05: rotulo(d, 540, 560, "UM BURAQUINHO!", int(58 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, u - 2.4) / .4))
    if k > .05:
        rotulo(d, 250, 1170, "ENTRE 2 TENDÕES", int(42 * k) + 1, TEND)


def caixinha(d, cx, cy, s, T, aberta=0.0):
    w = max(4, int(7 * s))
    d.rounded_rectangle([cx - 110 * s, cy - 50 * s, cx + 110 * s, cy + 60 * s], radius=int(18 * s), fill=CAIXA, outline=O, width=w)
    d.line([(cx - 90 * s, cy + 5 * s), (cx + 90 * s, cy + 5 * s)], fill=(160, 120, 40), width=max(3, w - 3))
    a = math.radians(70 * aberta)
    x0, y0 = cx - 110 * s, cy - 50 * s
    x1, y1 = x0 + math.cos(a) * 220 * s, y0 - math.sin(a) * 220 * s
    d.line([(x0, y0), (x1, y1)], fill=O, width=int(30 * s)); d.line([(x0, y0), (x1, y1)], fill=(230, 190, 80), width=int(18 * s))


def c_nome(d, img, t, T):
    selo(d)
    bx, by = mao_dorso(d, 680, 930, .95, T, estica=1.0, buraco=1.0)
    caixinha(d, 250, 760, .8, T, aberta=.5 + .5 * math.sin(T * 2))
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05:
        rotulo(d, 540, 540, "TABAQUEIRA", int(60 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 610, "ANATÔMICA", int(60 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 2.4) / .4))
    if k > .05:
        seta(d, 330, 880, bx - 30, by, AMARELO, 12)
        rotulo(d, 250, 960, "POTINHO", int(46 * k) + 1, AMARELO)
        rotulo(d, 250, 1015, "ANTIGO", int(46 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 4.8) / .4))
    if k > .05: rotulo(d, 540, 1245, "PORTA-TRECO DE FÁBRICA!", int(50 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="BURACO?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: abre a mão e estica o polegar pra trás. Olha o pulso!"),
    dict(tipo="fato", titulo="APARECEU?", desenho=c_contagem, fundo=((255, 230, 150), (200, 120, 20)),
         fala="Três, dois, um... apareceu um buraquinho do lado do pulso? Ele fica entre dois tendões do polegar!"),
    dict(tipo="fato", titulo="O NOME", desenho=c_nome, fundo=((210, 245, 220), (40, 140, 90)),
         fala="O nome dele é tabaqueira anatômica: antigamente, tinha gente que usava esse buraquinho como potinho de tabaco em pó! Porta-treco de fábrica!"),
    dict(tipo="cta", titulo="BURACO?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não apareceu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "tabaqueira.mp4"))
