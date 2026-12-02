"""Poraquê, Parte 2 (BICHOS INSANOS #17). Formato v3 + ESTRATÉGIA DA SEMANA 30/11 (15–20 s).
Fatos (Bastos et al., Ecology and Evolution 2021; Smithsonian NMNH 14/01/2021; Science News): num lago ligado ao
rio Iriri, no Pará (Brasil), cientistas viram mais de 100 poraquês (Electrophorus voltai) juntos; ao entardecer
eles cercam cardumes de peixinhos (tetras) numa "bola" apertada perto da margem e grupos de até ~10 poraquês
atacam juntos com descargas elétricas; depois comem os peixinhos atordoados. Antes se achava que o poraquê
caçava sempre sozinho. Importa desenhos de video_poraque_p1."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma
from video_poraque_p1 import poraque, selo, SERIE, RAIO

NOITE1 = (60, 50, 90); NOITE2 = (12, 10, 26)
PEIXINHO = (190, 220, 240); PEIXINHO2 = (240, 120, 90)


def etiqueta(d, parte="P2"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def peixinho(d, x, y, s, lado=1):
    d.ellipse([x - 22 * s, y - 11 * s, x + 22 * s, y + 11 * s], fill=PEIXINHO, outline=O, width=3)
    d.polygon([(x - lado * 20 * s, y), (x - lado * 38 * s, y - 12 * s), (x - lado * 38 * s, y + 12 * s)],
              fill=PEIXINHO2, outline=O)
    d.ellipse([x + lado * 10 * s - 3, y - 4, x + lado * 10 * s + 3, y + 2], fill=O)


def bola(d, cx, cy, T, raio=150, n=34):
    for i in range(n):
        a = i * 2.39996 + T * 1.5
        r = raio * math.sqrt((i + 0.5) / n)
        x, y = cx + math.cos(a) * r, cy + math.sin(a) * r * 0.8
        peixinho(d, x, y, 1.0, 1 if math.sin(a) > 0 else -1)


def g_bando(d, img, t, T, label=True):
    etiqueta(d)
    bola(d, 540, 900, T, raio=130, n=26)
    # poraquês em volta da bola (cabeças apontando para o centro)
    choque = 1.0 if (t > 1.0 or not label) else 0.0
    for k, (x, y, l) in enumerate(((330, 700, 1), (750, 1110, -1), (330, 1110, 1), (750, 700, -1))):
        poraque(d, x, y, 0.42, T + k, comp=0.95, lado=l, choque=choque)
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1240, "+100 JUNTOS", int(56 * k) + 1, AMARELO)


def c_recap(d, img, t, T):
    selo(d)
    # lago visto de cima com vários poraquês
    d.ellipse([110, 560, 970, 1120], fill=(40, 100, 80), outline=O, width=7)
    for i in range(7):
        x = 260 + (i % 3) * 250 + (i // 3) * 40
        y = 680 + (i // 3) * 150
        poraque(d, x, y, 0.28, T + i * 0.7, comp=0.9, lado=1 if i % 2 else -1)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1170, "O PEIXE DOS 860 VOLTS", int(46 * k) + 1, AMARELO)
        rotulo(d, 540, 1240, "PARÁ · BRASIL", int(42 * k) + 1, (150, 255, 170))


def c_ataque(d, img, t, T):
    aperto = 1 - 0.45 * ease(min(1, t / 2.0))
    bola(d, 540, 860, T, raio=200 * aperto, n=30)
    atk = t > 2.2
    for k in range(5):
        a = k * 1.2566 + 0.3
        x, y = 540 + math.cos(a) * 330, 860 + math.sin(a) * 260
        poraque(d, x, y, 0.3, T + k, comp=0.8, lado=1 if math.cos(a) < 0 else -1, choque=1.0 if atk else 0.0)
    if atk:
        brilhos(d, 540, 860, 230, T, n=10, cor=RAIO)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1200, "CERCAM NUMA BOLA", int(48 * k) + 1, (255, 255, 255))
    if atk:
        k2 = pop(min(1, (t - 2.2) / 0.4))
        rotulo(d, 540, 560, "ATÉ 10 DE UMA VEZ!", int(52 * k2) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_bando(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="EM BANDO!", titulo_y=400, desenho=g_bando, fundo=(NOITE1, NOITE2),
         fala="Esses peixes elétricos caçam em bando, mais de cem juntos!"),
    dict(tipo="fato", titulo="PORAQUÊ", desenho=c_recap, fundo=((30, 70, 90), (6, 16, 24)),
         fala="É o poraquê, o dos oitocentos e sessenta volts. Num lago do Pará, eram mais de cem."),
    dict(tipo="fato", titulo="EM GRUPO", desenho=c_ataque, fundo=((50, 40, 90), (12, 10, 26)),
         fala="Eles cercam peixinhos numa bola, e até dez dão choque juntos. Rede elétrica viva!"),
    dict(tipo="cta", titulo="EM BANDO!", titulo_y=400, subtitulo="Parte 1 no perfil", subtitulo_y=520,
         desenho=c_cta, fundo=(NOITE1, NOITE2),
         fala="Segue pra ver o próximo Bichos Insanos amanhã! Porque esses peixes..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "poraque_p2.mp4"))
