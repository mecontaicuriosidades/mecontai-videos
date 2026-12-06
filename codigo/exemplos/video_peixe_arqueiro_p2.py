"""Peixe-arqueiro, Parte 2 (BICHOS INSANOS #21). Formato v3 + ESTRATÉGIA DA SEMANA 30/11 (15–20 s).
Fatos (Newport, Wallis, Reshitnyk & Siebeck, "Discrimination of human faces by archerfish (Toxotes chatareus)",
Scientific Reports 6:27523, 2016; Universidade de Oxford e Universidade de Queensland, comunicados 07–09/06/2016):
peixes-arqueiros foram treinados a cuspir num rosto humano numa tela; depois viram esse rosto misturado com 44
rostos novos e escolheram o certo em até ~81% das vezes (e ~86% no teste com cor e formato da cabeça
uniformizados). Primeira vez que um peixe mostrou isso com rostos humanos; peixe não tem neocórtex.
Importa desenhos de video_peixe_arqueiro_p1."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma
from video_peixe_arqueiro_p1 import peixe, jato, agua, selo, SERIE, PRATA, JATO

LAB1 = (60, 70, 130); LAB2 = (12, 14, 34)
PELE = [(240, 195, 160), (200, 140, 100), (150, 100, 70), (250, 210, 180)]
CABELO = [(60, 40, 30), (20, 20, 20), (150, 90, 40), (90, 60, 40)]


def etiqueta(d, parte="P2"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def rosto(d, cx, cy, s, i=0, feliz=False):
    pele, cab = PELE[i % 4], CABELO[(i * 3 + 1) % 4]
    d.ellipse([cx - 70 * s, cy - 95 * s, cx + 70 * s, cy + 95 * s], fill=pele, outline=O, width=max(3, int(5 * s)))
    d.chord([cx - 74 * s, cy - 100 * s, cx + 74 * s, cy + 10 * s], 180, 360, fill=cab, outline=O)
    for k in (-1, 1):
        ex = cx + k * 28 * s + (i % 3 - 1) * 4 * s
        d.ellipse([ex - 9 * s, cy - 5 * s, ex + 9 * s, cy + 13 * s], fill=O)
    d.line([(cx, cy + 10 * s), (cx - 6 * s, cy + 38 * s)], fill=O, width=max(2, int(3 * s)))
    if feliz:
        d.arc([cx - 30 * s, cy + 30 * s, cx + 30 * s, cy + 70 * s], 10, 170, fill=O, width=max(2, int(5 * s)))
    else:
        d.line([(cx - 22 * s, cy + 55 * s), (cx + 22 * s, cy + 55 * s)], fill=O, width=max(2, int(4 * s)))


def tela(d, x0, y0, x1, y1):
    d.rounded_rectangle([x0, y0, x1, y1], radius=24, fill=(235, 240, 250), outline=O, width=8)


def g_rostos(d, img, t, T, label=True):
    etiqueta(d)
    tela(d, 160, 580, 920, 900)
    certo = int(T * 0.5) % 2
    for j in range(2):
        rosto(d, 350 + j * 380, 745, 1.2, i=j + 2, feliz=(j == certo))
    agua(d, 960, T)
    f = (T * 0.7) % 1
    bx, by = peixe(d, 830, 1090, 1.0, T, ang=0.75 if certo else 0.95, boca_aberta=f > 0.5, lado=-1)
    if f > 0.5:
        alvo = (350 + certo * 380, 835)
        jato(d, bx, by, alvo[0], alvo[1], min(1, (f - 0.5) / 0.25))
        if f > 0.75:
            brilhos(d, alvo[0], alvo[1] - 80, 90, T, n=8, cor=JATO)
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            rotulo(d, 430, 1205, "ELE SABE QUEM É QUEM", int(54 * k) + 1, AMARELO)


def c_44(d, img, t, T):
    selo(d)
    n = min(45, int(1 + t * 18))
    for i in range(n):
        lin, col = divmod(i, 9)
        x, y = 140 + col * 100, 560 + lin * 120
        rosto(d, x, y, 0.42, i=i, feliz=(i == 22 and n > 30))
    if n > 30:
        d.rounded_rectangle([140 + 4 * 100 - 50, 560 + 2 * 120 - 55, 140 + 4 * 100 + 50, 560 + 2 * 120 + 55],
                            radius=14, outline=AMARELO, width=8)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1205, "44 ROSTOS NOVOS · 2016", int(52 * k) + 1, (255, 255, 255))


def c_placar(d, img, t, T):
    g = ease(min(1, max(0, t - 0.3) / 1.6))
    # placar: 8 de cada 10 tiros acertam o rosto treinado
    for i in range(10):
        x = 170 + (i % 5) * 185
        y = 640 + (i // 5) * 230
        acerto = i < 8
        vis = g * 10 > i
        if vis:
            rosto(d, x, y, 0.75, i=1, feliz=acerto)
            if acerto:
                d.ellipse([x - 85, y - 110, x + 85, y + 110], outline=(120, 240, 120), width=8)
            else:
                d.line([(x - 70, y - 90), (x + 70, y + 90)], fill=(240, 80, 80), width=10)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1150, "ACERTOU MAIS DE 80%", int(56 * k) + 1, AMARELO)
        rotulo(d, 540, 1225, "E PEIXE NEM TEM NEOCÓRTEX", int(40 * k) + 1, (255, 255, 255))


def c_cta(d, img, t, T):
    g_rostos(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ROSTOS!", titulo_y=400, desenho=g_rostos, fundo=(LAB1, LAB2),
         fala="Esse peixe atirador reconhece rosto de gente!"),
    dict(tipo="fato", titulo="PEIXE-ARQUEIRO", desenho=c_44, fundo=((40, 110, 110), (8, 26, 26)),
         fala="É o peixe-arqueiro, o do tiro de água. Treinado, ele achou o rosto certo no meio de quarenta e quatro novos."),
    dict(tipo="fato", titulo="O PLACAR", desenho=c_placar, fundo=((110, 70, 40), (28, 16, 8)),
         fala="Acertou mais de oitenta por cento das cuspidas. Fisionomista de aquário!"),
    dict(tipo="cta", titulo="ROSTOS!", titulo_y=400, subtitulo="Parte 1 no perfil", subtitulo_y=520,
         desenho=c_cta, fundo=(LAB1, LAB2),
         fala="Segue pra ver o próximo Bichos Insanos amanhã! Porque esse peixe atirador..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "peixe_arqueiro_p2.mp4"))
