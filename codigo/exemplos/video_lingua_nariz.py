"""Você TEM? Encostar a ponta da língua na ponta do nariz (CIÊNCIA BIZARRA #61). Gancho "VOCÊ TEM?" da estratégia de 21/12:
sozinho, sem objeto, contagem 3-2-1, sem risco. Fatos: cerca de 10% das pessoas conseguem encostar a língua na ponta do nariz
(Wikipedia "Gorlin sign", que cita ~10% na população em geral; Grunge "Rare Things You Probably Can't Do With Your Body");
a língua é formada por oito músculos que trabalham juntos — quatro internos, que mudam a forma, e quatro externos, que mudam a
posição (Cleveland Clinic "Tongue"). O vídeo não traz conselho de saúde nem fala de doenças."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #61"
F1 = (255, 150, 170); F2 = (150, 30, 80)
PELES = [(240, 195, 160), (195, 140, 100), (130, 85, 60), (225, 175, 140), (170, 115, 80)]
CABS = [(70, 45, 30), (30, 25, 25), (20, 20, 20), (200, 140, 60), (90, 50, 30)]
LING = (235, 95, 120); LING2 = (190, 60, 90)
MUS = [(255, 170, 60), (120, 220, 255), (150, 255, 150), (255, 230, 90)]


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def rosto(d, cx, cy, s, T, sobe=0.0, i=0, olhos_cima=False):
    """Rosto de frente com a língua pra fora; sobe 0..1 = quanto a língua sobe em direção ao nariz (1 = encosta)."""
    w = max(5, int(8 * s)); pele = PELES[i % 5]; cab = CABS[i % 5]
    for sx in (-1, 1): el(d, cx + sx * 138 * s, cy + 10 * s, 26 * s, 42 * s, pele, w)
    el(d, cx, cy, 132 * s, 152 * s, pele, w)
    d.chord([cx - 134 * s, cy - 154 * s, cx + 134 * s, cy - 20 * s], 180, 360, fill=cab, outline=O, width=w)
    for sx in (-1, 1):
        ex, ey = cx + sx * 50 * s, cy - 4 * s
        el(d, ex, ey, 22 * s, 24 * s, (255, 255, 255), max(3, w - 3))
        dy = -10 * s if (olhos_cima or sobe > .3) else 2 * s
        el(d, ex - sx * 6 * s, ey + dy, 10 * s, 11 * s, O, 0)
    nx, ny = cx, cy + 34 * s
    el(d, nx, ny, 28 * s, 22 * s, pele, max(3, w - 3))
    # boca aberta e língua (desenhada por cima, pra encostar na ponta do nariz)
    by = cy + 112 * s
    el(d, cx, by, 48 * s, 26 * s, (120, 30, 50), w)
    p = ease(max(0, min(1, sobe)))
    tip = by + 75 * s - (by + 75 * s - (ny + 6 * s)) * p
    box = [cx - 32 * s, by - 8 * s, cx + 32 * s, tip] if tip > by else [cx - 32 * s, tip, cx + 32 * s, by + 18 * s]
    d.rounded_rectangle(box, radius=int(30 * s), fill=LING, outline=O, width=w)
    d.line([(cx, min(tip, by) + 22 * s), (cx, max(tip, by) - 12 * s)], fill=LING2, width=max(3, w - 3))


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    sobe = .5 + .5 * math.sin(T * 2.0) if label else 1.0
    rosto(d, 540, 870, 1.6, T, sobe=max(0, sobe))
    if label:
        seta(d, 820, 1050, 640, 960, AMARELO, 14)
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1238, "LÍNGUA NO NARIZ!", int(60 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    # 10 rostinhos: só 1 encosta
    for j in range(10):
        x = 160 + (j % 5) * 190; y = 690 + (j // 5) * 330
        rosto(d, x, y, .52, T + j * .5, sobe=1.0 if j == 7 else .45 + .1 * math.sin(T * 3 + j), i=j)
    k = pop(min(1, u / .4))
    if k > .05:
        d.rounded_rectangle([540 - 95, 1020 - 120, 540 + 95, 1020 + 120], radius=26, outline=AMARELO, width=int(12 * k) + 1)
    k = pop(min(1, max(0, u - .6) / .4))
    if k > .05: rotulo(d, 540, 1238, "SÓ 1 EM CADA 10!", int(60 * k) + 1, AMARELO)


def lingua_grande(d, cx, cy, T, acende):
    """Língua vista de cima, com os 8 músculos em faixas coloridas que acendem uma a uma."""
    d.rounded_rectangle([cx - 210, cy - 300, cx + 210, cy + 260], radius=200, fill=LING, outline=O, width=9)
    d.line([(cx, cy - 250), (cx, cy + 200)], fill=LING2, width=8)
    for k in range(8):
        lado = -1 if k % 2 == 0 else 1
        y = cy - 210 + (k // 2) * 115
        on = k < acende
        cor = MUS[k // 2] if on else (215, 80, 105)
        x0 = cx + lado * 30; x1 = cx + lado * 170
        d.rounded_rectangle([min(x0, x1), y, max(x0, x1), y + 60], radius=28, fill=cor, outline=O, width=5)


def c_musculos(d, img, t, T):
    selo(d)
    acende = min(8, int(t / .35) + 1)
    lingua_grande(d, 540, 935, T, acende)
    rotulo(d, 540, 560, f"{acende}", 90, AMARELO, traduzir=False)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05: rotulo(d, 540, 650, "MÚSCULOS", int(52 * k) + 1, (255, 230, 240))
    k = pop(min(1, max(0, t - 2.4) / .4))
    if k > .05: rotulo(d, 540, 1238, "TIME DE MÚSCULOS!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ALCANÇA?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Você consegue encostar a língua na ponta do nariz? Tenta agora!"),
    dict(tipo="fato", titulo="ENCOSTOU?", desenho=c_contagem, fundo=((120, 210, 255), (20, 70, 160)),
         fala="Três, dois, um... encostou? Só uma em cada dez pessoas consegue!"),
    dict(tipo="fato", titulo="8 MÚSCULOS", desenho=c_musculos, fundo=((255, 210, 110), (190, 100, 20)),
         fala="E a língua nem é um músculo só: são oito, trabalhando em time!"),
    dict(tipo="cta", titulo="ALCANÇA?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! E aí..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "lingua_nariz.mp4"))
