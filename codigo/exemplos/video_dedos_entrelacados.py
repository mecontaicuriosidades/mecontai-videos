"""Faz o teste: entrelaça os DEDOS e depois troca, com o OUTRO polegar por cima — fica estranho (CIÊNCIA BIZARRA #85).
Teste de MÃOS, sozinho e sem objeto, contagem 3-2-1, sem risco.
Fatos: cada pessoa tem um jeito preferido de entrelaçar as mãos; cerca de 55% põem o polegar ESQUERDO por cima, 44% o
direito e ~1% tanto faz (Reiss 1999, via Wikipedia "Hand clasping"); quem tenta o jeito contrário sente que algo está
"fora do normal", e o jeito preferido costuma ficar o mesmo a vida toda (Wikipedia "Hand clasping"). A genética simples
ensinada na escola NÃO se sustenta (John H. McDonald, Univ. of Delaware, "Myths of Human Genetics: hand clasping") —
o vídeo não fala de genética. Diferente da língua enrolada (13/12) e das mãos cruzadas (21/12)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #85"
F1 = (240, 90, 140); F2 = (110, 20, 70)
PELE = (240, 185, 140); PELE2 = (200, 140, 100)
MANGA_E = (40, 170, 230); MANGA_D = (250, 170, 40)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def dedo(d, p0, p1, larg, cor=PELE):
    d.line([p0, p1], fill=O, width=int(larg + 12))
    for x, y in (p0, p1):
        r = (larg + 12) / 2
        d.ellipse([x - r, y - r, x + r, y + r], fill=O)
    d.line([p0, p1], fill=cor, width=int(larg))
    for x, y in (p0, p1):
        r = larg / 2
        d.ellipse([x - r, y - r, x + r, y + r], fill=cor)


def maos(d, cx, cy, s, T, esquerdo_cima=True, treme=0.0):
    """Mãos entrelaçadas vistas de frente (dedos pra cima). Manga AZUL = mão esquerda (lado esquerdo da tela),
    manga LARANJA = mão direita. esquerdo_cima escolhe qual polegar fica por cima. Devolve (x, y) do polegar de cima."""
    w = max(4, int(7 * s))
    tx = 10 * s * math.sin(T * 30) * treme
    X = lambda x: cx + x * s + tx
    Y = lambda y: cy + y * s
    # antebraços com manga
    for k, cor in ((-1, MANGA_E), (1, MANGA_D)):
        d.polygon([(X(k * 60), Y(120)), (X(k * 230), Y(430)), (X(k * 90), Y(470)), (X(k * 5), Y(170))], fill=PELE, outline=O)
        d.polygon([(X(k * 150), Y(290)), (X(k * 260), Y(470)), (X(k * 70), Y(520)), (X(k * 40), Y(330))], fill=cor, outline=O)
    # palmas
    el(d, X(-70), Y(60), 105 * s, 120 * s, PELE, w)
    el(d, X(70), Y(60), 105 * s, 120 * s, PELE, w)
    # dedos alternados (8): um de cada mão, dobrados por cima do dorso da outra
    xs = [-150, -105, -60, -15, 30, 75, 120, 165]
    for i, x in enumerate(xs):
        dono_esq = (i % 2 == 0)
        cor = PELE if dono_esq else PELE2
        dedo(d, (X(x - 20), Y(-40)), (X(x + (25 if dono_esq else -25)), Y(-120 + 10 * math.sin(T * 3 + i))), 40 * s, cor)
    # polegares cruzados na frente
    pd = [(X(55), Y(110)), (X(-35), Y(-20))]
    pe = [(X(-55), Y(110)), (X(35), Y(-20))]
    baixo, cima = (pd, pe) if esquerdo_cima else (pe, pd)
    dedo(d, baixo[0], baixo[1], 50 * s, PELE2 if esquerdo_cima else PELE)
    dedo(d, cima[0], cima[1], 54 * s, PELE if esquerdo_cima else PELE2)
    return cima[1]


def setas_troca(d, cx, cy, T):
    a = T * 3
    for k in (-1, 1):
        x0, y0 = cx + k * 120, cy
        seta(d, x0, y0 - 40 * k, x0, y0 + 40 * k, AMARELO, 10)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    troca = label and (int(T / 1.2) % 2 == 1)
    px, py = maos(d, 540, 900, 1.25, T, esquerdo_cima=not troca)
    if label:
        k = pop(min(1, max(0, t - .4) / .5))
        if k > .05:
            seta(d, 290, 650, px - 30, py - 20, AMARELO, 12)
            rotulo(d, 300, 600, "QUAL POR CIMA?", int(44 * k) + 1, AMARELO)
        k = pop(min(1, max(0, t - 1.0) / .5))
        if k > .05: rotulo(d, 540, 1245, "AGORA TROCA O POLEGAR!", int(48 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    maos(d, 540, 920, 1.2, T, esquerdo_cima=False, treme=.6 if u < 2.5 else 0)
    k = pop(min(1, max(0, u - .3) / .4))
    if k > .05: rotulo(d, 540, 560, "ESTRANHO, NÉ?", int(60 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, u - 1.6) / .4))
    if k > .05:
        rotulo(d, 860, 700, "?!", int(90 * k) + 1, AMARELO, traduzir=False)
        rotulo(d, 540, 1245, "PARECE MÃO DE OUTRA PESSOA!", int(44 * k) + 1, AMARELO)


def barra(d, x, y, w, h, frac, cor, txt, k):
    d.rounded_rectangle([x, y, x + w, y + h], radius=20, fill=(255, 255, 255), outline=O, width=6)
    d.rounded_rectangle([x, y, x + max(40, w * frac * k), y + h], radius=20, fill=cor, outline=O, width=6)
    rotulo(d, x + w / 2, y + h / 2, txt, 46, (255, 255, 255))


def c_habito(d, img, t, T):
    selo(d)
    k = ease(min(1, max(0, t - .5) / 1.2))
    maos(d, 540, 760, .8, T, esquerdo_cima=True)
    k1 = pop(min(1, max(0, t - .2) / .4))
    if k1 > .05: rotulo(d, 540, 520, "O SEU JEITO", int(60 * k1) + 1, (255, 255, 255))
    barra(d, 140, 1010, 800, 90, .55, MANGA_E, "ESQUERDO EM CIMA: ~55%", k)
    barra(d, 140, 1120, 800, 90, .44, MANGA_D, "DIREITO EM CIMA: ~44%", k)
    k3 = pop(min(1, max(0, t - 3.6) / .4))
    if k3 > .05: rotulo(d, 540, 1250, "MANIA PRA VIDA TODA!", int(50 * k3) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ENTRELAÇA!", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: entrelaça os dedos. Agora troca: o outro polegar por cima!"),
    dict(tipo="fato", titulo="TROCOU?", desenho=c_contagem, fundo=((210, 250, 230), (40, 150, 110)),
         fala="Três, dois, um... ficou estranho, né? Parece que a mão é de outra pessoa!"),
    dict(tipo="fato", titulo="O HÁBITO", desenho=c_habito, fundo=((255, 240, 190), (210, 140, 30)),
         fala="Pouco mais da metade das pessoas põe o polegar esquerdo por cima. E o seu jeito costuma ser o mesmo a vida toda! Mania de fábrica!"),
    dict(tipo="cta", titulo="ENTRELAÇA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não ficou estranho? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "dedos_entrelacados.mp4"))
