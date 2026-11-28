"""Beija-flor, Parte 1 (BICHOS INSANOS #13). Formato v3 + ESTRATÉGIA DA SEMANA 23/11
(20–28 s, fato chocante no 1º segundo, 1 frase de opinião da MAIA). Convite sem a palavra proibida.
Fatos (Lasiewski 1964/1967; Smithsonian's National Zoo; Audubon; Cornell All About Birds): o coração de
beija-flores pequenos chega a ~1.200 batidas por minuto em atividade (até ~1.260 medidas); as asas batem de
~50 a ~80 vezes por segundo nas espécies pequenas; eles pairam parados no ar e são as únicas aves que voam de ré
de forma sustentada; bebem néctar o dia todo e podem tomar mais que o próprio peso por dia."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, contador, O
import idioma

SERIE = "BICHOS INSANOS #13"
VERDE = (40, 170, 110); VERDE2 = (20, 110, 80); GARGANTA = (230, 40, 90)
BICO = (40, 35, 35); ASA = (190, 235, 255); FLOR = (255, 90, 160); FLOR2 = (255, 170, 210)
CEU1 = (40, 120, 150); CEU2 = (10, 35, 55)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def beija_flor(d, cx, cy, s=1.0, T=0.0, lado=1, asas=True, olho_fechado=False):
    """Beija-flor de lado, bico comprido. lado=1 olha pra direita. Asas em borrão (contornos)."""
    L = lado
    # cauda
    d.polygon([(cx - 90 * s * L, cy + 10 * s), (cx - 190 * s * L, cy + 70 * s), (cx - 170 * s * L, cy + 5 * s)],
              fill=VERDE2, outline=O)
    # corpo
    d.ellipse([cx - 110 * s, cy - 45 * s, cx + 90 * s, cy + 60 * s], fill=VERDE, outline=O, width=max(3, int(6 * s)))
    # cabeça + garganta
    hx = cx + 90 * s * L
    d.ellipse([hx - 55 * s, cy - 75 * s, hx + 55 * s, cy + 25 * s], fill=VERDE, outline=O, width=max(3, int(6 * s)))
    d.chord([hx - 50 * s, cy - 40 * s, hx + 50 * s, cy + 22 * s], 0, 180, fill=GARGANTA)
    # bico
    bx = hx + 45 * s * L
    d.polygon([(bx, cy - 32 * s), (bx + 190 * s * L, cy - 22 * s), (bx, cy - 14 * s)], fill=BICO)
    # olho
    ex, ey = hx + 15 * s * L, cy - 40 * s
    if olho_fechado:
        d.arc([ex - 12 * s, ey - 8 * s, ex + 12 * s, ey + 10 * s], 10, 170, fill=O, width=max(2, int(5 * s)))
    else:
        d.ellipse([ex - 12 * s, ey - 12 * s, ex + 12 * s, ey + 12 * s], fill=(255, 255, 255), outline=O, width=3)
        d.ellipse([ex - 6 * s + 3 * s * L, ey - 6 * s, ex + 6 * s + 3 * s * L, ey + 6 * s], fill=O)
    if asas:
        # asa em borrão: vários contornos em leque que mudam de ângulo bem rápido
        ang0 = math.sin(T * 40) * 0.9
        for k in range(5):
            a = -1.6 + ang0 * 0.6 + (k - 2) * 0.35
            px = cx - 10 * s * L + math.cos(a) * 170 * s * L
            py = cy - 20 * s + math.sin(a) * 170 * s
            d.line([(cx - 10 * s * L, cy - 20 * s), (px, py)], fill=ASA, width=max(2, int(5 * s)))
        d.arc([cx - 180 * s, cy - 200 * s, cx + 160 * s, cy + 60 * s], 200, 340, fill=ASA, width=max(2, int(6 * s)))


def coracao(d, cx, cy, r, T, bpm=20.0, cor=(235, 45, 70)):
    """Coração que pulsa (bpm = pulsos por segundo da animação)."""
    k = 1 + 0.18 * max(0, math.sin(T * bpm))
    rr = r * k
    d.ellipse([cx - rr, cy - rr * 0.9, cx, cy + rr * 0.1], fill=cor, outline=O, width=6)
    d.ellipse([cx, cy - rr * 0.9, cx + rr, cy + rr * 0.1], fill=cor, outline=O, width=6)
    d.polygon([(cx - rr * 0.97, cy - rr * 0.25), (cx + rr * 0.97, cy - rr * 0.25), (cx, cy + rr)], fill=cor, outline=O)
    d.ellipse([cx - rr * 0.95, cy - rr * 0.85, cx - rr * 0.05, cy + rr * 0.05], fill=cor)
    d.ellipse([cx + rr * 0.05, cy - rr * 0.85, cx + rr * 0.95, cy + rr * 0.05], fill=cor)


def flor(d, cx, cy, s=1.0, T=0.0):
    d.line([(cx, cy), (cx + 10 * s, cy + 260 * s)], fill=(60, 140, 60), width=max(4, int(10 * s)))
    for i in range(5):
        a = i / 5 * 6.283 + math.sin(T) * 0.05
        px, py = cx + math.cos(a) * 45 * s, cy + math.sin(a) * 45 * s
        d.ellipse([px - 40 * s, py - 40 * s, px + 40 * s, py + 40 * s], fill=FLOR, outline=O, width=4)
    d.ellipse([cx - 25 * s, cy - 25 * s, cx + 25 * s, cy + 25 * s], fill=AMARELO, outline=O, width=4)


def g_coracao(d, img, t, T, label=True):
    etiqueta(d)
    beija_flor(d, 620, 820 + math.sin(T * 3) * 10, 1.25, T)
    coracao(d, 600, 1090, 75, T, bpm=40)
    if label:
        contador(d, 860, 1090, 1200, t, 1.2, 96, "", (255, 255, 255))
        kk = pop(min(1, max(0, t - 0.6) / 0.5))
        if kk > 0.05:
            rotulo(d, 860, 1190, "POR MINUTO", int(44 * kk) + 1, AMARELO)


def c_asas(d, img, t, T):
    selo(d)
    d.ellipse([200, 560, 880, 1180], outline=CIANO, width=10)
    beija_flor(d, 520, 880, 1.6, T * 1.5)
    contador(d, 330, 1235, 80, t, 1.2, 80, "x", AMARELO)
    kk = pop(min(1, max(0, t - 1.0) / 0.5))
    if kk > 0.05:
        rotulo(d, 650, 1235, "POR SEGUNDO", int(48 * kk) + 1, (255, 255, 255))


def c_re(d, img, t, T):
    selo(d)
    # voa de ré: o pássaro anda pra trás, afastando-se da flor
    flor(d, 850, 760, 1.1, T)
    k = ease(t / 2.2)
    x = 600 - 240 * k
    beija_flor(d, x, 760, 1.0, T, lado=1)
    seta(d, 560, 1000, 260, 1000, AMARELO, 14)
    kk = pop(min(1, max(0, t - 0.5) / 0.5))
    if kk > 0.05:
        rotulo(d, 420, 1080, "VOA DE RÉ!", int(64 * kk) + 1, AMARELO)
        rotulo(d, 540, 1180, "E PARA NO AR", int(44 * kk) + 1, CIANO)


def c_nectar(d, img, t, T):
    selo(d)
    # balança: beija-flor de um lado, gotas de néctar do outro (que descem)
    k = ease(t / 1.5)
    inc = -0.12 * k
    cx, cy = 540, 1000
    x1, y1 = cx - 300, cy + math.sin(inc) * -300
    x2, y2 = cx + 300, cy + math.sin(inc) * 300
    d.polygon([(cx - 40, cy + 200), (cx + 40, cy + 200), (cx, cy)], fill=(150, 150, 170), outline=O)
    d.line([(x1, y1), (x2, y2)], fill=(210, 210, 230), width=12)
    d.rectangle([x1 - 120, y1, x1 + 120, y1 + 20], fill=(210, 210, 230), outline=O, width=4)
    d.rectangle([x2 - 120, y2, x2 + 120, y2 + 20], fill=(210, 210, 230), outline=O, width=4)
    beija_flor(d, x1 - 20, y1 - 80, 0.6, T, asas=False)
    for i in range(6):
        gx = x2 - 80 + (i % 3) * 80
        gy = y2 - 45 - (i // 3) * 70
        d.ellipse([gx - 30, gy - 35, gx + 30, gy + 30], fill=FLOR2, outline=O, width=4)
    kk = pop(min(1, max(0, t - 0.8) / 0.5))
    if kk > 0.05:
        rotulo(d, x2, y2 - 220, "NÉCTAR", int(50 * kk) + 1, FLOR2)
        rotulo(d, 540, 640, "MAIS QUE O PRÓPRIO PESO", int(42 * kk) + 1, AMARELO)
        rotulo(d, 540, 700, "TODO DIA", int(42 * kk) + 1, (255, 255, 255))


def c_cta(d, img, t, T):
    g_coracao(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="TUM-TUM!", titulo_y=400, desenho=g_coracao, fundo=(CEU1, CEU2),
         fala="Esse passarinho tem o coração batendo mil e duzentas vezes por minuto! E o fim é o mais louco."),
    dict(tipo="fato", titulo="80 POR SEGUNDO", desenho=c_asas, fundo=((30, 90, 70), (8, 25, 20)),
         fala="É o beija-flor. Segue a Maia, que tem mais: as asas batem oitenta vezes por segundo."),
    dict(tipo="fato", titulo="SEDE INFINITA", desenho=c_nectar, fundo=((90, 40, 80), (25, 10, 25)),
         fala="Pra aguentar, ele bebe néctar o dia inteiro: mais que o próprio peso!"),
    dict(tipo="fato", titulo="MARCHA À RÉ", desenho=c_re, fundo=((40, 70, 120), (10, 18, 35)),
         fala="E ele para no ar e voa de ré. Um helicóptero de pena!"),
    dict(tipo="cta", titulo="TUM-TUM!", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520, desenho=c_cta,
         fundo=(CEU1, CEU2),
         fala="À noite, ele quase apaga: segue a Maia pra ver a parte dois às seis da tarde! Porque esse passarinho..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "beija_flor_p1.mp4"))
