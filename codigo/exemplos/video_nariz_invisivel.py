"""Seu cérebro NÃO deixa você ver o próprio nariz — mas ele está na sua frente o tempo todo (CIÊNCIA BIZARRA #62).
Gancho "IMPOSSÍVEL" da estratégia de 21/12, sozinho, sem objeto, contagem 3-2-1, sem risco. Fatos: o nariz fica sempre no
campo de visão, mas o cérebro o ignora porque ele nunca muda de lugar e porque junta as imagens dos dois olhos, cada um vendo
um lado do nariz; fechando um olho, o lado do nariz aparece na hora (Live Science "Why don't you usually see your nose?";
IFLScience "Why don't we see our own noses all the time?"; ScienceABC). O cérebro também deixa de notar estímulos que não
mudam, como a roupa encostando na pele (adaptação sensorial — Live Science, mesma reportagem)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, sol, O

SERIE = "CIÊNCIA BIZARRA #62"
F1 = (110, 230, 200); F2 = (20, 110, 100)
PELE = (225, 170, 130); PELE2 = (195, 140, 100); CAB = (60, 35, 25)
CEU = (150, 210, 255); GRAMA = (110, 200, 110); CASA = (250, 230, 200); TELHA = (210, 80, 60)
CAMISA = (255, 120, 80)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def cabeca(d, cx, cy, s, T, nariz_some=0.0, olho_fechado=False):
    """Rosto de frente. nariz_some 0..1: o nariz vira só um contorno tracejado (o cérebro 'apaga')."""
    w = max(5, int(8 * s))
    el(d, cx, cy, 140 * s, 160 * s, PELE, w)
    d.chord([cx - 142 * s, cy - 162 * s, cx + 142 * s, cy - 20 * s], 180, 360, fill=CAB, outline=O, width=w)
    for sx in (-1, 1):
        ex, ey = cx + sx * 55 * s, cy - 4 * s
        if olho_fechado and sx == 1:
            d.arc([ex - 24 * s, ey - 14 * s, ex + 24 * s, ey + 14 * s], 20, 160, fill=O, width=w)
        else:
            el(d, ex, ey, 24 * s, 26 * s, (255, 255, 255), max(3, w - 3))
            el(d, ex - sx * 8 * s, ey + 8 * s, 11 * s, 12 * s, O, 0)  # olhando pro nariz (vesgo)
    nx, ny = cx, cy + 50 * s
    pts = [(nx, ny - 50 * s), (nx - 30 * s, ny + 18 * s), (nx + 30 * s, ny + 18 * s)]
    if nariz_some < .5:
        d.polygon(pts, fill=PELE2, outline=O)
        el(d, nx, ny + 12 * s, 32 * s, 20 * s, PELE2, max(3, w - 3))
    else:
        for a, b in ((pts[0], pts[1]), (pts[1], pts[2]), (pts[2], pts[0])):
            for k in range(0, 10, 2):
                p0 = (a[0] + (b[0] - a[0]) * k / 10, a[1] + (b[1] - a[1]) * k / 10)
                p1 = (a[0] + (b[0] - a[0]) * (k + 1) / 10, a[1] + (b[1] - a[1]) * (k + 1) / 10)
                d.line([p0, p1], fill=(255, 255, 255), width=max(3, w - 3))
    d.arc([cx - 40 * s, cy + 96 * s, cx + 40 * s, cy + 126 * s], 15, 165, fill=O, width=w)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    some = 1.0 if (T % 2.4) < 1.4 else 0.0
    cabeca(d, 540, 900, 1.6, T, nariz_some=some)
    if some:
        rotulo(d, 540, 1000, "?", 110, AMARELO, traduzir=False)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1238, "FECHA UM OLHO!", int(62 * k) + 1, AMARELO)


def paisagem(d, x0, y0, x1, y1, T):
    d.rectangle([x0, y0, x1, y1], fill=CEU)
    d.rectangle([x0, y0 + (y1 - y0) * .62, x1, y1], fill=GRAMA)
    sol(d, x0 + (x1 - x0) * .78, y0 + 110, 55, T, rosto=False)
    hx, hy = x0 + (x1 - x0) * .35, y0 + (y1 - y0) * .62
    d.rectangle([hx - 90, hy - 120, hx + 90, hy], fill=CASA, outline=O, width=7)
    d.polygon([(hx - 115, hy - 120), (hx, hy - 210), (hx + 115, hy - 120)], fill=TELHA, outline=O, width=7)
    d.rectangle([hx - 25, hy - 70, hx + 25, hy], fill=(130, 80, 50), outline=O, width=5)


def visao(img, d, x0, y0, x1, y1, T, nariz=0.0, lado=1):
    """O que o olho vê: paisagem com o lado do nariz entrando pela borda de baixo (recortado na moldura)."""
    from PIL import Image, ImageDraw
    x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
    W, H = x1 - x0, y1 - y0
    sub = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sub)
    paisagem(sd, 0, 0, W, H, T)
    if nariz > .02:
        bx = 0 if lado == 1 else W
        cx = bx + (-1 if lado == 1 else 1) * 200 * (1 - nariz)
        sd.chord([cx - 230, H * .38, cx + 230, H + 420], 180, 360, fill=PELE2, outline=O, width=8)
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, W - 1, H - 1], radius=70, fill=255)
    img.paste(sub, (x0, y0), m)
    d.rounded_rectangle([x0, y0, x1, y1], radius=70, outline=O, width=10)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    visao(img, d, 110, 560, 970, 1160, T, nariz=ease(min(1, u / .6)), lado=1)
    k = pop(min(1, max(0, u - .4) / .4))
    if k > .05:
        rotulo(d, 330, 1000, "OLHA ELE!", int(56 * k) + 1, AMARELO)
        seta(d, 330, 1040, 230, 1110, AMARELO, 12)
    k = pop(min(1, max(0, u - .9) / .4))
    if k > .05: rotulo(d, 540, 1238, "SEMPRE ESTEVE AÍ!", int(58 * k) + 1, AMARELO)


def borracha(d, x, y, T):
    a = 18 * math.sin(T * 9)
    d.rounded_rectangle([x - 70 + a, y - 40, x + 70 + a, y + 40], radius=18, fill=(255, 150, 190), outline=O, width=7)
    d.rectangle([x + 10 + a, y - 40, x + 70 + a, y + 40], fill=(120, 170, 255), outline=O, width=7)


def c_editor(d, img, t, T):
    selo(d)
    if t < 2.0:
        # dois olhos veem lados diferentes; o cérebro junta e apaga
        visao(img, d, 60, 560, 520, 900, T, nariz=1.0, lado=1)
        visao(img, d, 560, 560, 1020, 900, T, nariz=1.0, lado=-1)
        k = pop(min(1, max(0, t - .1) / .4))
        if k > .05:
            rotulo(d, 290, 950, "OLHO 1", int(44 * k) + 1, (255, 255, 255))
            rotulo(d, 790, 950, "OLHO 2", int(44 * k) + 1, (255, 255, 255))
        u = ease(min(1, max(0, t - .6) / .8))
        visao(img, d, 280, 1000 - 0 * u, 800, 1200, T, nariz=1.0 - u, lado=1)
        if u < .99: borracha(d, 540, 1150, T)
    else:
        u = t - 2.0
        # camiseta: você para de sentir a roupa
        cx, cy = 540, 860
        d.polygon([(cx - 120, cy - 190), (cx - 280, cy - 100), (cx - 210, cy), (cx - 150, cy - 40), (cx - 150, cy + 220),
                   (cx + 150, cy + 220), (cx + 150, cy - 40), (cx + 210, cy), (cx + 280, cy - 100), (cx + 120, cy - 190)],
                  fill=CAMISA, outline=O, width=9)
        d.arc([cx - 70, cy - 230, cx + 70, cy - 130], 0, 180, fill=O, width=9)
        k = pop(min(1, u / .4))
        if k > .05: rotulo(d, 540, 600, "A ROUPA TAMBÉM SOME!", int(50 * k) + 1, (255, 255, 255))
        k = pop(min(1, max(0, u - .5) / .4))
        if k > .05: rotulo(d, 540, 1238, "BORRACHA MÁGICA!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="NARIZ?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Seu cérebro NÃO deixa você ver o seu nariz! Mas ele tá aí. Fecha um olho!"),
    dict(tipo="fato", titulo="APARECEU!", desenho=c_contagem, fundo=((255, 180, 120), (190, 70, 50)),
         fala="Três, dois, um... apareceu? Com um olho só, ele surge bem do lado!"),
    dict(tipo="fato", titulo="O APAGADOR", desenho=c_editor, fundo=((140, 120, 240), (40, 25, 120)),
         fala="O cérebro junta os dois olhos e apaga o que nunca muda. Faz isso até com a roupa no seu corpo!"),
    dict(tipo="cta", titulo="NARIZ?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! E lembra..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "nariz_invisivel.mp4"))
