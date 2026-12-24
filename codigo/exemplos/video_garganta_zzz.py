"""Faz o teste: mão na garganta, faz "zzzz" (zumbido de abelha) e depois "ssss" (chiado de cobra) — no Z a garganta treme, no S não (CIÊNCIA BIZARRA #67).
Sozinho e sem objeto (só a própria mão), contagem 3-2-1, sem risco.
Fatos: o Z é uma consoante sonora (as pregas vocais vibram) e o S é surda (não vibram); dá pra sentir a vibração com os dedos
na garganta (Prof. Karen Chung, National Taiwan University, "The vocal folds and voicing"; Wikipedia "Voice (phonetics)");
na fala, as pregas vocais vibram em média ~125 vezes por segundo nos homens e ~210 nas mulheres (HyperPhysics, Georgia State
University, "Vocal Sound Production") — por isso a fala diz "mais de cem vezes por segundo"."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #67"
F1 = (100, 215, 205); F2 = (10, 95, 110)
PELE = (240, 190, 150); PELE2 = (205, 140, 105); CAB = (60, 35, 25); MAO = (225, 170, 130)
ROSA = (215, 90, 110); PREGA = (250, 245, 235)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def pessoa(d, cx, cy, s, T, vibra=False, boca="z", pele=PELE, cab=CAB):
    """Rosto de frente com pescoço e a mão na garganta; (cx, cy) = centro do rosto."""
    w = max(5, int(8 * s))
    tremor = 5 * math.sin(T * 60) * s if vibra else 0
    # ombros e pescoço
    d.rounded_rectangle([cx - 230 * s, cy + 250 * s, cx + 230 * s, cy + 420 * s], radius=int(90 * s), fill=(60, 90, 170), outline=O, width=w)
    d.rectangle([cx - 62 * s, cy + 120 * s, cx + 62 * s, cy + 290 * s], fill=pele, outline=O, width=w)
    # cabelo atrás + rosto
    el(d, cx, cy - 20 * s, 175 * s, 185 * s, cab, w)
    el(d, cx, cy + 10 * s, 150 * s, 165 * s, pele, w)
    d.chord([cx - 160 * s, cy - 200 * s, cx + 160 * s, cy - 10 * s], 180, 360, fill=cab)
    for sx in (-1, 1):
        ex = cx + sx * 55 * s; ey = cy + 5 * s
        el(d, ex, ey, 14 * s, 16 * s, O, 0); el(d, ex + 4 * s, ey - 5 * s, 4 * s, 4 * s, (255, 255, 255), 0)
        d.line([(ex - 22 * s, ey - 34 * s), (ex + 22 * s, ey - 38 * s)], fill=cab, width=w)
    by = cy + 95 * s
    if boca == "z":  # dentes quase fechados, som de abelha
        d.rounded_rectangle([cx - 42 * s, by - 16 * s, cx + 42 * s, by + 16 * s], radius=int(12 * s), fill=(255, 255, 255), outline=O, width=w)
        d.line([(cx - 40 * s, by), (cx + 40 * s, by)], fill=O, width=max(3, w - 3))
    else:
        d.arc([cx - 40 * s, by - 20 * s, cx + 40 * s, by + 20 * s], 20, 160, fill=O, width=w)
    # mão encostada na garganta
    hx, hy = cx + tremor, cy + 228 * s
    for k in range(4):
        x = hx - 75 * s + k * 34 * s
        d.rounded_rectangle([x, hy - 30 * s, x + 30 * s, hy + 48 * s], radius=int(15 * s), fill=MAO, outline=O, width=max(4, w - 2))
    d.rounded_rectangle([hx - 85 * s, hy + 25 * s, hx + 75 * s, hy + 110 * s], radius=int(30 * s), fill=MAO, outline=O, width=max(4, w - 2))
    d.rounded_rectangle([hx + 60 * s, hy - 10 * s, hx + 100 * s, hy + 60 * s], radius=int(18 * s), fill=MAO, outline=O, width=max(4, w - 2))
    if vibra:
        for sx in (-1, 1):
            for j in range(3):
                r = (40 + j * 26 + 8 * math.sin(T * 20 + j)) * s
                d.arc([hx + sx * 110 * s - r, hy - r, hx + sx * 110 * s + r, hy + r],
                      (-50 if sx > 0 else 130), (50 if sx > 0 else 230), fill=AMARELO, width=max(4, int(7 * s)))


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    z = (T % 2.4) < 1.2
    pessoa(d, 540, 830, 1.05, T, vibra=z, boca="z" if z else "s")
    rotulo(d, 830, 640, "ZZZZ" if z else "SSSS", 64, AMARELO if z else (255, 255, 255), traduzir=False)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1238, "MÃO NA GARGANTA!", int(58 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    pessoa(d, 290, 820, .62, T, vibra=True, boca="z", pele=(200, 140, 100), cab=(30, 20, 15))
    pessoa(d, 790, 820, .62, T, vibra=False, boca="s", pele=(250, 205, 170), cab=(150, 90, 40))
    rotulo(d, 290, 600, "ZZZZ", 58, AMARELO, traduzir=False)
    rotulo(d, 790, 600, "SSSS", 58, (255, 255, 255), traduzir=False)
    k = pop(min(1, u / .4))
    if k > .05:
        rotulo(d, 290, 1130, "TREME!", int(56 * k) + 1, (190, 255, 200))
        rotulo(d, 790, 1130, "PARADA", int(56 * k) + 1, (255, 210, 210))


def pregas(d, cx, cy, r, T, vibra):
    """Pregas vocais vistas de cima: duas faixas brancas em V que abrem e fecham."""
    el(d, cx, cy, r, r * 1.15, ROSA, 9)
    el(d, cx, cy, r * .78, r * .95, (120, 30, 50), 0)
    g = (r * .28 * abs(math.sin(T * 28))) if vibra else r * .3
    topo = (cx, cy - r * .85)
    for sx in (-1, 1):
        d.polygon([topo, (cx + sx * (r * .62), cy + r * .8), (cx + sx * (g + 6), cy + r * .8)], fill=PREGA, outline=O, width=6)


def c_pregas(d, img, t, T):
    selo(d)
    pregas(d, 540, 820, 210, T, vibra=True)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05:
        rotulo(d, 540, 560, "PREGAS VOCAIS", int(56 * k) + 1, (255, 255, 255))
        seta(d, 300, 1000, 420, 920, AMARELO, 12)
    k = pop(min(1, max(0, t - 1.3) / .4))
    if k > .05: rotulo(d, 540, 1120, "+100 VEZES POR SEGUNDO", int(52 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 2.7) / .4))
    if k > .05: rotulo(d, 540, 1238, "MOTORZINHO NO PESCOÇO!", int(54 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ZZZ OU SSS?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: mão na garganta! Faz zumbido de abelha... e depois chiado de cobra!"),
    dict(tipo="fato", titulo="TREMEU?", desenho=c_contagem, fundo=((255, 205, 120), (200, 110, 30)),
         fala="Três, dois, um... sentiu? Na abelha, a garganta treme. Na cobra, não!"),
    dict(tipo="fato", titulo="O MOTOR", desenho=c_pregas, fundo=((255, 150, 170), (150, 40, 80)),
         fala="São as pregas vocais: no zê, elas batem mais de cem vezes por segundo!"),
    dict(tipo="cta", titulo="ZZZ OU SSS?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não tremeu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "garganta_zzz.mp4"))
