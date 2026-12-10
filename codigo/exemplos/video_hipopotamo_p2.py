"""Hipopótamo, Parte 2 (BICHOS INSANOS #25). ESTRATÉGIA DA SEMANA 07/12: abre com o fato mais forte da Parte 2, sem
recap, e só no fim "Parte um no canal". 15–20 s, opinião da MAIA, final em loop.
Fatos (National Geographic "Hippopotamus" facts; BBC Discover Wildlife "Can hippos breathe underwater?" —
"observations suggest that they can float to the surface for air and then sink down again, all without waking up";
San Diego Zoo Wildlife Alliance "Hippopotamus"; Snopes "Hippos can't swim"): o hipopótamo consegue dormir debaixo
d'água e sobe à superfície para respirar por reflexo, sem acordar (observado); ele não nada de verdade: é denso demais
para boiar, anda e dá impulsos/"quica" no fundo do rio; prende a respiração por até uns 5 minutos e fecha as narinas e
as orelhas quando afunda. Importa desenhos de video_hipopotamo_p1."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, contador, O
import idioma
from video_hipopotamo_p1 import (SERIE, selo, hipopotamo, PELE, PELE2)

RIO1 = (40, 110, 150); RIO2 = (4, 22, 40)
LAMA = (90, 70, 40); LAMA2 = (60, 46, 26)


def etiqueta(d, parte="P2"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def bolhas(d, x, y, T, n=5, cor=(200, 235, 255)):
    for i in range(n):
        yy = y - ((T * 120 + i * 70) % 300)
        xx = x + 18 * math.sin(T * 3 + i)
        r = 10 + (i % 3) * 5
        d.ellipse([xx - r, yy - r, xx + r, yy + r], outline=cor, width=4)


def superficie(d, y, T):
    pts = [(x, y + 10 * math.sin(x / 60 + T * 2)) for x in range(0, 1101, 20)]
    d.line(pts, fill=(200, 235, 255), width=8)


def fundo_rio(d, y=1150):
    d.rectangle([0, y, 1080, 1300], fill=LAMA, outline=O, width=6)
    for i in range(10):
        x = 50 + i * 110
        d.ellipse([x - 30, y + 30, x + 30, y + 52], fill=LAMA2)


def g_dorme(d, img, t, T, label=True):
    etiqueta(d)
    superficie(d, 560, T)
    fundo_rio(d)
    # sobe devagar até a superfície e volta (ciclo), sempre de olho fechado
    ciclo = (math.sin(T * 0.9) + 1) / 2
    cy = 980 - 250 * ciclo
    hipopotamo(d, 420, cy, 0.95, T, olho_fechado=True)
    for i, dz in enumerate((0, 1, 2)):
        zz = (T * 40 + i * 40) % 120
        rotulo(d, 820 + i * 50, 760 - zz - i * 30, "z", 40 + i * 10, (255, 255, 255), traduzir=False)
    if ciclo < 0.5:
        seta(d, 930, 1000, 930, 660, cor=AMARELO, w=12)
    else:
        bolhas(d, 700, 760, T, n=4)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1235, "SOBE PRA RESPIRAR DORMINDO", int(46 * k) + 1, AMARELO)


def c_quica(d, img, t, T):
    selo(d)
    superficie(d, 500, T)
    fundo_rio(d)
    # salto: arcos pelo fundo do rio
    fase = (T * 0.8) % 1.0
    x = 230 + 400 * ((T * 0.25) % 1.0)
    y = 960 - 160 * math.sin(math.pi * fase)
    for k in range(4):
        x0 = 120 + k * 230
        d.arc([x0, 900, x0 + 230, 1160], 180, 360, fill=(200, 235, 255), width=5)
    hipopotamo(d, x, y, 0.6, T, anda=1.0)
    k = pop(min(1, max(0, t - 0.4) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 640, "ANDA E QUICA", int(60 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 710, "NO FUNDO DO RIO", int(46 * k) + 1, (140, 230, 255))
    k = pop(min(1, max(0, t - 1.2) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1235, "PESADO DEMAIS PRA BOIAR", int(46 * k) + 1, AMARELO)


def c_submarino(d, img, t, T):
    selo(d)
    superficie(d, 500, T)
    fundo_rio(d, 1190)
    hipopotamo(d, 360, 950, 0.85, T, olho_fechado=False)
    # cronômetro
    cx, cy = 840, 720
    d.ellipse([cx - 120, cy - 120, cx + 120, cy + 120], fill=(250, 250, 245), outline=O, width=8)
    d.rectangle([cx - 20, cy - 150, cx + 20, cy - 120], fill=(200, 60, 60), outline=O, width=4)
    g = ease(min(1, t / 2.0))
    a = -math.pi / 2 + g * 2 * math.pi * 0.95
    d.pieslice([cx - 100, cy - 100, cx + 100, cy + 100], -90, -90 + 342 * g, fill=(120, 210, 240))
    d.line([(cx, cy), (cx + math.cos(a) * 95, cy + math.sin(a) * 95)], fill=O, width=8)
    rotulo(d, cx, cy + 175, "ATÉ ~5 MIN", 52, AMARELO)
    k = pop(min(1, max(0, t - 0.9) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1140, "FECHA NARIZ E ORELHAS", int(50 * k) + 1, (140, 230, 255))
        rotulo(d, 540, 1235, "SUBMARINO GORDINHO!", int(46 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_dorme(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="DORMINDO!", titulo_y=400, desenho=g_dorme, fundo=(RIO1, RIO2),
         fala="Esse bicho dorme debaixo d'água e sobe pra respirar sem acordar!"),
    dict(tipo="fato", titulo="NÃO NADA!", desenho=c_quica, fundo=((110, 170, 90), (20, 46, 16)),
         fala="É o hipopótamo, e nem sabe nadar: anda e quica no fundo!"),
    dict(tipo="fato", titulo="5 MINUTOS", desenho=c_submarino, fundo=((60, 80, 150), (10, 14, 44)),
         fala="Prende o ar uns cinco minutos e fecha nariz e orelhas. Submarino gordinho!"),
    dict(tipo="cta", titulo="DORMINDO!", titulo_y=400, subtitulo="Parte 1 no canal", subtitulo_y=520,
         desenho=c_cta, fundo=(RIO1, RIO2),
         fala="Parte um no canal! Segue pra ver o próximo Bichos Insanos amanhã. Porque esse bicho..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "hipopotamo_p2.mp4"))
