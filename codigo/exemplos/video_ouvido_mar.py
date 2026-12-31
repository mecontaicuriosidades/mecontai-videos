"""Faz o teste: põe a mão em concha no OUVIDO — aparece um "shhh" parecido com o MAR (CIÊNCIA BIZARRA #89).
Teste de OUVIDO, sozinho e sem objeto (só a mão), contagem 3-2-1, sem risco.
Fatos: o som "do mar" da concha não é o mar nem o sangue: é o barulho do ambiente entrando e ressoando (ecoando) na
cavidade; a mão em concha faz o mesmo efeito, e quanto mais barulho em volta, mais alto fica (Wikipedia "Seashell
resonance"; Live Science "Why do seashells sound like the ocean?"; Washington State University, Ask Dr. Universe
2016, "Why can you hear the ocean in a seashell?")."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #89"
F1 = (240, 120, 60); F2 = (120, 40, 20)
PELE = (240, 190, 150); PELE2 = (205, 145, 110); CAB = (230, 180, 60); MAR = (40, 150, 220); MAR2 = (130, 210, 250)
ONDA = (255, 255, 255)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def cabeca_perfil(d, cx, cy, s, T, mao=1.0):
    """Cabeça de perfil olhando pra esquerda, com a orelha à direita do rosto e a mão em concha atrás dela.
    Devolve (x, y) da orelha."""
    w = max(4, int(7 * s))
    d.rectangle([cx - 40 * s, cy + 150 * s, cx + 80 * s, cy + 330 * s], fill=PELE, outline=O, width=w)
    el(d, cx, cy, 190 * s, 210 * s, PELE, w)
    d.polygon([(cx - 185 * s, cy - 10 * s), (cx - 240 * s, cy + 40 * s), (cx - 180 * s, cy + 60 * s)], fill=PELE, outline=O)
    d.chord([cx - 200 * s, cy - 230 * s, cx + 210 * s, cy + 80 * s], 190, 360, fill=CAB, outline=O, width=w)
    d.pieslice([cx - 20 * s, cy - 220 * s, cx + 220 * s, cy + 160 * s], 270, 90, fill=CAB, outline=O, width=w)
    el(d, cx - 110 * s, cy - 20 * s, 14 * s, 16 * s, O, 0)
    d.arc([cx - 170 * s, cy + 70 * s, cx - 90 * s, cy + 120 * s], 20, 120, fill=O, width=w)
    ox, oy = cx + 40 * s, cy + 10 * s
    el(d, ox, oy, 38 * s, 55 * s, PELE2, w)
    el(d, ox, oy + 5 * s, 15 * s, 25 * s, (170, 100, 80), 0)
    if mao > .02:
        # mão em concha: palma curva em volta da orelha (")"), dedos por cima e antebraço descendo
        mx, my = ox + 25 * s, oy
        box = [mx - 95 * s, my - 120 * s, mx + 95 * s, my + 120 * s]
        d.arc(box, -75, 75, fill=O, width=int(56 * s))
        d.arc(box, -75, 75, fill=PELE2, width=int(42 * s))
        for i in range(4):
            a = math.radians(-70 + i * 14)
            fx, fy = mx + math.cos(a) * 95 * s, my + math.sin(a) * 120 * s
            el(d, fx - 6 * s, fy - 4 * s, 16 * s, 12 * s, PELE2, max(2, w - 4))
        d.line([(mx + 90 * s, my + 60 * s), (mx + 170 * s, my + 340 * s * mao)], fill=O, width=int(70 * s))
        d.line([(mx + 90 * s, my + 60 * s), (mx + 170 * s, my + 340 * s * mao)], fill=PELE2, width=int(56 * s))
    return ox, oy


def ondas_som(d, x, y, r0, T, cor=ONDA, n=3, ang=0, w=8):
    for i in range(n):
        u = (T * .9 + i / n) % 1
        r = r0 * (.4 + u)
        d.arc([x - r, y - r, x + r, y + r], math.degrees(ang) - 35, math.degrees(ang) + 35, fill=cor, width=w)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    ox, oy = cabeca_perfil(d, 480, 880, 1.0, T)
    ondas_som(d, ox + 150, oy, 170, T, MAR2, 3, 0)
    if label:
        k = pop(min(1, max(0, t - .4) / .5))
        if k > .05:
            seta(d, 900, 650, ox + 110, oy - 90, AMARELO, 12)
            rotulo(d, 820, 590, "MÃO EM CONCHA", int(48 * k) + 1, AMARELO)
        k = pop(min(1, max(0, t - 1.2) / .5))
        if k > .05: rotulo(d, 540, 1250, "E ESCUTA...", int(52 * k) + 1, AMARELO)


def mar(d, y0, T, amp=30):
    pts = [(x, y0 + math.sin(x / 70 + T * 2) * amp) for x in range(0, 1081, 20)]
    d.polygon(pts + [(1080, 1300), (0, 1300)], fill=MAR, outline=None)
    d.line(pts, fill=MAR2, width=10)
    pts2 = [(x, y0 + 90 + math.sin(x / 55 - T * 2.5) * amp * .7) for x in range(0, 1081, 20)]
    d.line(pts2, fill=MAR2, width=8)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    mar(d, 1000, T)
    ox, oy = cabeca_perfil(d, 520, 760, .8, T)
    ondas_som(d, ox + 130, oy, 150, T, ONDA, 3, 0)
    k = pop(min(1, max(0, u - .2) / .4))
    if k > .05: rotulo(d, 540, 540, "SHHHHHH...", int(66 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, u - 1.4) / .4))
    if k > .05: rotulo(d, 540, 1150, "PARECE O MAR!", int(58 * k) + 1, AMARELO)


def carro(d, cx, cy, s):
    w = max(4, int(6 * s))
    d.rounded_rectangle([cx - 90 * s, cy - 30 * s, cx + 90 * s, cy + 30 * s], radius=int(15 * s), fill=(230, 60, 60), outline=O, width=w)
    d.rounded_rectangle([cx - 50 * s, cy - 70 * s, cx + 40 * s, cy - 25 * s], radius=int(12 * s), fill=(180, 220, 255), outline=O, width=w)
    for dx in (-50, 50): el(d, cx + dx * s, cy + 32 * s, 22 * s, 22 * s, (40, 40, 40), w)


def ventilador(d, cx, cy, s, T):
    w = max(4, int(6 * s))
    d.line([(cx, cy), (cx, cy + 140 * s)], fill=O, width=int(14 * s))
    for i in range(3):
        a = T * 8 + i * 2 * math.pi / 3
        el(d, cx + math.cos(a) * 45 * s, cy + math.sin(a) * 45 * s, 34 * s, 20 * s, (120, 200, 255), w)
    el(d, cx, cy, 14 * s, 14 * s, (200, 200, 200), w)


def c_ambiente(d, img, t, T):
    selo(d)
    carro(d, 190, 720, 1.0)
    ventilador(d, 200, 1000, .9, T)
    ox, oy = cabeca_perfil(d, 700, 860, .75, T)
    k = min(1, max(0, t - .5) / 1.0)
    if k > 0:
        for (sx, sy) in ((290, 700), (260, 980)):
            for i in range(3):
                u = (T * .8 + i / 3) % 1
                x, y = sx + (ox + 60 - sx) * u, sy + (oy - sy) * u
                d.arc([x - 30, y - 30, x + 30, y + 30], -40, 40, fill=ONDA, width=8)
    k1 = pop(min(1, max(0, t - .2) / .4))
    if k1 > .05: rotulo(d, 540, 540, "NÃO É O MAR...", int(58 * k1) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 1.8) / .4))
    if k2 > .05: rotulo(d, 270, 1190, "BARULHO EM VOLTA", int(42 * k2) + 1, CIANO)
    k3 = pop(min(1, max(0, t - 3.2) / .4))
    if k3 > .05: rotulo(d, 780, 1190, "ECOA NA MÃO", int(42 * k3) + 1, AMARELO)
    k4 = pop(min(1, max(0, t - 4.8) / .4))
    if k4 > .05: rotulo(d, 540, 640, "PRAIA DE BOLSO!", int(52 * k4) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="O MAR?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: põe a mão em concha no ouvido, e escuta bem."),
    dict(tipo="fato", titulo="OUVIU?", desenho=c_contagem, fundo=((200, 240, 255), (90, 170, 230)),
         fala="Três, dois, um... ouviu um shhhh? Parece o barulho do mar, igual na conchinha da praia!"),
    dict(tipo="fato", titulo="O SEGREDO", desenho=c_ambiente, fundo=((70, 50, 130), (20, 15, 55)),
         fala="Mas não é o mar, nem o seu sangue: é o barulho em volta, ecoando na sua mão. Quanto mais barulho, mais alto! Praia de bolso!"),
    dict(tipo="cta", titulo="O MAR?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não ouviu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "ouvido_mar.mp4"))
