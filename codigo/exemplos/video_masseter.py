"""Faz o teste: dedos na bochecha e aperta os dentes — sente o músculo endurecer (CIÊNCIA BIZARRA #72).
Teste de ROSTO/mandíbula, sozinho e sem objeto, contagem 3-2-1, sem dor (apertar os dentes, sem morder nada).
Fatos: esse músculo é o masseter, o principal músculo da mastigação; pelo peso, é o músculo mais forte do corpo; juntos,
os músculos da mandíbula fecham os dentes com até ~25 kg de força nos dentes da frente e ~90 kg (200 libras) nos dentes
do fundo (Library of Congress, Everyday Mysteries, "What is the strongest muscle in the human body?")."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #72"
F1 = (255, 170, 80); F2 = (190, 70, 20)
PELE = (235, 180, 140); PELE2 = (210, 150, 110); CABELO = (70, 45, 35)
MUSC = (225, 70, 80); MUSC2 = (255, 140, 140); OSSO = (245, 240, 225); DENTE = (255, 255, 250)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def rosto(d, cx, cy, s, T, aperta=0.0, musculo=0.0, dedos=True):
    """Rosto de frente com os dedos encostados nas bochechas; aperta (0..1) = dentes cerrados; musculo (0..1) = brilho do masseter."""
    w = max(5, int(8 * s))
    el(d, cx, cy - 40 * s, 200 * s, 215 * s, CABELO, w)  # cabelo atrás
    el(d, cx, cy, 170 * s, 200 * s, PELE, w)
    d.chord([cx - 175 * s, cy - 215 * s, cx + 175 * s, cy - 40 * s], 180, 360, fill=CABELO)
    for k in (-1, 1):
        ex = cx + k * 60 * s; ey = cy - 30 * s
        if aperta > .5:
            d.line([(ex - 22 * s, ey - 6 * s * k * 0), (ex + 22 * s, ey)], fill=O, width=max(4, w - 2))
            d.line([(ex - 26 * s * k, ey - 20 * s), (ex + 20 * s * k, ey - 30 * s)], fill=O, width=max(3, w - 3))
        else:
            el(d, ex, ey, 18 * s, 20 * s, (255, 255, 255), max(3, w - 3)); el(d, ex, ey + 3 * s, 9 * s, 10 * s, O, 0)
    # boca
    by = cy + 95 * s
    if aperta > .5:
        d.rounded_rectangle([cx - 60 * s, by - 18 * s, cx + 60 * s, by + 18 * s], radius=int(10 * s), fill=DENTE, outline=O, width=max(3, w - 3))
        d.line([(cx - 58 * s, by), (cx + 58 * s, by)], fill=O, width=max(3, w - 4))
        for k in range(-2, 3):
            d.line([(cx + k * 22 * s, by - 16 * s), (cx + k * 22 * s, by + 16 * s)], fill=O, width=max(2, w - 5))
    else:
        d.arc([cx - 45 * s, by - 20 * s, cx + 45 * s, by + 20 * s], 20, 160, fill=O, width=max(4, w - 2))
    # masseter brilhando na bochecha
    if musculo > .05:
        for k in (-1, 1):
            mx = cx + k * 125 * s; my = cy + 70 * s
            r = (38 + 10 * musculo + 4 * math.sin(T * 8)) * s
            el(d, mx, my, r * .8, r * 1.3, MUSC, max(3, w - 3))
            el(d, mx - k * 8 * s, my - 12 * s, r * .3, r * .5, MUSC2, 0)
    # dedos encostados nas bochechas (3 dedos de cada lado)
    for k in ((-1, 1) if dedos else ()):
        for j in range(3):
            fx = cx + k * (150 + 4 * j) * s; fy = cy + (30 + j * 34) * s
            d.rounded_rectangle([fx - 65 * s if k > 0 else fx - 5 * s, fy - 15 * s, fx + 5 * s if k > 0 else fx + 65 * s, fy + 15 * s],
                                radius=int(15 * s), fill=PELE2, outline=O, width=max(3, w - 3))


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    u = (T * .7) % 1
    ap = 1.0 if .35 < u < .85 else 0.0
    rosto(d, 540, 870, 1.25, T, aperta=ap, musculo=ap)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1250, "DEDOS AQUI E APERTA!", int(56 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    rosto(d, 540, 830, 1.1, T, aperta=1, musculo=min(1, u / .5), dedos=False)
    k = pop(min(1, u / .4))
    if k > .05: rotulo(d, 540, 560, "ENDURECEU!", int(60 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, u - 1.2) / .4))
    if k > .05: rotulo(d, 540, 1235, "MASSETER", int(62 * k) + 1, AMARELO)


def cabeca_lado(d, cx, cy, s, T, morde=0.0):
    """Cabeça de perfil (virada pra direita) em "raio X": dentes e o masseter, da maçã do rosto ao canto da mandíbula."""
    w = max(5, int(8 * s))
    ab = (1 - morde) * 16 * s
    el(d, cx - 20 * s, cy - 40 * s, 190 * s, 175 * s, CABELO, w)
    # queixo/mandíbula
    d.polygon([(cx - 60 * s, cy + 40 * s), (cx - 40 * s, cy + 150 * s + ab), (cx + 150 * s, cy + 175 * s + ab),
               (cx + 205 * s, cy + 120 * s + ab), (cx + 200 * s, cy + 60 * s)], fill=PELE, outline=O, width=w)
    el(d, cx + 10 * s, cy, 180 * s, 150 * s, PELE, w)
    d.polygon([(cx + 150 * s, cy - 40 * s), (cx + 225 * s, cy + 25 * s), (cx + 170 * s, cy + 40 * s)], fill=PELE, outline=O, width=w)  # nariz
    d.chord([cx - 175 * s, cy - 155 * s, cx + 190 * s, cy + 40 * s], 190, 330, fill=CABELO)
    el(d, cx - 50 * s, cy + 15 * s, 28 * s, 38 * s, PELE2, max(3, w - 2))  # orelha
    el(d, cx + 115 * s, cy - 25 * s, 13 * s, 15 * s, O, 0)  # olho
    # dentes de cima e de baixo (raio X)
    for k in range(6):
        x = cx + (40 + k * 24) * s
        d.rectangle([x, cy + 75 * s, x + 20 * s, cy + 100 * s], fill=DENTE, outline=O, width=max(2, w - 5))
        d.rectangle([x, cy + 100 * s + ab, x + 20 * s, cy + 122 * s + ab], fill=DENTE, outline=O, width=max(2, w - 5))
    # masseter
    pul = 1 + .08 * math.sin(T * 8) * morde
    d.polygon([(cx - 15 * s, cy + 20 * s), (cx + 60 * s, cy + 15 * s), (cx + 45 * s * pul, cy + 150 * s + ab), (cx - 30 * s, cy + 140 * s + ab)],
              fill=MUSC, outline=O, width=max(4, w - 2))
    for k in range(4):
        x = cx + (-10 + k * 18) * s
        d.line([(x + 4 * s, cy + 25 * s), (x - 6 * s, cy + 138 * s + ab)], fill=MUSC2, width=max(2, w - 4))
    return cx + 60 * s, cy + 100 * s


def c_forca(d, img, t, T):
    selo(d)
    morde = 1.0 if (T * 1.2) % 1 < .6 else 0.0
    dx, dy = cabeca_lado(d, 420, 820, 1.2, T, morde=morde)
    r = 55 + 6 * math.sin(T * 6)
    d.ellipse([dx - r, dy - r, dx + r, dy + r], outline=AMARELO, width=8)
    k = pop(min(1, max(0, t - .4) / .4))
    if k > .05: rotulo(d, 540, 560, "DENTES DO FUNDO", int(52 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 1.6) / .4))
    if k > .05:
        # pesinho de academia
        px, py = 890, 1090
        d.rounded_rectangle([px - 95, py - 70, px + 95, py + 70], radius=25, fill=(70, 75, 90), outline=O, width=7)
        d.arc([px - 45, py - 120, px + 45, py - 40], 180, 360, fill=O, width=14)
        rotulo(d, px, py, "~90 KG", int(48 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 3.0) / .4))
    if k > .05: rotulo(d, 540, 1238, "QUEBRA-NOZES DE FÁBRICA!", int(52 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="APERTA!", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: põe os dedos nas bochechas e aperta os dentes!"),
    dict(tipo="fato", titulo="SENTIU?", desenho=c_contagem, fundo=((175, 160, 255), (60, 40, 160)),
         fala="Três, dois, um... endureceu? É o masseter: pelo peso, o mais forte do corpo!"),
    dict(tipo="fato", titulo="A MORDIDA", desenho=c_forca, fundo=((130, 220, 160), (25, 110, 70)),
         fala="Nos dentes do fundo, a mordida chega a uns noventa quilos de força. Quebra-nozes de fábrica!"),
    dict(tipo="cta", titulo="APERTA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Duvida? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "masseter.mp4"))
