"""Faz o teste: tenta olhar com um OLHO pra cada lado (um pra esquerda e o outro pra direita) ao mesmo tempo — não dá
(CIÊNCIA BIZARRA #83). Sozinho e sem objeto, contagem 3-2-1, sem risco.
Fatos: lei de Hering da inervação igual (Ewald Hering, 1868): nos movimentos conjugados o cérebro manda o mesmo comando
para os músculos dos dois olhos, que se movem juntos (Wikipedia "Hering's law of equal innervation"; King, "Binocular
coordination of eye movements – Hering's Law of equal innervation or uniocular control?", Eur J Neurosci 2011, PMC3111934).
A convergência (ficar vesgo, os dois pra dentro) é outro sistema e é fácil; olhar com os dois pra fora (divergir além do
paralelo) quase ninguém consegue de propósito — por isso a fala diz "quase ninguém"."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #83"
F1 = (240, 120, 80); F2 = (140, 40, 30)
PELE = (120, 80, 55); PELE2 = (95, 60, 40); CABELO = (20, 15, 15); BLUSA = (60, 180, 120)
IRIS = (70, 140, 90); ORDEM = (255, 120, 200)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def rosto(d, cx, cy, s, T, oe=0.0, od=0.0, esforco=False):
    """Rosto de frente; oe/od = posição da íris do olho esquerdo/direito da tela (-1 esquerda .. 1 direita)."""
    w = max(5, int(8 * s))
    d.rounded_rectangle([cx - 200 * s, cy + 180 * s, cx + 200 * s, cy + 400 * s], radius=int(90 * s), fill=BLUSA, outline=O, width=w)
    d.rectangle([cx - 45 * s, cy + 140 * s, cx + 45 * s, cy + 205 * s], fill=PELE)
    for k in (-1, 1):
        el(d, cx + k * 158 * s, cy + 10 * s, 24 * s, 38 * s, PELE, w)
    el(d, cx, cy, 160 * s, 185 * s, PELE, w)
    # cabelo curtinho (topete)
    d.chord([cx - 165 * s, cy - 195 * s, cx + 165 * s, cy + 30 * s], 180, 360, fill=CABELO)
    d.polygon([(cx - 40 * s, cy - 170 * s), (cx + 30 * s, cy - 240 * s), (cx + 80 * s, cy - 165 * s)], fill=CABELO)
    for k, pos in ((-1, oe), (1, od)):
        ex, ey = cx + k * 62 * s, cy - 10 * s
        el(d, ex, ey, 46 * s, 34 * s, (255, 255, 255), max(3, w - 2))
        ix = ex + pos * 22 * s
        el(d, ix, ey, 20 * s, 20 * s, IRIS, 0); el(d, ix, ey, 10 * s, 10 * s, O, 0)
        el(d, ix + 5 * s, ey - 6 * s, 4 * s, 4 * s, (255, 255, 255), 0)
        sob = 12 if esforco else 0
        d.line([(ex - 40 * s, ey - (50 + sob) * s), (ex + 40 * s, ey - (55 - k * sob * .6) * s)], fill=CABELO, width=max(6, int(10 * s)))
    el(d, cx, cy + 60 * s, 24 * s, 18 * s, PELE2, max(3, w - 3))
    if esforco:
        d.line([(cx - 40 * s, cy + 118 * s), (cx + 40 * s, cy + 112 * s)], fill=O, width=w)
    else:
        d.arc([cx - 45 * s, cy + 90 * s, cx + 45 * s, cy + 135 * s], 20, 160, fill=O, width=w)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    tenta = .5 + .5 * math.sin(T * 3)
    rosto(d, 540, 890, 1.2, T, oe=-tenta * .9 if label else -.2, od=tenta * .3 if label else .2, esforco=label)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05:
            seta(d, 360, 870, 150, 870, AMARELO, 14)
            seta(d, 720, 870, 930, 870, AMARELO, 14)
            rotulo(d, 160, 790, "ESSE PRA LÁ", int(36 * k) + 1, AMARELO)
            rotulo(d, 920, 790, "ESSE PRA CÁ", int(36 * k) + 1, AMARELO)
        k = pop(min(1, max(0, t - .8) / .5))
        if k > .05: rotulo(d, 540, 1245, "UM OLHO PRA CADA LADO!", int(52 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    p = math.sin(u * 2.4)
    rosto(d, 540, 920, 1.15, T, oe=p, od=p, esforco=True)
    k = pop(min(1, u / .4))
    if k > .05: rotulo(d, 540, 560, "VÃO SEMPRE JUNTOS!", int(56 * k) + 1, (255, 255, 255))


def cerebro(d, cx, cy, s):
    w = max(4, int(7 * s))
    for dx, dy, r in ((-60, -10, 75), (55, -15, 80), (-20, -55, 70), (0, 30, 85)):
        el(d, cx + dx * s, cy + dy * s, r * s, r * .8 * s, (255, 170, 190), w)
    for i in range(4):
        d.arc([cx - (90 - i * 30) * s, cy - 60 * s, cx - (30 - i * 30) * s, cy + 20 * s], 200, 340, fill=(200, 100, 130), width=max(3, w - 3))


def c_ordem(d, img, t, T):
    selo(d)
    if t < 3.4:
        cerebro(d, 540, 640, 1.0)
        p = math.sin(T * 2.4)
        rosto(d, 540, 1010, .85, T, oe=p, od=p)
        k = pop(min(1, max(0, t - .3) / .4))
        if k > .05:
            for x1 in (488, 592):
                u = (T * 1.5) % 1
                seta(d, 540 + (x1 - 540) * .3, 720, x1, 930, ORDEM, 12)
                el(d, 540 + (x1 - 540) * u, 720 + 210 * u, 12, 12, ORDEM, 4)
            rotulo(d, 860, 640, "MESMA ORDEM", int(46 * k) + 1, ORDEM)
            rotulo(d, 860, 695, "PROS DOIS", int(46 * k) + 1, ORDEM)
        k = pop(min(1, max(0, t - 1.6) / .4))
        if k > .05: rotulo(d, 220, 640, "HERING · 1868", int(40 * k) + 1, (255, 255, 255))
        return
    u = t - 3.4
    rosto(d, 290, 920, .7, T, oe=.9, od=-.9)
    rosto(d, 790, 920, .7, T, oe=-.6 * abs(math.sin(T * 5)), od=.6 * abs(math.sin(T * 5)), esforco=True)
    k = pop(min(1, u / .4))
    if k > .05:
        rotulo(d, 290, 600, "PRA DENTRO:", int(44 * k) + 1, (255, 255, 255))
        rotulo(d, 290, 655, "DÁ!", int(60 * k) + 1, (120, 255, 140))
    k = pop(min(1, max(0, u - 1.2) / .4))
    if k > .05:
        rotulo(d, 790, 600, "PRA FORA:", int(44 * k) + 1, (255, 255, 255))
        rotulo(d, 790, 655, "QUASE NINGUÉM!", int(44 * k) + 1, (255, 110, 110))
    k = pop(min(1, max(0, u - 2.4) / .4))
    if k > .05: rotulo(d, 540, 1245, "OLHOS GÊMEOS!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="2 LADOS?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: tenta olhar com um olho pra cada lado, ao mesmo tempo!"),
    dict(tipo="fato", titulo="CONSEGUIU?", desenho=c_contagem, fundo=((200, 230, 255), (40, 90, 180)),
         fala="Três, dois, um... não dá, né? Os dois olhos vão sempre juntos, pro mesmo lado!"),
    dict(tipo="fato", titulo="A ORDEM", desenho=c_ordem, fundo=((255, 240, 170), (190, 140, 20)),
         fala="O cérebro manda a mesma ordem pros dois olhos ao mesmo tempo. Ficar vesgo, pra dentro, até dá. Pra fora, quase ninguém consegue. Olhos gêmeos!"),
    dict(tipo="cta", titulo="2 LADOS?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Duvida? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "olhos_lados.mp4"))
