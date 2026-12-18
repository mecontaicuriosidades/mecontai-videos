"""Urso-polar: pele preta por baixo do pelo "branco" (BICHOS INSANOS #33). Vídeo ÚNICO do dia (sem Parte 1/2),
"ADIVINHA" A ou B. Resposta certa: B.
Fatos: a pele do urso-polar é preta (Polar Bears International, "Why Do Polar Bears Have Black Skin?": os filhotes nascem
com a pele rosada e ela escurece aos 3-4 meses; o preto se vê no focinho, lábios e patas); o pelo não tem pigmento branco e
é oco (WWF, "Why do polar bears have white fur?"), transparente, e parece branco porque espalha a luz (Ocean Conservancy).
O coelho branco (A) é só a alternativa errada."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_cavalo_marinho_p1 import cartao
from video_braco_sobe import membro

SERIE = "BICHOS INSANOS #33"
PELO = (246, 248, 252); SOMB = (206, 218, 234); PRETO = (40, 38, 50); ROSA = (255, 170, 185)
G1 = (90, 190, 235); G2 = (14, 50, 110)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def olho(d, x, y, r, T):
    if T % 3.1 < .12: d.line([(x - r, y), (x + r, y)], fill=O, width=max(4, int(r * .5)))
    else:
        el(d, x, y, r, r * 1.1, O, 0); el(d, x + r * .3, y - r * .35, r * .32, r * .32, (255, 255, 255), 0)


def cara_urso(d, cx, cy, s, T, boca=False):
    for sx in (-1, 1):
        el(d, cx + sx * 112 * s, cy - 100 * s, 46 * s, 46 * s, PELO); el(d, cx + sx * 112 * s, cy - 98 * s, 22 * s, 22 * s, PRETO, 0)
    el(d, cx, cy, 158 * s, 138 * s, PELO, 8)
    el(d, cx, cy + 52 * s, 78 * s, 60 * s, SOMB, 5)
    el(d, cx, cy + 22 * s, 36 * s, 25 * s, PRETO, 4)
    el(d, cx - 10 * s, cy + 14 * s, 10 * s, 6 * s, (120, 120, 140), 0)
    if boca: d.chord([cx - 34 * s, cy + 44 * s, cx + 34 * s, cy + 100 * s], 0, 180, fill=PRETO, outline=O, width=4)
    else:
        for sx in (-1, 1): d.arc([cx + (sx - 1) * 17 * s, cy + 42 * s, cx + (sx + 1) * 17 * s, cy + 78 * s], 10, 170, fill=O, width=max(4, int(7 * s)))
    for sx in (-1, 1): olho(d, cx + sx * 64 * s, cy - 24 * s, 17 * s, T)


def urso(d, cx, cy, s, T, ziper=0.0):
    """Sentado de frente; (cx, cy) = centro da barriga. ziper 0..1 abre o pelo e mostra a pele preta."""
    for sx in (-1, 1):
        el(d, cx + sx * 138 * s, cy + 172 * s, 74 * s, 62 * s, PELO, 8)
        el(d, cx + sx * 142 * s, cy + 180 * s, 34 * s, 27 * s, PRETO, 0)
        for k in (-1, 0, 1): el(d, cx + sx * 142 * s + k * 27 * s, cy + (142 - (k == 0) * 8) * s, 10 * s, 10 * s, PRETO, 0)
    el(d, cx, cy, 190 * s, 205 * s, PELO, 9)
    a = 14 * math.sin(T * 3)
    membro(d, [(cx - 150 * s, cy - 90 * s), (cx - 214 * s, cy + 22 * s), (cx - 150 * s, cy + 70 * s)], 72 * s, PELO)
    membro(d, [(cx + 150 * s, cy - 90 * s), (cx + 238 * s, cy - (100 + a) * s), (cx + 262 * s, cy - (205 + a) * s)], 72 * s, PELO)
    if ziper > .03:
        h = 290 * s; y0 = cy - 120 * s; L = 92 * s * ziper
        pts = [(cx + math.sin(math.pi * k / 20) * L, y0 + h * k / 20) for k in range(21)]
        pts += [(cx - math.sin(math.pi * k / 20) * L, y0 + h * k / 20) for k in range(20, -1, -1)]
        d.polygon(pts, fill=PRETO); d.line(pts, fill=O, width=8, joint="curve")
        for sx in (-1, 1):
            for k in range(2, 19):
                x = cx + sx * math.sin(math.pi * k / 20) * L; y = y0 + h * k / 20
                d.rectangle([x - 8 * s, y - 4 * s, x + 8 * s, y + 4 * s], fill=(255, 205, 60), outline=O, width=2)
        yy = y0 + h * min(1, ziper)
        d.rounded_rectangle([cx - 15 * s, yy - 6 * s, cx + 15 * s, yy + 44 * s], radius=8, fill=(255, 205, 60), outline=O, width=6)
    cara_urso(d, cx, cy - 262 * s, s, T, boca=ziper > .5)


def coelho(d, cx, cy, s, T):
    b = 6 * math.sin(T * 5)
    for sx in (-1, 1):
        membro(d, [(cx + sx * 40 * s, cy - 190 * s), (cx + sx * (66 * s + b * .5), cy - 330 * s)], 58 * s, PELO)
        d.line([(cx + sx * 43 * s, cy - 205 * s), (cx + sx * (65 * s + b * .5), cy - 325 * s)], fill=ROSA, width=int(26 * s))
        el(d, cx + sx * 78 * s, cy + 122 * s, 58 * s, 34 * s, PELO)
    el(d, cx, cy + 30 * s, 112 * s, 120 * s, PELO, 8)
    el(d, cx, cy - 120 * s, 108 * s, 96 * s, PELO, 8)
    for sx in (-1, 1):
        olho(d, cx + sx * 44 * s, cy - 138 * s, 15 * s, T + 1)
        el(d, cx + sx * 66 * s, cy - 98 * s, 18 * s, 11 * s, (255, 205, 212), 0)
        el(d, cx + sx * 34 * s, cy + 8 * s, 27 * s, 40 * s, PELO, 6)
    d.polygon([(cx - 15 * s, cy - 112 * s), (cx + 15 * s, cy - 112 * s), (cx, cy - 95 * s)], fill=ROSA, outline=O)
    d.rounded_rectangle([cx - 14 * s, cy - 84 * s, cx + 14 * s, cy - 58 * s], radius=4, fill=(255, 255, 255), outline=O, width=4)
    d.line([(cx, cy - 84 * s), (cx, cy - 58 * s)], fill=O, width=3)


def neve(d, T, y=1130):
    d.polygon([(0, 1010), (170, 850), (330, 1000), (520, 900), (700, 1010), (900, 840), (1080, 980), (1080, y), (0, y)], fill=(170, 215, 240))
    d.rectangle([0, y, 1080, 1920], fill=(236, 246, 252)); d.line([(0, y), (1080, y)], fill=O, width=8)
    for i in range(16):
        x = (i * 137 + 30 * math.sin(T + i)) % 1080; yy = 480 + (i * 211 + T * 90) % 640; r = 5 + i % 3 * 3
        d.ellipse([x - r, yy - r, x + r, yy + r], fill=(255, 255, 255))


def g_adivinha(d, img, t, T, label=True):
    etiqueta(d)
    cartao(d, 285, 870, "A"); coelho(d, 300, 975, 1.0, T)
    cartao(d, 795, 870, "B"); urso(d, 795, 985, .64, T)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 640, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def c_pele(d, img, t, T):
    selo(d); neve(d, T)
    urso(d, 500, 985, 1.12, T, ziper=ease(min(1, max(0, t - .9) / 1.1)))
    k = pop(min(1, max(0, t - 1.7) / .4))
    if k > .05:
        rotulo(d, 880, 1060, "PELE PRETA!", int(48 * k) + 1, AMARELO); seta(d, 790, 1015, 625, 985, AMARELO, 12)
    k = pop(min(1, max(0, t - 3.2) / .4))
    if k > .05:
        rotulo(d, 190, 790, "OLHA O", int(46 * k) + 1); rotulo(d, 190, 845, "FOCINHO!", int(46 * k) + 1)
        seta(d, 310, 800, 440, 735, (255, 255, 255), 12)


def c_pelo(d, img, t, T):
    selo(d)
    d.rectangle([0, 1040, 1080, 1180], fill=PRETO); d.line([(0, 1040), (1080, 1040)], fill=O, width=8)
    d.rectangle([0, 1180, 1080, 1920], fill=(120, 60, 80))
    rotulo(d, 540, 1105, "PELE PRETA", 46, (200, 200, 220))
    for i in range(5):  # pelos gigantes: canudos ocos
        xb = 110 + i * 205; xt = xb + 60 + 10 * math.sin(T * 2 + i); y0, y1 = 1045, 560 + (i % 2) * 50; w = 46
        d.polygon([(xb - w, y0), (xt - w, y1), (xt + w, y1), (xb + w, y0)], fill=(176, 226, 250))
        d.polygon([(xb - w + 16, y0), (xt - w + 16, y1), (xt + w - 16, y1), (xb + w - 16, y0)], fill=(96, 160, 215))
        for sx in (-1, 1):
            d.line([(xb + sx * w, y0), (xt + sx * w, y1)], fill=O, width=8)
            d.line([(xb + sx * (w - 16), y0), (xt + sx * (w - 16), y1)], fill=(225, 246, 255), width=5)
        el(d, xt, y1, w, 18, (225, 246, 255), 7); el(d, xt, y1, w - 18, 9, PRETO, 0)
        u = (T * .55 + i * .23) % 1; pts = []  # luz ricocheteando
        for k in range(8):
            v = k / 7; x = xb + (xt - xb) * (1 - v); pts.append((x + (24 if k % 2 else -24), y1 + (y0 - y1) * v))
        n = max(2, int(u * 9)); d.line(pts[:n], fill=(255, 240, 120), width=8, joint="curve")
    k = pop(min(1, max(0, t - 1.1) / .4))
    if k > .05: rotulo(d, 540, 760, "TRANSPARENTE", int(74 * k) + 1)
    k = pop(min(1, max(0, t - 2.2) / .4))
    if k > .05: rotulo(d, 540, 860, "E OCO!", int(74 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 3.9) / .4))
    if k > .05: rotulo(d, 540, 1235, "URSO DISFARÇADO!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="PELE PRETA", titulo_y=400, desenho=g_adivinha, fundo=(G1, G2),
         fala="Adivinha: qual desses bichos é preto por baixo do pelo branco? A ou B?"),
    dict(tipo="fato", titulo="É O B!", desenho=c_pele, fundo=((250, 150, 130), (110, 60, 130)),
         fala="É o B! A pele do urso-polar é pretinha! Dá pra ver no focinho dele!"),
    dict(tipo="fato", titulo="FEITO CANUDO", desenho=c_pelo, fundo=((50, 90, 170), (16, 24, 70)),
         fala="E o pelo nem branco é: é transparente e oco, feito canudinho! Urso disfarçado!"),
    dict(tipo="cta", titulo="PELE PRETA", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(G1, G2),
         fala="Segue a Maia: amanhã tem outro bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "urso_polar.mp4"))
