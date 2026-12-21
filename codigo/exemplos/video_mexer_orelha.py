"""Você TEM? Mexer as orelhas sem usar a mão (CIÊNCIA BIZARRA #58). Gancho "VOCÊ TEM?" da estratégia de 21/12: sozinho, sem objeto,
contagem 3-2-1, sem risco. Fatos: cerca de 1 em cada 5 pessoas consegue mexer as orelhas (estudo de 1995 com 442 pessoas: ~22%
mexiam uma orelha e ~18% as duas — via Popular Science "Why can some people wiggle their ears?"); os músculos auriculares são
vestigiais, herança de ancestrais que viravam as orelhas na direção do som; e mesmo hoje eles se ativam um pouquinho quando um
som chama a atenção (Strauss et al., eLife 2020; ScienceAlert "Our Ears Still Try to Swivel Around to Hear Better")."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #58"
F1 = (110, 210, 170); F2 = (20, 90, 80)
PELES = [(240, 195, 160), (195, 140, 100), (130, 85, 60), (225, 175, 140), (170, 115, 80)]
CABS = [(70, 45, 30), (30, 25, 25), (20, 20, 20), (200, 140, 60), (90, 50, 30)]
MUSC = (230, 80, 90)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def orelha(d, x, y, s, lado, pele, mus=False):
    w = max(4, int(7 * s))
    el(d, x, y, 34 * s, 56 * s, pele, w)
    d.arc([x - 18 * s, y - 34 * s, x + 18 * s, y + 30 * s], 90 + lado * 90 - 80, 90 + lado * 90 + 80, fill=O, width=max(3, w - 2))
    if mus:  # os 3 musculinhos em volta da orelha (de cima, da frente e de trás)
        for (dx, dy, ang) in ((lado * 20, -78, 0), (lado * 62, 10, 90)):
            cx, cy = x + dx * s, y + dy * s
            if ang == 0: el(d, cx, cy, 40 * s, 14 * s, MUSC, 4)
            else: el(d, cx, cy, 14 * s, 36 * s, MUSC, 4)


def rosto(d, cx, cy, s, T, mexe=0.0, i=0, mus=False, olhos_lado=0):
    """Rosto de frente; mexe 0..1 = quanto as orelhas sobem e descem."""
    w = max(5, int(8 * s)); pele = PELES[i % 5]; cab = CABS[i % 5]
    sob = 22 * s * mexe * math.sin(T * 14)
    for sx in (-1, 1): orelha(d, cx + sx * 140 * s, cy + 6 * s - abs(sob), s, sx, pele, False)
    el(d, cx, cy, 132 * s, 150 * s, pele, w)
    d.chord([cx - 134 * s, cy - 152 * s, cx + 134 * s, cy - 10 * s], 180, 360, fill=cab, outline=O, width=w)
    if mus:
        for sx in (-1, 1): orelha(d, cx + sx * 140 * s, cy + 6 * s - abs(sob), s, sx, pele, True)
    for sx in (-1, 1):
        ex, ey = cx + sx * 50 * s, cy + 4 * s
        if T % 3.2 < .12: d.line([(ex - 20 * s, ey), (ex + 20 * s, ey)], fill=O, width=w)
        else:
            el(d, ex, ey, 22 * s, 26 * s, (255, 255, 255), max(3, w - 3))
            el(d, ex + olhos_lado * 8 * s, ey + 4 * s, 10 * s, 12 * s, O, 0)
        d.line([(ex - 26 * s, ey - 42 * s - abs(sob) * .6), (ex + 24 * s, ey - 46 * s - abs(sob) * .6)], fill=O, width=w)
    d.arc([cx - 14 * s, cy + 26 * s, cx + 14 * s, cy + 56 * s], 20, 160, fill=O, width=max(3, w - 3))
    d.arc([cx - 40 * s, cy + 66 * s, cx + 40 * s, cy + 104 * s], 15, 165, fill=O, width=w)


def tracos(d, x, y, T, lado):
    for k in range(3):
        a = (k - 1) * 18 + 5 * math.sin(T * 14 + k)
        r0, r1 = 50, 90
        c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
        d.line([(x + lado * r0 * c, y + r0 * s_), (x + lado * r1 * c, y + r1 * s_)], fill=(255, 255, 255), width=8)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    mexe = 1.0 if (T % 2.0) < 1.2 else 0.0
    rosto(d, 540, 890, 1.55, T, mexe=mexe)
    if mexe:
        for sx in (-1, 1): tracos(d, 540 + sx * 300, 860, T, sx)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1238, "SEM USAR A MÃO!", int(60 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    pos = [(220, 700), (540, 700), (860, 700), (380, 1010), (700, 1010)]
    for j, (x, y) in enumerate(pos):
        rosto(d, x, y, .62, T + j * .7, mexe=1.0 if j == 2 else 0.0, i=j)
    k = pop(min(1, u / .4))
    if k > .05:
        d.rounded_rectangle([860 - 150, 700 - 140, 860 + 150, 700 + 140], radius=30, outline=AMARELO, width=int(12 * k) + 1)
        rotulo(d, 860, 530, "MEXE!", int(52 * k) + 1, AMARELO)
    k = pop(min(1, max(0, u - .6) / .4))
    if k > .05: rotulo(d, 540, 1238, "SÓ 1 EM CADA 5!", int(60 * k) + 1, AMARELO)


def ondas(d, x, y, T, lado):
    for j in range(3):
        r = 30 + ((T * 140 + j * 45) % 135)
        a0, a1 = (140, 220) if lado == 1 else (-40, 40)
        d.arc([x - r, y - r, x + r, y + r], a0, a1, fill=(255, 240, 150), width=8)


def c_motivo(d, img, t, T):
    selo(d)
    rosto(d, 540, 850, 1.3, T, mexe=.25 if t > 1.8 else 0.0, mus=True, olhos_lado=1 if t > 1.8 else 0)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05:
        rotulo(d, 540, 560, "MÚSCULOS DA ORELHA", int(48 * k) + 1, (255, 190, 200))
        seta(d, 400, 600, 370, 690, (255, 190, 200), 10)
    if t > 1.8:
        ondas(d, 1010, 860, T, 1)
        k = pop(min(1, (t - 1.8) / .4))
        rotulo(d, 930, 1080, "SOM!", int(52 * k) + 1, (255, 240, 150))
        k = pop(min(1, max(0, t - 2.4) / .4))
        if k > .05: rotulo(d, 540, 1238, "AINDA TENTAM VIRAR!", int(56 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ORELHAS?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Você consegue mexer as orelhas? Tenta agora, sem usar a mão!"),
    dict(tipo="fato", titulo="MEXEU?", desenho=c_contagem, fundo=((255, 190, 110), (180, 80, 40)),
         fala="Três, dois, um... mexeu? Só uma em cada cinco pessoas consegue!"),
    dict(tipo="fato", titulo="HERANÇA", desenho=c_motivo, fundo=((120, 140, 240), (30, 30, 110)),
         fala="São músculos de ancestrais que viravam a orelha. E eles ainda se ativam quando um som chama sua atenção!"),
    dict(tipo="cta", titulo="ORELHAS?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! E aí..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "mexer_orelha.mp4"))
