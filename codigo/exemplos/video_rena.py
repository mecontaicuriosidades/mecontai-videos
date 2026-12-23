"""Rena: o olho muda de cor no inverno (BICHOS INSANOS #38). Vídeo ÚNICO do dia (sem Parte 1/2), "ADIVINHA" A ou B.
A = rena, B = coruja-das-neves. Resposta certa: A.
Fatos: o tapete refletor do olho da rena (tapetum lucidum) é dourado no verão e azul-escuro no inverno; no escuro do
inverno a pupila fica dilatada, a pressão no olho aumenta, as fibras de colágeno do tapete se apertam e passam a refletir
azul, o que ajuda a enxergar na penumbra (Stokkan et al., Proceedings of the Royal Society B, 2013; University College
London e Universidade de Tromsø; National Geographic, 29/10/2013). A rena enxerga ultravioleta (~320–350 nm) e, na neve,
que reflete UV, o líquen que ela come absorve UV e aparece escuro (Hogg et al., Journal of Experimental Biology, 2011;
American Museum of Natural History)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_cavalo_marinho_p1 import cartao

SERIE = "BICHOS INSANOS #38"
PELO = (150, 100, 65); PELO2 = (210, 175, 135); CHIFRE = (225, 205, 160); NARIZ = (60, 40, 35)
CORUJA = (250, 250, 250); CORUJA2 = (60, 60, 70)
OURO = (255, 190, 40); AZUL = (40, 120, 255)
NEVE = (240, 248, 255); NEVE2 = (200, 215, 235); LIQ = (130, 160, 90)
F1 = (60, 90, 170); F2 = (10, 20, 60)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def galhada(d, x, y, s, lado, w):
    """Chifre ramificado saindo de (x, y)."""
    pts = [(x, y), (x + lado * 30 * s, y - 90 * s), (x + lado * 10 * s, y - 180 * s)]
    d.line(pts, fill=O, width=w + 8, joint="curve"); d.line(pts, fill=CHIFRE, width=w, joint="curve")
    for (a, b, c2, e) in ((x + lado * 22 * s, y - 60 * s, x + lado * 85 * s, y - 95 * s),
                          (x + lado * 28 * s, y - 120 * s, x + lado * 90 * s, y - 175 * s),
                          (x + lado * 16 * s, y - 160 * s, x - lado * 30 * s, y - 215 * s)):
        d.line([(a, b), (c2, e)], fill=O, width=w + 8); d.line([(a, b), (c2, e)], fill=CHIFRE, width=w)


def rena(d, cx, cy, s, T, olho=OURO, lado=1, come=0.0):
    """Rena de perfil; (cx, cy) = centro do corpo. come 0..1 abaixa a cabeça até o chão."""
    w = max(5, int(8 * s)); L = lado
    for k, dx in enumerate((-110, -60, 70, 120)):  # pernas
        x = cx + L * dx * s; sw = 10 * math.sin(T * 3 + k) * s * 0
        d.rounded_rectangle([x - 16 * s, cy + 30 * s, x + 16 * s, cy + 190 * s], radius=int(12 * s), fill=PELO, outline=O, width=w)
        d.rectangle([x - 16 * s, cy + 170 * s, x + 16 * s, cy + 192 * s], fill=NARIZ, outline=O, width=max(3, w - 3))
    el(d, cx, cy, 175 * s, 85 * s, PELO, w)
    el(d, cx + L * 10 * s, cy + 35 * s, 120 * s, 40 * s, PELO2, 0)  # barriga clara
    el(d, cx - L * 170 * s, cy - 40 * s, 22 * s, 16 * s, PELO2, max(3, w - 3))  # rabinho
    # pescoço e cabeça
    p = ease(max(0, min(1, come)))
    nx, ny = cx + L * 150 * s, cy - 40 * s
    hx = cx + L * (225 + 30 * p) * s; hy = cy - (150 - 260 * p) * s + 4 * math.sin(T * 2) * s
    d.line([(nx, ny), (hx - L * 10 * s, hy + 20 * s)], fill=O, width=int(88 * s))
    d.line([(nx, ny), (hx - L * 10 * s, hy + 20 * s)], fill=PELO, width=int(72 * s))
    el(d, nx + L * 20 * s, ny + 10 * s, 40 * s, 50 * s, (245, 240, 230), 0)  # juba clara
    galhada(d, hx - L * 20 * s, hy - 40 * s, s, L, w)
    galhada(d, hx - L * 45 * s, hy - 30 * s, s * .85, -L, w)
    el(d, hx, hy, 62 * s, 48 * s, PELO, w)
    el(d, hx + L * 55 * s, hy + 12 * s, 40 * s, 32 * s, PELO, w)  # focinho
    el(d, hx + L * 85 * s, hy + 6 * s, 14 * s, 12 * s, NARIZ, 0)
    el(d, hx - L * 50 * s, hy - 30 * s, 14 * s, 26 * s, PELO2, max(3, w - 3))  # orelha
    ex, ey = hx + L * 8 * s, hy - 12 * s
    if T % 3.2 < .12: d.line([(ex - 13 * s, ey), (ex + 13 * s, ey)], fill=O, width=w)
    else:
        el(d, ex, ey, 15 * s, 15 * s, olho, max(3, w - 3)); el(d, ex, ey, 7 * s, 7 * s, O, 0)
        el(d, ex - 4 * s, ey - 5 * s, 3 * s, 3 * s, (255, 255, 255), 0)


def coruja(d, cx, cy, s, T):
    """Coruja-das-neves de frente; (cx, cy) = centro do corpo."""
    w = max(5, int(8 * s))
    el(d, cx, cy + 20 * s, 120 * s, 150 * s, CORUJA, w)
    for k in range(9):  # pintinhas pretas
        x = cx + (-70 + (k % 3) * 70) * s; y = cy + (20 + (k // 3) * 45) * s
        el(d, x, y, 10 * s, 6 * s, CORUJA2, 0)
    el(d, cx, cy - 110 * s, 105 * s, 90 * s, CORUJA, w)
    for sx in (-1, 1):
        ex = cx + sx * 42 * s; ey = cy - 115 * s
        if T % 2.7 < .12: d.line([(ex - 22 * s, ey), (ex + 22 * s, ey)], fill=O, width=w)
        else:
            el(d, ex, ey, 26 * s, 26 * s, (255, 215, 40), max(3, w - 3)); el(d, ex, ey, 12 * s, 12 * s, O, 0)
    d.polygon([(cx - 14 * s, cy - 92 * s), (cx + 14 * s, cy - 92 * s), (cx, cy - 66 * s)], fill=CORUJA2, outline=O)
    for sx in (-1, 1):
        d.line([(cx + sx * 28 * s, cy + 168 * s), (cx + sx * 28 * s, cy + 190 * s)], fill=CORUJA2, width=w)


def chao_neve(d, y):
    d.rectangle([0, y, 1080, 1920], fill=NEVE)
    d.line([(0, y), (1080, y)], fill=O, width=7)
    for k in range(7):
        x = 60 + k * 160
        d.arc([x - 60, y + 30 + (k % 2) * 40, x + 60, y + 70 + (k % 2) * 40], 200, 340, fill=NEVE2, width=6)


def flocos(d, T, n=14, y0=480, y1=1250):
    for k in range(n):
        x = (k * 173 + 40 * math.sin(T + k)) % 1080
        y = y0 + ((k * 97 + T * 70) % (y1 - y0))
        el(d, x, y, 7, 7, (255, 255, 255), 0)


def g_adivinha(d, img, t, T, label=True, resposta=0.0):
    etiqueta(d)
    flocos(d, T)
    cartao(d, 285, 870, "A", ok=True if resposta else None, k=resposta)
    d.rectangle([60, 1030, 510, 1130], fill=NEVE)
    rena(d, 260, 900, .62, T, olho=AZUL if (T % 2 < 1) else OURO)
    cartao(d, 795, 870, "B", ok=False if resposta else None, k=resposta)
    d.rectangle([570, 1030, 1020, 1130], fill=NEVE)
    coruja(d, 795, 900, .78, T)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 540, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def olhao(d, cx, cy, r, cor, T):
    """Olho grande da rena visto de perto, com o brilho do tapete refletor."""
    el(d, cx, cy, r * 1.35, r * .95, PELO, 9)
    el(d, cx, cy, r, r * .78, (30, 25, 25), 8)
    el(d, cx, cy, r * .72, r * .55, cor, 0)
    el(d, cx, cy, r * .3, r * .5, O, 0)
    el(d, cx - r * .35, cy - r * .3, r * .12, r * .12, (255, 255, 255), 0)


def c_resposta(d, img, t, T):
    selo(d)
    flocos(d, T, n=10)
    k = pop(min(1, max(0, t - .2) / .4))
    if k > .05: rotulo(d, 540, 560, "A RENA!", int(60 * k) + 1, (255, 240, 200))
    # verão dourado x inverno azul
    olhao(d, 290, 860, 150, OURO, T)
    k2 = ease(min(1, max(0, t - 1.4) / .8))
    olhao(d, 790, 860, 150, tuple(int(OURO[i] + (AZUL[i] - OURO[i]) * k2) for i in range(3)), T)
    rotulo(d, 290, 1060, "VERÃO", 54, OURO)
    if t > 1.2: rotulo(d, 790, 1060, "INVERNO", 54, (120, 180, 255))
    if t > 1.2: seta(d, 470, 860, 610, 860, AMARELO, 14)
    k = pop(min(1, max(0, t - 2.6) / .4))
    if k > .05: rotulo(d, 540, 1225, "OLHO DE INVERNO!", int(58 * k) + 1, AMARELO)


def c_uv(d, img, t, T):
    selo(d)
    u = ease(min(1, max(0, t - 1.0) / .8))  # 0 = visão normal, 1 = visão UV
    y = 1000
    d.rectangle([0, y, 1080, 1920], fill=tuple(int(NEVE[i] + ((235, 225, 255)[i] - NEVE[i]) * u) for i in range(3)))
    d.line([(0, y), (1080, y)], fill=O, width=7)
    for k in range(5):  # tufos de líquen: verdinhos que viram manchas escuras na visão UV
        x = 140 + k * 200; yy = y + 70 + (k % 2) * 60
        cor = tuple(int(LIQ[i] + ((25, 20, 40)[i] - LIQ[i]) * u) for i in range(3))
        for j in range(5):
            el(d, x - 40 + j * 20, yy - (j % 2) * 18, 28, 22, cor, 5)
    rena(d, 360, 800, .85, T, olho=AZUL, come=.35 + .1 * math.sin(T * 2))
    k = pop(min(1, max(0, t - .2) / .4))
    if k > .05: rotulo(d, 540, 560, "VÊ ULTRAVIOLETA", int(54 * k) + 1, (215, 190, 255))
    k = pop(min(1, max(0, t - 1.8) / .4))
    if k > .05:
        rotulo(d, 760, 1240, "LÍQUEN", int(52 * k) + 1, AMARELO)
        seta(d, 760, 1205, 760, 1140, AMARELO, 12)


def c_cta(d, img, t, T): g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="OLHO AZUL?", titulo_y=400, desenho=g_adivinha, fundo=(F1, F2),
         fala="Adivinha: qual desses bichos tem o olho que muda de cor no inverno? A ou B?"),
    dict(tipo="fato", titulo="É O A!", desenho=c_resposta, fundo=((255, 190, 120), (170, 70, 30)),
         fala="É o A! A rena: o olho dela é dourado no verão... e azul no inverno!"),
    dict(tipo="fato", titulo="OLHO UV", desenho=c_uv, fundo=((150, 120, 230), (40, 20, 100)),
         fala="E ela vê ultravioleta: na neve, o líquen que ela come aparece escurinho!"),
    dict(tipo="cta", titulo="OLHO AZUL?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "rena.mp4"))
