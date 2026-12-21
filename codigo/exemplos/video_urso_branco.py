"""IMPOSSÍVEL: tenta NÃO pensar num urso branco (CIÊNCIA BIZARRA #59). Gancho "IMPOSSÍVEL" da estratégia de 21/12: sozinho, sem
objeto, contagem 3-2-1, sem risco. Fatos: no estudo de Daniel Wegner e colegas (Journal of Personality and Social Psychology,
1987, "Paradoxical effects of thought suppression"), quem tentou não pensar num urso branco por 5 minutos pensou nele mais de
uma vez por minuto (tocando um sino a cada vez), e quem depois foi liberado para pensar pensou ainda mais (efeito rebote);
APA Monitor 2011 "Suppressing the 'white bears'"; Scientific American "Of polar bears and consciousness". O vídeo diz "quase
impossível"/"seu cérebro não deixa" no sentido do estudo (ninguém conseguiu zerar), sem prometer nada sobre saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_urso_polar import urso, cara_urso

SERIE = "CIÊNCIA BIZARRA #59"
F1 = (240, 110, 130); F2 = (110, 20, 60)
PELE = (240, 195, 160); CAB = (60, 40, 30)
VERM = (235, 60, 60)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def proibido(d, cx, cy, r, k=1.0):
    r = r * k
    d.ellipse([cx - r - 10, cy - r - 10, cx + r + 10, cy + r + 10], outline=O, width=int(r * .2) + 20)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=VERM, width=int(r * .2))
    a = math.radians(45); dx, dy = math.cos(a) * r * .92, math.sin(a) * r * .92
    d.line([(cx - dx, cy - dy), (cx + dx, cy + dy)], fill=O, width=int(r * .2) + 16)
    d.line([(cx - dx, cy - dy), (cx + dx, cy + dy)], fill=VERM, width=int(r * .2))


def cabeca(d, cx, cy, s, T, esforco=False):
    """Pessoa de perfil olhando pra direita, com cara de esforço."""
    w = max(5, int(8 * s))
    el(d, cx, cy, 120 * s, 140 * s, PELE, w)
    d.chord([cx - 124 * s, cy - 144 * s, cx + 110 * s, cy + 10 * s], 160, 360, fill=CAB, outline=O, width=w)
    el(d, cx - 70 * s, cy + 10 * s, 24 * s, 34 * s, PELE, max(3, w - 2))
    d.polygon([(cx + 112 * s, cy + 6 * s), (cx + 150 * s, cy + 40 * s), (cx + 112 * s, cy + 50 * s)], fill=PELE, outline=O)
    ex, ey = cx + 60 * s, cy - 10 * s
    if esforco:
        d.line([(ex - 22 * s, ey - 8 * s), (ex, ey + 4 * s), (ex + 22 * s, ey - 8 * s)], fill=O, width=w, joint="curve")
        d.line([(ex - 30 * s, ey - 40 * s), (ex + 26 * s, ey - 28 * s)], fill=O, width=w)
        for k in range(2): el(d, cx - 20 * s + k * 26 * s, cy - 70 * s + 6 * math.sin(T * 8 + k) * s, 8 * s, 12 * s, (150, 220, 255), 3)
    else:
        el(d, ex, ey, 14 * s, 17 * s, O, 0)
    d.line([(cx + 60 * s, cy + 80 * s), (cx + 104 * s, cy + 74 * s)], fill=O, width=w)


def bolha(d, x, y, r, cor=(255, 255, 255)):
    el(d, x, y, r * 1.25, r, cor, 8)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    urso(d, 540, 1000, .62, T)
    k = 1.0 if not label else pop(min(1, max(0, t - .1) / .5))
    proibido(d, 540, 860, 280, k)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 540, 1238, "NÃO PENSE NO URSO!", int(60 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    cabeca(d, 330, 1020, 1.1, T, esforco=True)
    for j, (x, y, r) in enumerate(((480, 840, 18), (540, 780, 28))):
        bolha(d, x, y, r)
    k = pop(min(1, u / .4))
    if k > .05:
        bolha(d, 720, 650, 170 * k)
        cara_urso(d, 720, 660, .68 * k, T)
    n = int(u / .55)
    for j in range(min(n, 4)):  # urso volta de novo e de novo
        x = 160 + j * 250 if j < 2 else 860
        y = 520 if j < 2 else 900 + (j - 2) * 0
        if j >= 2: x, y = (880, 1000) if j == 2 else (180, 600)
        cara_urso(d, x, y, .28, T + j)
    k = pop(min(1, max(0, u - .8) / .4))
    if k > .05: rotulo(d, 540, 1238, "VOLTOU, NÉ?", int(62 * k) + 1, AMARELO)


def sino(d, x, y, s, T, toca=False):
    a = 12 * math.sin(T * 20) if toca else 0
    d.polygon([(x - 70 * s, y + 60 * s), (x - 52 * s + a, y - 50 * s), (x, y - 80 * s), (x + 52 * s + a, y - 50 * s), (x + 70 * s, y + 60 * s)],
              fill=(255, 205, 60), outline=O)
    d.line([(x - 70 * s, y + 60 * s), (x - 52 * s + a, y - 50 * s), (x, y - 80 * s), (x + 52 * s + a, y - 50 * s), (x + 70 * s, y + 60 * s), (x - 70 * s, y + 60 * s)], fill=O, width=8)
    el(d, x + a * .5, y + 70 * s, 18 * s, 18 * s, (200, 150, 40), 6)
    if toca:
        for sx in (-1, 1): d.arc([x - 120 * s, y - 60 * s, x + 120 * s, y + 80 * s], 90 - sx * 60 - 20, 90 - sx * 60 + 20, fill=(255, 255, 255), width=7)


def c_estudo(d, img, t, T):
    selo(d)
    rotulo(d, 540, 560, "1987", 80, (255, 255, 255), traduzir=False)
    toca = (T % .9) < .35
    sino(d, 300, 820, 1.4, T, toca)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05:
        rotulo(d, 300, 1010, "PENSOU? TOCA!", int(46 * k) + 1, (255, 240, 180))
    k = pop(min(1, max(0, t - 1.2) / .4))
    if k > .05:
        d.rounded_rectangle([600, 700, 980, 960], radius=30, fill=(255, 248, 232), outline=O, width=8)
        rotulo(d, 790, 790, "+1", int(90 * k) + 1, VERM, traduzir=False)
        rotulo(d, 790, 890, "POR MINUTO", int(44 * k) + 1, (255, 220, 120))
    k = pop(min(1, max(0, t - 2.4) / .4))
    if k > .05: rotulo(d, 540, 1238, "CÉREBRO DO CONTRA!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="NEM PENSA!", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Seu cérebro NÃO deixa você fazer isso: não pense num urso branco!"),
    dict(tipo="fato", titulo="PENSOU?", desenho=c_contagem, fundo=((120, 200, 255), (30, 70, 150)),
         fala="Três, dois, um... pensou nele, né? Quanto mais tenta, mais ele volta!"),
    dict(tipo="fato", titulo="O ESTUDO", desenho=c_estudo, fundo=((255, 180, 90), (150, 60, 20)),
         fala="Num estudo, quem tentou não pensar no urso pensou nele mais de uma vez por minuto!"),
    dict(tipo="cta", titulo="NEM PENSA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Esqueceu o urso? Hum..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "urso_branco.mp4"))
