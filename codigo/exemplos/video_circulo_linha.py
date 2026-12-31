"""Faz o teste: desenha um CÍRCULO no ar com uma MÃO e uma LINHA reta com a outra, ao mesmo tempo — a linha entorta
(CIÊNCIA BIZARRA #90). VAGA OUTLIER (estratégia de 28/12): família PÉ OU MÃO QUE DESOBEDECE (como o pé que desenha
o 6, 1.976 views), com um teste NOVO. Sozinho e sem objeto, contagem 3-2-1, sem risco.
Fatos: nos movimentos com as duas mãos ao mesmo tempo, a trajetória de uma mão "contamina" a da outra (acoplamento
espacial bimanual; Franz, Zelaznik & McCabe, Journal of Motor Behavior 1991: círculo com uma mão e linha com a outra);
em pacientes com o corpo caloso cortado (calosotomia), essa interferência espacial praticamente some (Franz, Eliassen,
Ivry & Gazzaniga, Psychological Science 1996, "Dissociation of spatial and temporal coupling in the bimanual
movements of callosotomy patients")."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #90"
F1 = (40, 110, 200); F2 = (10, 30, 80)
PELE = (200, 140, 100); PELE2 = (165, 110, 80); CAB = (30, 25, 25); BLUSA = (250, 120, 160)
TRACO_C = (120, 255, 180); TRACO_L = (255, 200, 60); CEREBRO = (255, 170, 190); CEREBRO2 = (220, 120, 150)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def trilha_circulo(cx, cy, r, T, n=40):
    return [(cx + math.cos(T * 3 - i * .12) * r, cy + math.sin(T * 3 - i * .12) * r) for i in range(n)]


def trilha_linha(cx, cy, h, T, torto=0.0, n=40):
    """Linha vertical sobe e desce; torto (0..1) a transforma num oval (contaminada pelo círculo)."""
    return [(cx + math.cos(T * 3 - i * .12) * h * .55 * torto, cy + math.sin(T * 3 - i * .12) * h) for i in range(n)]


def desenha_trilha(d, pts, cor):
    for i in range(len(pts) - 1):
        a = 1 - i / len(pts)
        d.line([pts[i], pts[i + 1]], fill=cor, width=max(3, int(16 * a)))


def pessoa(d, cx, cy, s, T, mao_e, mao_d):
    """Pessoa de frente do peito pra cima; mao_e/mao_d = posição (x, y) de cada mão (esquerda/direita da tela)."""
    w = max(4, int(7 * s))
    for (mx, my), ox in ((mao_e, cx - 200 * s), (mao_d, cx + 200 * s)):
        d.line([(ox, cy + 330 * s), (mx, my)], fill=O, width=int(64 * s))
        d.line([(ox, cy + 330 * s), (mx, my)], fill=BLUSA, width=int(50 * s))
        el(d, mx, my, 38 * s, 38 * s, PELE2, w)
        d.line([(mx, my), (mx, my - 55 * s)], fill=O, width=int(26 * s))
        d.line([(mx, my), (mx, my - 55 * s)], fill=PELE2, width=int(16 * s))
    d.rounded_rectangle([cx - 230 * s, cy + 250 * s, cx + 230 * s, cy + 520 * s], radius=int(100 * s), fill=BLUSA, outline=O, width=w)
    d.rectangle([cx - 55 * s, cy + 130 * s, cx + 55 * s, cy + 270 * s], fill=PELE, outline=O, width=w)
    d.ellipse([cx - 140 * s, cy - 160 * s, cx + 140 * s, cy + 160 * s], fill=PELE, outline=O, width=w)
    d.chord([cx - 150 * s, cy - 180 * s, cx + 150 * s, cy + 10 * s], 180, 360, fill=CAB, outline=O, width=w)
    for k in (-1, 1):
        el(d, cx + k * 50 * s, cy + 10 * s, 14 * s, 18 * s, (255, 255, 255), max(2, w - 3))
        el(d, cx + k * 50 * s, cy + 14 * s, 7 * s, 9 * s, O, 0)
    d.arc([cx - 35 * s, cy + 60 * s, cx + 35 * s, cy + 100 * s], 200, 340, fill=O, width=w)


def cena_maos(d, cy, s, T, torto):
    lc = trilha_circulo(250, cy, 120 * s, T)
    ll = trilha_linha(830, cy, 130 * s, T, torto)
    desenha_trilha(d, lc, TRACO_C)
    desenha_trilha(d, ll, TRACO_L)
    pessoa(d, 540, cy + 60, s * .8, T, lc[0], ll[0])


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    cena_maos(d, 840, 1.0, T, .05 if label else .5)
    if label:
        k = pop(min(1, max(0, t - .4) / .5))
        if k > .05:
            rotulo(d, 250, 640, "CÍRCULO", int(48 * k) + 1, TRACO_C)
            rotulo(d, 830, 640, "LINHA RETA", int(48 * k) + 1, TRACO_L)
        k = pop(min(1, max(0, t - 1.2) / .5))
        if k > .05: rotulo(d, 540, 1250, "AS DUAS AO MESMO TEMPO!", int(46 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    torto = .1 + .8 * ease(min(1, max(0, u - .3) / 1.6))
    cena_maos(d, 860, 1.0, T, torto)
    k = pop(min(1, max(0, u - .3) / .4))
    if k > .05: rotulo(d, 540, 540, "ENTORTOU?", int(62 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, u - 1.8) / .4))
    if k > .05: rotulo(d, 830, 1200, "VIROU OVAL!", int(52 * k) + 1, TRACO_L)


def cerebro(d, cx, cy, s, T, ponte=1.0):
    """Cérebro visto de cima: 2 metades e a ponte no meio (corpo caloso); ponte=0 = cortada."""
    w = max(4, int(7 * s))
    for k in (-1, 1):
        el(d, cx + k * 115 * s, cy, 105 * s, 150 * s, CEREBRO, w)
        for i in range(4):
            yy = cy - 100 * s + i * 60 * s
            d.arc([cx + k * 115 * s - 70 * s, yy - 25 * s, cx + k * 115 * s + 70 * s, yy + 25 * s], 200, 340, fill=CEREBRO2, width=max(3, w - 2))
    if ponte > .5:
        d.rounded_rectangle([cx - 40 * s, cy - 30 * s, cx + 40 * s, cy + 30 * s], radius=int(15 * s), fill=AMARELO, outline=O, width=w)
        for i in range(3):
            u = (T * 1.5 + i / 3) % 1
            x = cx - 60 * s + 120 * s * u
            el(d, x, cy, 9 * s, 9 * s, (255, 255, 255), 0)
    else:
        for k in (-1, 1):
            d.rounded_rectangle([cx + k * 28 * s - 14 * s, cy - 30 * s, cx + k * 28 * s + 14 * s, cy + 30 * s], radius=int(8 * s), fill=AMARELO, outline=O, width=w)
        d.line([(cx - 10 * s, cy - 50 * s), (cx + 10 * s, cy + 50 * s)], fill=(230, 40, 40), width=int(10 * s))


def c_ponte(d, img, t, T):
    selo(d)
    cortada = t > 3.4
    cerebro(d, 540, 820, 1.25, T, ponte=0.0 if cortada else 1.0)
    k1 = pop(min(1, max(0, t - .2) / .4))
    if k1 > .05: rotulo(d, 540, 540, "UM LADO COPIA O OUTRO", int(48 * k1) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 1.2) / .4))
    if k2 > .05 and not cortada:
        seta(d, 860, 1080, 600, 860, AMARELO, 12)
        rotulo(d, 840, 1130, "A PONTE", int(50 * k2) + 1, AMARELO)
    if cortada:
        k3 = pop(min(1, (t - 3.4) / .4))
        rotulo(d, 540, 1100, "PONTE CORTADA:", int(50 * k3) + 1, (255, 120, 120))
        rotulo(d, 540, 1165, "QUASE NÃO MISTURA!", int(50 * k3) + 1, (255, 255, 255))
    k4 = pop(min(1, max(0, t - 5.2) / .4))
    if k4 > .05: rotulo(d, 540, 1240, "MÃO COPIONA!", int(50 * k4) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ENTORTOU!", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: desenha um círculo no ar com uma mão, e uma linha reta com a outra. Junto!"),
    dict(tipo="fato", titulo="E AÍ?", desenho=c_contagem, fundo=((255, 240, 200), (240, 170, 80)),
         fala="Três, dois, um... a linha entortou? Virou quase um círculo também! Suas mãos se misturam!"),
    dict(tipo="fato", titulo="A PONTE", desenho=c_ponte, fundo=((40, 140, 120), (10, 50, 45)),
         fala="Os dois lados do cérebro conversam por uma ponte, e um copia o outro. Em quem teve essa ponte cortada, a mistura quase some! Mão copiona!"),
    dict(tipo="cta", titulo="ENTORTOU!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Conseguiu? Então tenta de novo..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "circulo_linha.mp4"))
