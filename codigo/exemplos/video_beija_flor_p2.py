"""Beija-flor, Parte 2 (BICHOS INSANOS #13). Importa desenhos de video_beija_flor_p1.
Fatos (Lasiewski 1963/1964; Cornell All About Birds; Wolf et al., Biology Letters 2020; Science News 09/2020):
à noite o beija-flor entra em torpor (um "apagão" para economizar energia): o coração cai de mais de 1.000 para
~50 batidas por minuto e a temperatura do corpo despenca; ele fica imóvel, às vezes pendurado de cabeça para baixo
no galho, e pode levar uns 20 minutos para "acordar". Nos Andes do Peru, um beija-flor (black metaltail,
Metallura phoebe) chegou a 3,26 °C de temperatura corporal: a mais baixa já medida numa ave."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, termometro, contador, O
from video_beija_flor_p1 import etiqueta, selo, beija_flor, coracao, VERDE, CEU2
import idioma

NOITE1 = (25, 30, 80); NOITE2 = (5, 6, 25); GALHO = (110, 75, 45); NEVE = (235, 245, 255)


def galho(d, y=700):
    d.line([(120, y), (960, y + 30)], fill=GALHO, width=26)
    d.line([(700, y + 20), (820, y - 80)], fill=GALHO, width=14)
    for x in (300, 520, 820):
        d.ellipse([x - 40, y - 60, x + 40, y - 10], fill=(60, 130, 70), outline=O, width=4)


def lua(d, x, y, r):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(250, 240, 190), outline=O, width=5)
    d.ellipse([x - r + 30, y - r - 10, x + r + 30, y + r - 10], fill=NOITE1)


def zzz(d, x, y, T):
    for i in range(3):
        f = (T * 0.6 + i / 3) % 1
        rotulo(d, x + 40 * i + 30 * f, y - 120 * f, "z", int(40 + 20 * i), (200, 220, 255), traduzir=False)


def g_apagao(d, img, t, T, label=True):
    etiqueta(d, "P2")
    lua(d, 880, 560, 60)
    galho(d, 640)
    # pendurado de cabeça pra baixo, parado
    beija_flor(d, 470, 820, 1.15, 0.0, lado=-1, asas=False, olho_fechado=True)
    zzz(d, 640, 760, T)
    coracao(d, 560, 1100, 60, T, bpm=2.5)
    if label:
        kk = pop(min(1, max(0, t - 0.5) / 0.5))
        if kk > 0.05:
            rotulo(d, 830, 1100, "QUASE PARADO", int(48 * kk) + 1, AMARELO)


def c_torpor(d, img, t, T):
    selo(d)
    lua(d, 860, 600, 55)
    beija_flor(d, 520, 870, 1.35, 0.0, asas=False, olho_fechado=True)
    zzz(d, 700, 780, T)
    kk = pop(min(1, max(0, t - 0.4) / 0.5))
    if kk > 0.05:
        rotulo(d, 540, 1150, "TORPOR", int(80 * kk) + 1, CIANO)
        rotulo(d, 540, 1235, "ECONOMIA DE ENERGIA", int(42 * kk) + 1, (255, 255, 255))


def c_batidas(d, img, t, T):
    selo(d)
    # dois corações: dia (rápido) e noite (lento), e o número que despenca
    k = ease(t / 1.8)
    coracao(d, 300, 760, 90, T, bpm=40)
    coracao(d, 780, 760, 90, T, bpm=2.5, cor=(150, 60, 90))
    rotulo(d, 300, 900, "DIA", 52, AMARELO)
    rotulo(d, 780, 900, "NOITE", 52, (180, 200, 255))
    seta(d, 430, 760, 640, 760, AMARELO, 14)
    n = int(1200 - (1200 - 50) * k)
    rotulo(d, 540, 1060, idioma.num(n, 0) if hasattr(idioma, "num") else str(n), 110, (255, 255, 255), traduzir=False)
    rotulo(d, 540, 1160, "BATIDAS POR MINUTO", 42, CIANO)


def c_recorde(d, img, t, T):
    selo(d)
    # montanhas nevadas dos Andes + termômetro que despenca até 3 °C
    d.polygon([(0, 1120), (260, 640), (480, 1120)], fill=(90, 100, 130), outline=O)
    d.polygon([(330, 1120), (620, 560), (900, 1120)], fill=(110, 120, 150), outline=O)
    d.polygon([(560, 640), (620, 560), (680, 640), (640, 620), (600, 650)], fill=NEVE)
    d.polygon([(200, 750), (260, 640), (320, 750), (280, 730)], fill=NEVE)
    beija_flor(d, 380, 1010, 0.7, 0.0, asas=False, olho_fechado=True)
    k = ease(t / 2.0)
    termometro(d, 930, 1100, 0.9 - 0.82 * k, cor=(80, 160, 255), h=420)
    kk = pop(min(1, max(0, t - 1.2) / 0.5))
    if kk > 0.05:
        rotulo(d, 700, 700, idioma.num(3.3, 1) + " °C", int(90 * kk) + 1, (120, 200, 255), traduzir=False)
        rotulo(d, 600, 1200, "RECORDE DAS AVES", int(48 * kk) + 1, AMARELO)
    rotulo(d, 250, 560, "ANDES", 48, (255, 255, 255))


def c_cta(d, img, t, T):
    g_apagao(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="APAGÃO!", titulo_y=400, desenho=g_apagao, fundo=(NOITE1, NOITE2),
         fala="Esse passarinho de coração acelerado quase apaga toda noite! E o fim é o mais louco."),
    dict(tipo="fato", titulo="TORPOR", desenho=c_torpor, fundo=((40, 40, 100), (8, 8, 30)),
         fala="É o beija-flor. Segue a Maia, porque fica mais louco: ele desliga pra não morrer de fome."),
    dict(tipo="fato", titulo="QUASE PARA", desenho=c_batidas, fundo=((80, 25, 50), (20, 5, 15)),
         fala="O coração cai de mil e duzentas pra cinquenta batidas. Parece morto!"),
    dict(tipo="fato", titulo="3 GRAUS", desenho=c_recorde, fundo=((50, 80, 120), (12, 20, 35)),
         fala="Nos Andes, um esfriou até três graus: recorde das aves!"),
    dict(tipo="cta", titulo="APAGÃO!", titulo_y=400, subtitulo="Parte 1 no perfil", subtitulo_y=520, desenho=c_cta,
         fundo=(NOITE1, NOITE2),
         fala="Segue pra ver o próximo Bichos Insanos amanhã. E lembra: esse passarinho..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "beija_flor_p2.mp4"))
