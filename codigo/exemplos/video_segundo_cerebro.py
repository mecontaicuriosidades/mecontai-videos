"""Sua barriga tem até meio bilhão de neurônios (CIÊNCIA BIZARRA #16). ESTRATÉGIA DA SEMANA 30/11
(15–20 s, 1 fato + 1 virada, corpo humano/"você", selo visual sem fala, opinião da MAIA).
Fatos (Gershon, "The Second Brain"; Scientific American "Think Twice: How the Gut's Second Brain..."; Furness;
Johns Hopkins; Breit et al., Front Psychiatry 2018): o sistema nervoso entérico, na parede do intestino, tem
algo entre 200 e 600 milhões de neurônios, mais que a medula espinhal, e consegue comandar a digestão sozinho
(mesmo com o nervo vago cortado); no nervo vago, cerca de 80% das fibras levam informação da barriga para o
cérebro (aferentes), e só uns 20% fazem o caminho contrário."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #16"
FUNDO1 = (120, 70, 40); FUNDO2 = (30, 15, 8)
INTEST = (240, 150, 140); INTEST2 = (200, 100, 100); NEUR = (120, 240, 255); CEREB = (245, 160, 190)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def intestino(d, cx, cy, s, T, rede=1.0):
    """Intestino em zigue-zague com uma rede de neurônios piscando por cima."""
    pts = []
    for i in range(6):
        y = cy - 170 * s + i * 68 * s
        xa, xb = (cx - 200 * s, cx + 200 * s) if i % 2 == 0 else (cx + 200 * s, cx - 200 * s)
        pts += [(xa, y), (xb, y)]
    d.line(pts, fill=O, width=int(78 * s), joint="curve")
    d.line(pts, fill=INTEST, width=int(64 * s), joint="curve")
    d.line(pts, fill=INTEST2, width=int(8 * s), joint="curve")
    # moldura do intestino grosso
    d.line([(cx - 260 * s, cy + 230 * s), (cx - 260 * s, cy - 230 * s), (cx + 260 * s, cy - 230 * s),
            (cx + 260 * s, cy + 230 * s)], fill=O, width=int(92 * s), joint="curve")
    d.line([(cx - 260 * s, cy + 230 * s), (cx - 260 * s, cy - 230 * s), (cx + 260 * s, cy - 230 * s),
            (cx + 260 * s, cy + 230 * s)], fill=(225, 130, 110), width=int(78 * s), joint="curve")
    if rede > 0:
        for i in range(26):
            a = i * 2.39996
            x = cx + math.cos(a) * (60 + (i * 47 % 210)) * s
            y = cy + math.sin(a) * (40 + (i * 31 % 190)) * s
            on = (math.sin(T * 6 + i) > 0)
            r = (9 if on else 6) * s
            d.ellipse([x - r, y - r, x + r, y + r], fill=NEUR if on else (60, 120, 140), outline=O, width=2)
            if i:
                a2 = (i - 1) * 2.39996
                x2 = cx + math.cos(a2) * (60 + ((i - 1) * 47 % 210)) * s
                y2 = cy + math.sin(a2) * (40 + ((i - 1) * 31 % 190)) * s
                if abs(x2 - x) + abs(y2 - y) < 220 * s:
                    d.line([(x, y), (x2, y2)], fill=(90, 190, 210), width=int(3 * s))


def cerebro(d, cx, cy, s):
    d.ellipse([cx - 150 * s, cy - 105 * s, cx + 150 * s, cy + 100 * s], fill=CEREB, outline=O, width=6)
    for i in range(4):
        d.arc([cx - 130 * s + i * 65 * s, cy - 80 * s, cx - 40 * s + i * 65 * s, cy + 20 * s], 200, 340,
              fill=(200, 110, 140), width=6)
    d.line([(cx, cy - 100 * s), (cx, cy + 95 * s)], fill=(200, 110, 140), width=5)


def g_barriga(d, img, t, T, label=True):
    etiqueta(d)
    intestino(d, 540, 880, 1.05, T)
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1200, "ATÉ MEIO BILHÃO DE NEURÔNIOS", int(42 * k) + 1, AMARELO)


def c_sozinho(d, img, t, T):
    selo(d)
    intestino(d, 540, 810, 0.8, T)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1080, "MAIS QUE A MEDULA", int(50 * k) + 1, AMARELO)
        rotulo(d, 540, 1160, "FAZ A DIGESTÃO SOZINHO", int(44 * k) + 1, (255, 255, 255))


def c_vago(d, img, t, T):
    cerebro(d, 540, 640, 0.95)
    intestino(d, 540, 1060, 0.42, T)
    # nervo vago ligando os dois, com "mensagens" subindo (80%) e descendo (20%)
    d.line([(540, 735), (540, 950)], fill=(250, 230, 150), width=14)
    for i in range(5):
        f = (T * 0.9 + i / 5) % 1
        y = 950 - f * 215
        d.polygon([(540, y - 16), (556, y + 8), (524, y + 8)], fill=NEUR, outline=O)
    f = (T * 0.9) % 1
    y = 735 + f * 215
    d.polygon([(560, y + 12), (576, y - 10), (544, y - 10)], fill=(255, 150, 150), outline=O)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 830, 830, "~80%", int(64 * k) + 1, NEUR)
        rotulo(d, 830, 895, "SOBE", int(42 * k) + 1, (255, 255, 255))
        rotulo(d, 250, 830, "~20%", int(56 * k) + 1, (255, 150, 150))
        rotulo(d, 250, 890, "DESCE", int(40 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1230, "NERVO VAGO", int(46 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_barriga(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="2º CÉREBRO", titulo_y=400, desenho=g_barriga, fundo=(FUNDO1, FUNDO2),
         fala="Sua barriga tem até meio bilhão de neurônios!"),
    dict(tipo="fato", titulo="NO INTESTINO", desenho=c_sozinho, fundo=((40, 80, 110), (10, 18, 30)),
         fala="Fica na parede do intestino, tem mais neurônios que a medula e faz a digestão sozinho."),
    dict(tipo="fato", titulo="QUEM MANDA", desenho=c_vago, fundo=((90, 50, 110), (22, 12, 30)),
         fala="No nervo vago, uns oitenta por cento das mensagens sobem da barriga pro cérebro. A barriga manda!"),
    dict(tipo="cta", titulo="2º CÉREBRO", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520, desenho=c_cta,
         fundo=(FUNDO1, FUNDO2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Porque sua barriga..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "segundo_cerebro.mp4"))
