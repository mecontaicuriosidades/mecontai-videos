"""Pica-pau, Parte 2 (BICHOS INSANOS #23). ESTRATÉGIA DA SEMANA 07/12: abre com o fato mais forte da Parte 2, sem
recap, e só no fim "Parte um no canal". 15–20 s, opinião da MAIA, final em loop.
Fatos (American Bird Conservancy "The Amazing Secrets of Woodpecker Tongues"; Today I Found Out — red-bellied
woodpecker; CBC The Nature of Things "Why woodpeckers don't get concussions, a really weird tongue..."; A-Z Animals
"The bird whose tongue wraps around its brain"): a língua do pica-pau é sustentada pelo aparelho hioide, que, com a
língua recolhida, dá a volta por trás do crânio e passa por cima da cabeça; em algumas espécies (ex.: pica-pau-de-
barriga-vermelha) a língua estica quase 3 vezes o comprimento do bico; a ponta tem farpas (e saliva grudenta em várias
espécies) para fisgar larvas dentro da madeira. Importa desenhos de video_pica_pau_p1."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma
from video_pica_pau_p1 import (SERIE, selo, pica_pau, tronco, PRETO, BRANCO, VERMELHO, BICO, LINGUA,
                               CASCA, CASCA2, MADEIRA)

MATA1 = (60, 140, 90); MATA2 = (10, 40, 24)
OSSO = (245, 235, 215)


def etiqueta(d, parte="P2"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def cabeca_raiox(d, cx, cy, s, T, prog=1.0):
    """Cabeça grande de perfil (virada à direita) com a língua desenhada dando a volta no crânio."""
    w = max(4, int(8 * s))
    # corpo/pescoço embaixo da cabeça (para ler como pássaro)
    d.ellipse([cx - 260 * s, cy + 90 * s, cx + 120 * s, cy + 420 * s], fill=PRETO, outline=O, width=w)
    d.ellipse([cx - 40 * s, cy + 150 * s, cx + 100 * s, cy + 400 * s], fill=BRANCO)
    for k in range(4):
        d.line([(cx - 220 * s, cy + 200 * s + k * 45 * s), (cx - 90 * s, cy + 215 * s + k * 45 * s)], fill=BRANCO, width=int(14 * s))
    # cabeça
    d.ellipse([cx - 230 * s, cy - 210 * s, cx + 230 * s, cy + 210 * s], fill=PRETO, outline=O, width=w)
    # mancha vermelha da nuca
    d.ellipse([cx - 230 * s, cy - 200 * s, cx - 60 * s, cy - 60 * s], fill=VERMELHO, outline=O, width=w)
    # faixa branca
    d.line([(cx - 120 * s, cy + 70 * s), (cx + 180 * s, cy + 90 * s)], fill=BRANCO, width=int(40 * s))
    # crânio (raio-x)
    d.ellipse([cx - 150 * s, cy - 140 * s, cx + 130 * s, cy + 110 * s], outline=OSSO, width=int(10 * s))
    # bico
    d.polygon([(cx + 200 * s, cy - 50 * s), (cx + 470 * s, cy), (cx + 200 * s, cy + 50 * s)], fill=BICO, outline=O)
    d.line([(cx + 200 * s, cy - 50 * s), (cx + 470 * s, cy), (cx + 200 * s, cy + 50 * s)], fill=O, width=w)
    # olho
    ex, ey = cx + 90 * s, cy - 40 * s
    r = 30 * s
    d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=BRANCO, outline=O, width=w)
    d.ellipse([ex - r * 0.45, ey - r * 0.45, ex + r * 0.45, ey + r * 0.45], fill=O)
    # caminho da língua: base do bico -> por baixo do crânio -> nuca -> por cima -> testa
    pts = []
    for i in range(61):
        a = math.pi * 0.15 + (i / 60) * math.pi * 1.95  # de baixo-frente, girando por trás e por cima
        pts.append((cx - 10 * s + 185 * s * math.cos(a), cy - 15 * s + 170 * s * math.sin(a)))
    pts = [(cx + 210 * s, cy)] + pts
    n = max(2, int(len(pts) * prog))
    d.line(pts[:n], fill=O, width=int(28 * s))
    d.line(pts[:n], fill=LINGUA, width=int(16 * s))
    hx, hy = pts[n - 1]
    pulso = 6 * s * (1 + math.sin(T * 6))
    d.ellipse([hx - 14 * s - pulso, hy - 14 * s - pulso, hx + 14 * s + pulso, hy + 14 * s + pulso], fill=LINGUA, outline=O, width=3)


def g_lingua(d, img, t, T, label=True):
    etiqueta(d)
    prog = 0.25 + 0.75 * ease(min(1, t / 1.6)) if label else 1.0
    cabeca_raiox(d, 420, 770, 0.95, T, prog=prog)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 600, 1215, "EM VOLTA DO CRÂNIO", int(58 * k) + 1, AMARELO)


def c_estica(d, img, t, T):
    selo(d)
    tronco(d, 720, 1080, y0=500, buraco=(720, 856, 40))
    g = ease(min(1, max(0, t - 0.3) / 1.0))
    pica_pau(d, 250, 960, 1.1, T, bica=0.3, lingua=10 + 240 * g)
    # régua: bico x língua
    y = 1150
    x0 = 250 + (30 + 9 + 42) * 1.1
    d.line([(x0, y), (x0 + 85 * 1.1, y)], fill=(255, 255, 255), width=10)
    rotulo(d, x0 + 45, y - 45, "BICO", 34, (255, 255, 255))
    if g > 0.3:
        d.line([(x0 + 95, y), (x0 + 95 + 240 * 1.1 * g, y)], fill=LINGUA, width=10)
        rotulo(d, x0 + 95 + 130, y + 45, "QUASE 3x O BICO", 34, LINGUA)
    k = pop(min(1, max(0, t - 0.2) / 0.5))
    if k > 0.05:
        rotulo(d, 470, 620, "A LÍNGUA ESTICA", int(52 * k) + 1, AMARELO)


def c_farpa(d, img, t, T):
    selo(d)
    # corte da madeira com túnel e larva
    d.rounded_rectangle([60, 560, 1020, 1160], radius=40, fill=MADEIRA, outline=O, width=8)
    for i in range(6):
        d.arc([80, 600 + i * 90, 1000, 700 + i * 90], 190, 350, fill=(200, 155, 95), width=5)
    d.rounded_rectangle([60, 800, 900, 900], radius=50, fill=(70, 45, 25), outline=O, width=6)
    # larva
    lx = 760
    for i in range(6):
        x = lx + i * 26
        d.ellipse([x - 26, 822, x + 26, 878], fill=(250, 240, 200), outline=O, width=4)
    # língua entrando com farpas na ponta
    g = ease(min(1, t / 1.0))
    tip = 120 + (lx - 150) * g
    d.line([(60, 850), (tip, 850)], fill=O, width=30)
    d.line([(60, 850), (tip, 850)], fill=LINGUA, width=18)
    for k in range(5):
        bx = tip - k * 26
        d.line([(bx, 840), (bx - 22, 818)], fill=OSSO, width=6)
        d.line([(bx, 860), (bx - 22, 882)], fill=OSSO, width=6)
    d.polygon([(tip, 836), (tip + 40, 850), (tip, 864)], fill=LINGUA, outline=O)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1220, "FARPAS NA PONTA: FISGA LARVAS", int(42 * k) + 1, AMARELO)
        rotulo(d, lx + 70, 760, "LARVA", int(40 * k) + 1, (255, 255, 255))


def c_cta(d, img, t, T):
    g_lingua(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="LÍNGUA!", titulo_y=400, desenho=g_lingua, fundo=(MATA1, MATA2),
         fala="Esse pássaro guarda a língua enrolada em volta do crânio!"),
    dict(tipo="fato", titulo="PICA-PAU", desenho=c_estica, fundo=((80, 160, 210), (16, 40, 70)),
         fala="É o pica-pau: em algumas espécies, ela estica quase três vezes o bico."),
    dict(tipo="fato", titulo="O ARPÃO", desenho=c_farpa, fundo=((150, 70, 110), (34, 12, 26)),
         fala="E a ponta tem farpas que fisgam larvas dentro da madeira. Um garfo de língua!"),
    dict(tipo="cta", titulo="LÍNGUA!", titulo_y=400, subtitulo="Parte 1 no canal", subtitulo_y=520,
         desenho=c_cta, fundo=(MATA1, MATA2),
         fala="Parte um no canal! Segue pra ver o próximo Bichos Insanos amanhã! Porque esse pássaro..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "pica_pau_p2.mp4"))
