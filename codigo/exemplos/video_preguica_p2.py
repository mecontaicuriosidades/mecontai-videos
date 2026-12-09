"""Preguiça, Parte 2 (BICHOS INSANOS #24). ESTRATÉGIA DA SEMANA 07/12: abre com o fato mais forte da Parte 2, sem
recap, e só no fim "Parte um no canal". 15–20 s, opinião da MAIA, final em loop.
Fatos (Sloth Conservation Foundation e World Animal Protection "10 facts about sloths"; Mental Floss "Facts about
sloths"; A-Z Animals "The shocking amount of time sloths can hold their breath"; Scholastic SuperSTEM "Surprise!
Sloths can swim", 2024): preguiças nadam bem e conseguem prender a respiração por até ~40 minutos debaixo d'água
(diminuindo os batimentos do coração); na água se movem cerca de 3 vezes mais rápido do que no chão; a
preguiça-de-três-dedos tem vértebras extras no pescoço (8 a 10, contra 7 da maioria dos mamíferos) e consegue girar a
cabeça cerca de 270 graus. Importa desenhos de video_preguica_p1."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, contador, O
import idioma
from video_preguica_p1 import (SERIE, selo, preguica, cabeca, garras, galho, PELO, PELO2, ROSTO)

MAR1 = (40, 120, 190); MAR2 = (6, 24, 60)


def etiqueta(d, parte="P2"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def nadando(d, cx, cy, s, T):
    """Preguiça de barriga pra baixo, nadando (braços longos alternando)."""
    w = max(3, int(7 * s))
    for k, fase in ((-1, 0.0), (1, math.pi)):
        a = math.sin(T * 3 + fase)
        ox, oy = cx + 60 * s * k, cy + 20 * s
        ex, ey = ox + (150 + 60 * a) * s, oy + (90 * math.cos(T * 3 + fase)) * s
        d.line([(ox, oy), (ex, ey)], fill=O, width=int(46 * s))
        d.line([(ox, oy), (ex, ey)], fill=PELO2, width=int(34 * s))
        garras(d, ex, ey, s, para_cima=False)
    d.line([(cx - 150 * s, cy + 30 * s), (cx - 260 * s, cy + 60 * s + 20 * s * math.sin(T * 3))], fill=O, width=int(44 * s))
    d.line([(cx - 150 * s, cy + 30 * s), (cx - 260 * s, cy + 60 * s + 20 * s * math.sin(T * 3))], fill=PELO2, width=int(32 * s))
    d.ellipse([cx - 200 * s, cy - 70 * s, cx + 170 * s, cy + 80 * s], fill=PELO, outline=O, width=w)
    cabeca(d, cx + 220 * s, cy - 20 * s, s, T, olho_fechado=True)


def bolhas(d, x, y, T, n=6):
    for i in range(n):
        f = (T * 0.6 + i / n) % 1
        bx = x + 18 * math.sin(T * 2 + i)
        by = y - 200 * f
        r = 8 + 10 * f
        d.ellipse([bx - r, by - r, bx + r, by + r], outline=(220, 245, 255), width=4)


def g_mergulho(d, img, t, T, label=True):
    etiqueta(d)
    # superfície da água lá em cima
    for i in range(12):
        x = i * 100
        d.arc([x - 50, 560, x + 50, 620], 0, 180, fill=(200, 235, 255), width=6)
    nadando(d, 470, 880, 1.15, T)
    bolhas(d, 760, 820, T)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        rotulo(d, 540, 1120, "ATÉ 40 MINUTOS", 64, AMARELO)
        if k > 0.05:
            rotulo(d, 540, 1225, "SEM RESPIRAR", int(54 * k) + 1, (255, 255, 255))


def c_velocidade(d, img, t, T):
    selo(d)
    # metade de cima: no chão, lenta
    d.rectangle([0, 820, 1080, 860], fill=(110, 80, 45), outline=O, width=5)
    f1 = (t * 0.04) % 1
    x1 = 250 + 120 * f1
    d.ellipse([x1 - 120, 700, x1 + 110, 820], fill=PELO, outline=O, width=6)
    cabeca(d, x1 + 140, 740, 0.7, T, olho_fechado=True)
    rotulo(d, 830, 690, "NO CHÃO: 1x", 44, (255, 200, 160))
    # metade de baixo: na água, rápida
    d.rectangle([0, 900, 1080, 1290], fill=(40, 110, 180))
    f2 = (t * 0.25) % 1
    x2 = 120 + 760 * f2
    nadando(d, x2, 1060, 0.62, T * 2)
    for i in range(4):
        d.line([(x2 - 230 - i * 40, 1010 + i * 30), (x2 - 160 - i * 40, 1010 + i * 30)], fill=(200, 235, 255), width=6)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1225, "NA ÁGUA: 3x MAIS RÁPIDA", int(50 * k) + 1, AMARELO)


def c_pescoco(d, img, t, T):
    selo(d)
    galho(d, -20, 1100, 560, folhas=True, T=T)
    # corpo pendurado de costas pra nós, cabeça girando
    for px, lx in ((-120, -150), (120, 150)):
        d.line([(540 + px, 820), (540 + lx, 560)], fill=O, width=58)
        d.line([(540 + px, 820), (540 + lx, 560)], fill=PELO2, width=44)
        garras(d, 540 + lx, 554, 1.1)
    d.ellipse([330, 720, 750, 1060], fill=PELO, outline=O, width=7)
    g = ease(min(1, t / 1.4))
    ang = math.radians(-90 + 270 * g)
    hx, hy = 540 + 230 * math.cos(ang) * 0.6, 900 + 230 * math.sin(ang) * 0.6
    cabeca(d, hx, hy, 1.0, T)
    # arco mostrando a volta
    d.arc([300, 660, 780, 1140], -90, -90 + 270 * g, fill=AMARELO, width=12)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 860, 1120, "270°", int(70 * k) + 1, AMARELO, traduzir=False)
        rotulo(d, 540, 1225, "VÉRTEBRAS EXTRAS NO PESCOÇO", int(44 * k) + 1, (255, 255, 255))


def c_cta(d, img, t, T):
    g_mergulho(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="40 MIN!", titulo_y=400, desenho=g_mergulho, fundo=(MAR1, MAR2),
         fala="Esse bicho prende a respiração por até quarenta minutos debaixo d'água!"),
    dict(tipo="fato", titulo="A PREGUIÇA", desenho=c_velocidade, fundo=((150, 190, 110), (30, 50, 20)),
         fala="É a preguiça: na água, ela é três vezes mais rápida que no chão!"),
    dict(tipo="fato", titulo="O PESCOÇO", desenho=c_pescoco, fundo=((200, 120, 150), (50, 16, 34)),
         fala="E gira a cabeça duzentos e setenta graus. Coruja de pelo!"),
    dict(tipo="cta", titulo="40 MIN!", titulo_y=400, subtitulo="Parte 1 no canal", subtitulo_y=520,
         desenho=c_cta, fundo=(MAR1, MAR2),
         fala="Parte um no canal! Segue pra ver o próximo Bichos Insanos amanhã. Porque esse bicho..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "preguica_p2.mp4"))
