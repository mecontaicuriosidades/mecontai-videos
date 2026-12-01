"""Você tem mais bactérias do que células (CIÊNCIA BIZARRA #13). ESTRATÉGIA DA SEMANA 30/11
(15–20 s, 1 fato + 1 virada, corpo humano/"você", selo visual sem fala, opinião da MAIA).
Fatos (Sender, Fuchs & Milo, PLoS Biology 2016; Weizmann Institute; Scientific American; National Geographic):
um adulto de referência tem ~38 trilhões de bactérias e ~30 trilhões de células humanas (razão ~1,3:1), quase
todas no intestino grosso; somadas pesam só uns 200 g; como cada evacuação elimina uma boa parte das bactérias do
cólon, depois de ir ao banheiro a conta pode virar a favor das células humanas."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #13"
FUNDO1 = (90, 40, 120); FUNDO2 = (22, 10, 32)
PELE = (240, 190, 150); BAC = [(120, 220, 120), (90, 200, 230), (250, 170, 60), (230, 120, 200)]
HUM = (240, 90, 90)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def bacteria(d, x, y, s, cor, a=0.0):
    dx, dy = math.cos(a) * 26 * s, math.sin(a) * 26 * s
    d.line([(x - dx, y - dy), (x + dx, y + dy)], fill=O, width=int(30 * s) + 6)
    d.line([(x - dx, y - dy), (x + dx, y + dy)], fill=cor, width=int(30 * s))
    for e in (-1, 1):
        ex, ey = x + e * dx, y + e * dy
        r = 15 * s
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=cor)


def silhueta(d, cx, cy, s, cor=PELE):
    d.ellipse([cx - 70 * s, cy - 330 * s, cx + 70 * s, cy - 190 * s], fill=cor, outline=O, width=6)
    d.rounded_rectangle([cx - 120 * s, cy - 180 * s, cx + 120 * s, cy + 150 * s], radius=int(60 * s), fill=cor,
                        outline=O, width=6)
    for k in (-1, 1):
        d.rounded_rectangle([cx + k * 120 * s - (0 if k > 0 else 50 * s), cy - 160 * s,
                             cx + k * 120 * s + (50 * s if k > 0 else 0), cy + 100 * s], radius=int(25 * s),
                            fill=cor, outline=O, width=6)
        d.rounded_rectangle([cx + k * 55 * s - 32 * s, cy + 130 * s, cx + k * 55 * s + 32 * s, cy + 330 * s],
                            radius=int(25 * s), fill=cor, outline=O, width=6)


def g_corpo(d, img, t, T, label=True):
    etiqueta(d)
    silhueta(d, 540, 920, 1.05)
    # bactérias pulando pelo corpo e em volta
    for i in range(26):
        a = i * 2.39996
        r = 30 + 210 * math.sqrt((i + 0.5) / 26)
        x = 540 + math.cos(a + T * 0.4) * r * 0.75
        y = 960 + math.sin(a + T * 0.4) * r * 1.05
        bacteria(d, x, y, 0.75, BAC[i % 4], a + T)
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1230, "MAIS BACTÉRIAS QUE CÉLULAS", int(46 * k) + 1, AMARELO)


def c_placar(d, img, t, T):
    selo(d)
    # placar
    d.rounded_rectangle([110, 540, 970, 900], radius=30, fill=(25, 25, 45), outline=O, width=8)
    d.line([(540, 560), (540, 880)], fill=(80, 80, 110), width=6)
    bacteria(d, 320, 620, 1.0, BAC[0], T)
    d.ellipse([720, 590, 790, 660], fill=HUM, outline=O, width=5)
    d.ellipse([742, 612, 768, 638], fill=(120, 30, 40))
    n1 = 38 * ease(t / 1.5); n2 = 30 * ease(t / 1.5)
    rotulo(d, 320, 760, f"{int(round(n1))}", 130, (150, 255, 150), traduzir=False)
    rotulo(d, 760, 760, f"{int(round(n2))}", 130, (255, 170, 170), traduzir=False)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 320, 860, "BACTÉRIAS", int(40 * k) + 1, (255, 255, 255))
        rotulo(d, 760, 860, "CÉLULAS SUAS", int(40 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 960, "TRILHÕES", int(52 * k) + 1, AMARELO)
        # intestino
        for i in range(4):
            d.arc([330 + i * 30, 1030 + (i % 2) * 20, 750 - i * 30, 1190 - (i % 2) * 20], 0, 360,
                  fill=(235, 150, 120), width=14)
        rotulo(d, 540, 1230, "QUASE TODAS NO INTESTINO", int(42 * k) + 1, CIANO)


def c_banheiro(d, img, t, T):
    # vaso sanitário + placar virando
    vx, vy = 540, 980
    d.rounded_rectangle([vx - 150, vy - 300, vx + 150, vy - 170], radius=20, fill=(240, 240, 250), outline=O, width=7)
    d.ellipse([vx - 210, vy - 190, vx + 210, vy + 10], fill=(250, 250, 255), outline=O, width=7)
    d.ellipse([vx - 160, vy - 160, vx + 160, vy - 20], fill=(150, 200, 240), outline=O, width=5)
    d.polygon([(vx - 150, vy - 60), (vx + 150, vy - 60), (vx + 100, vy + 200), (vx - 100, vy + 200)],
              fill=(240, 240, 250), outline=O)
    # bactérias indo embora (descarga)
    for i in range(10):
        a = T * 5 + i * 0.63
        r = 120 * (1 - ((t * 0.6 + i * 0.1) % 1))
        bacteria(d, vx + math.cos(a) * r, vy - 90 + math.sin(a) * r * 0.4, 0.45, BAC[i % 4], a)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 820, 640, "TCHAU!", int(56 * k) + 1, AMARELO)
        rotulo(d, 540, 1240, "O PLACAR PODE VIRAR", int(50 * k) + 1, (150, 255, 170))


def c_cta(d, img, t, T):
    g_corpo(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="BACTÉRIAS!", titulo_y=400, desenho=g_corpo, fundo=(FUNDO1, FUNDO2),
         fala="Seu corpo tem mais bactérias do que células suas!"),
    dict(tipo="fato", titulo="O PLACAR", desenho=c_placar, fundo=((40, 60, 110), (10, 15, 30)),
         fala="São uns trinta e oito trilhões de bactérias, contra trinta trilhões de células, quase todas no intestino."),
    dict(tipo="fato", titulo="A VIRADA", desenho=c_banheiro, fundo=((60, 110, 130), (15, 30, 38)),
         fala="Mas depois de um cocô, o placar pode virar. Jogo decidido no banheiro!"),
    dict(tipo="cta", titulo="BACTÉRIAS!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520, desenho=c_cta,
         fundo=(FUNDO1, FUNDO2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Porque seu corpo..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "bacterias.mp4"))
