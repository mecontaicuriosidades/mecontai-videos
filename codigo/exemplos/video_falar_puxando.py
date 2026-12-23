"""Faz o teste: fala "oi, tudo bem?" PUXANDO o ar em vez de soltar — a voz sai estranha (CIÊNCIA BIZARRA #64).
Sozinho, sem objeto, contagem 3-2-1, uma frase curta só (sem prender o ar e sem risco).
Fatos: quase todos os sons da fala são produzidos soltando o ar (fala egressiva); a fala puxando o ar é a exceção
(Wikipedia "Ingressive sound"); na Suécia, na Noruega e na Dinamarca, "ja" (sim) e "nei/nej" (não) muitas vezes são ditos
puxando o ar, e no norte da Suécia o "sim" pode ser só uma puxada de ar (Wikipedia "Ingressive sound"; Robert Eklund,
Linköping University, "Ingressive Phonation & Speech"; The Local Sweden 2019)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #64"
F1 = (255, 170, 80); F2 = (170, 60, 20)
PELE = (225, 175, 140); CAB = (60, 35, 25); BLUSA = (90, 70, 200); AR = (190, 240, 255)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def perfil(d, cx, cy, s, T, boca=0.5, pele=PELE, cab=CAB, blusa=BLUSA, careta=False):
    """Cabeça de perfil olhando para a direita; (cx, cy) = centro da cabeça."""
    w = max(5, int(8 * s))
    d.rounded_rectangle([cx - 150 * s, cy + 150 * s, cx + 110 * s, cy + 420 * s], radius=int(90 * s), fill=blusa, outline=O, width=w)
    d.rectangle([cx - 35 * s, cy + 90 * s, cx + 35 * s, cy + 170 * s], fill=pele, outline=O, width=w)
    el(d, cx, cy, 130 * s, 145 * s, pele, w)
    d.polygon([(cx + 118 * s, cy - 10 * s), (cx + 165 * s, cy + 30 * s), (cx + 115 * s, cy + 42 * s)], fill=pele, outline=O)
    d.line([(cx + 118 * s, cy - 10 * s), (cx + 165 * s, cy + 30 * s), (cx + 115 * s, cy + 42 * s)], fill=O, width=max(3, w - 2))
    d.chord([cx - 135 * s, cy - 150 * s, cx + 135 * s, cy + 30 * s], 160, 330, fill=cab, outline=O, width=w)
    el(d, cx - 62 * s, cy + 10 * s, 20 * s, 30 * s, pele, max(3, w - 3))  # orelha
    ex, ey = cx + 70 * s, cy - 25 * s
    if careta: d.line([(ex - 16 * s, ey - 6 * s), (ex + 12 * s, ey + 4 * s)], fill=O, width=w)
    elif T % 3.0 < .12: d.line([(ex - 14 * s, ey), (ex + 14 * s, ey)], fill=O, width=w)
    else: el(d, ex, ey, 13 * s, 15 * s, O, 0)
    d.line([(ex - 20 * s, ey - 30 * s), (ex + 18 * s, ey - (38 if careta else 34) * s)], fill=O, width=w)  # sobrancelha
    by = cy + 85 * s; h = 6 + 26 * boca
    el(d, cx + 112 * s, by, 22 * s, h * s, (120, 30, 50), max(3, w - 3))


def setas_ar(d, x, y, T, entra=True, n=3):
    for k in range(n):
        u = ((T * 1.3 + k / n) % 1)
        dx = 230 * (1 - u) if entra else 230 * u
        yy = y + (k - 1) * 45
        if entra: seta(d, x + dx + 90, yy, x + dx, yy, AR, 12)
        else: seta(d, x + dx, yy, x + dx + 90, yy, AR, 12)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    perfil(d, 400, 800, 1.3, T, boca=.4 + .4 * abs(math.sin(T * 6)))
    setas_ar(d, 560, 910, T, entra=True)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05:
            rotulo(d, 790, 640, "\"OI, TUDO BEM?\"", int(50 * k) + 1, (255, 255, 255))
            rotulo(d, 540, 1238, "FALA PUXANDO O AR!", int(58 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    # esquerda: puxando (careta, voz esquisita) | direita: soltando (normal)
    perfil(d, 250, 760, .8, T, boca=.3 + .3 * abs(math.sin(T * 9)), careta=True)
    setas_ar(d, 345, 830, T, entra=True)
    perfil(d, 740, 760, .8, T, boca=.3 + .3 * abs(math.sin(T * 5)), pele=(170, 115, 80), cab=(20, 20, 20), blusa=(40, 160, 120))
    setas_ar(d, 830, 830, T, entra=False)
    k = pop(min(1, u / .4))
    if k > .05:
        rotulo(d, 250, 1110, "PUXANDO", int(46 * k) + 1, (255, 200, 200))
        rotulo(d, 740, 1110, "SOLTANDO", int(46 * k) + 1, (200, 255, 210))
    k = pop(min(1, max(0, u - 1.0) / .4))
    if k > .05: rotulo(d, 540, 1238, "QUASE TODA FALA SAI ASSIM!", int(48 * k) + 1, AMARELO)
    if u > 1.0: seta(d, 860, 1190, 790, 1140, AMARELO, 10)


def bandeira(d, x, y, w, h, fundo, cruz, borda=None):
    d.rectangle([x, y, x + w, y + h], fill=fundo, outline=O, width=7)
    cx = x + w * .36
    if borda:
        d.rectangle([cx - h * .16, y, cx + h * .16, y + h], fill=borda)
        d.rectangle([x, y + h * .34, x + w, y + h * .66], fill=borda)
    d.rectangle([cx - h * .09, y + 4, cx + h * .09, y + h - 4], fill=cruz)
    d.rectangle([x + 4, y + h * .41, x + w - 4, y + h * .59], fill=cruz)
    d.rectangle([x, y, x + w, y + h], outline=O, width=7)


def c_suecia(d, img, t, T):
    selo(d)
    k = pop(min(1, max(0, t - .1) / .4))
    if k > .05:
        bandeira(d, 120, 560, 340, 220, (0, 90, 170), (255, 205, 0))
        bandeira(d, 620, 560, 340, 220, (200, 20, 45), (0, 40, 110), borda=(255, 255, 255))
        rotulo(d, 290, 830, "SUÉCIA", 50, (255, 255, 255))
        rotulo(d, 790, 830, "NORUEGA", 50, (255, 255, 255))
    perfil(d, 380, 1000, .75, T, boca=.5 + .3 * abs(math.sin(T * 4)), pele=(245, 210, 185), cab=(235, 200, 110), blusa=(200, 40, 50))
    setas_ar(d, 470, 1065, T, entra=True)
    k = pop(min(1, max(0, t - .9) / .4))
    if k > .05:
        d.rounded_rectangle([700, 930, 960, 1050], radius=40, fill=(255, 255, 255), outline=O, width=7)
        rotulo(d, 830, 990, "JA!", int(64 * k) + 1, (20, 90, 200), traduzir=False)
        rotulo(d, 830, 1100, "= SIM", int(48 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 2.2) / .4))
    if k > .05: rotulo(d, 540, 1238, "SIM AO CONTRÁRIO!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="PUXA E FALA", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Fala \"oi, tudo bem?\" puxando o ar, em vez de soltar. Agora!"),
    dict(tipo="fato", titulo="ESTRANHO?", desenho=c_contagem, fundo=((130, 210, 200), (20, 90, 100)),
         fala="Três, dois, um... saiu estranho, né? Quase toda fala do mundo sai soltando o ar!"),
    dict(tipo="fato", titulo="NA SUÉCIA", desenho=c_suecia, fundo=((140, 180, 255), (30, 50, 150)),
         fala="Mas na Suécia e na Noruega, muita gente diz \"sim\" puxando o ar!"),
    dict(tipo="cta", titulo="PUXA E FALA", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não saiu estranho? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "falar_puxando.mp4"))
