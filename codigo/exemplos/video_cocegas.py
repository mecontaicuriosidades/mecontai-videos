"""Você não consegue fazer cócegas em você mesmo (CIÊNCIA BIZARRA #11). Formato v3 + ESTRATÉGIA DA SEMANA 30/11
(15–20 s, 1 fato + 1 virada, corpo humano/"você", selo visual sem fala, opinião da MAIA).
Fatos (Blakemore, Wolpert & Frith, Nature Neuroscience 1998 e J. Cognitive Neuroscience 1999; Scientific American;
Britannica): o cerebelo prevê a sensação do próprio movimento e "apaga" a surpresa, por isso o toque da própria mão
faz bem menos cócegas; num experimento com um robô que repassava o movimento da pessoa, um atraso de ~0,2 s
(200 ms) fez o toque ficar bem mais cocegante."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #11"
PELE = (240, 190, 150); CAMISA = (240, 120, 60); CEREBRO = (245, 160, 185); CEREBELO = (120, 220, 200)
FUNDO1 = (40, 110, 120); FUNDO2 = (10, 30, 36)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def pena(d, x, y, ang, s=1.0, cor=(255, 255, 255)):
    ca, sa = math.cos(ang), math.sin(ang)
    def P(u, v): return (x + (u * ca - v * sa) * s, y + (u * sa + v * ca) * s)
    d.polygon([P(-120, 0), P(-60, -34), P(60, -30), P(120, 0), P(60, 30), P(-60, 34)], fill=cor, outline=O)
    d.line([P(-150, 0), P(120, 0)], fill=O, width=4)


def pessoa(d, cx, cy, s, T, rindo=False, mao_propria=True):
    """Pessoa de frente; mao_propria=True faz cócegas na própria barriga."""
    d.rounded_rectangle([cx - 140 * s, cy + 80 * s, cx + 140 * s, cy + 360 * s], radius=int(60 * s), fill=CAMISA,
                        outline=O, width=6)
    d.ellipse([cx - 90 * s, cy - 100 * s, cx + 90 * s, cy + 90 * s], fill=PELE, outline=O, width=6)
    d.chord([cx - 95 * s, cy - 110 * s, cx + 95 * s, cy + 10 * s], 180, 360, fill=(70, 45, 30), outline=O, width=5)
    if rindo:
        for ex in (-35, 35):
            d.arc([cx + ex * s - 18 * s, cy - 20 * s, cx + ex * s + 18 * s, cy + 5 * s], 200, 340, fill=O, width=5)
        d.chord([cx - 45 * s, cy + 20 * s, cx + 45 * s, cy + 75 * s], 0, 180, fill=(150, 40, 50), outline=O, width=4)
    else:
        for ex in (-35, 35):
            d.ellipse([cx + ex * s - 9 * s, cy - 15 * s, cx + ex * s + 9 * s, cy + 3 * s], fill=O)
            d.line([(cx + ex * s - 20 * s, cy - 18 * s), (cx + ex * s + 20 * s, cy - 18 * s)], fill=O, width=5)
        d.line([(cx - 30 * s, cy + 48 * s), (cx + 30 * s, cy + 48 * s)], fill=O, width=6)
    if mao_propria:
        mx = cx + 20 * s + math.sin(T * 14) * 14 * s
        my = cy + 220 * s
        d.line([(cx + 140 * s, cy + 140 * s), (mx + 40 * s, my)], fill=CAMISA, width=int(42 * s))
        d.ellipse([mx - 40 * s, my - 32 * s, mx + 40 * s, my + 32 * s], fill=PELE, outline=O, width=5)
        for k in range(3):
            fx = mx - 30 * s + k * 22 * s
            d.line([(fx, my - 20 * s), (fx - 10 * s, my - 52 * s + math.sin(T * 14 + k) * 6 * s)], fill=PELE,
                   width=int(14 * s))


def g_cocegas(d, img, t, T, label=True):
    etiqueta(d)
    pessoa(d, 560, 720, 1.15, T, rindo=False)
    if label:
        k = pop(min(1, max(0, t - 0.5) / 0.5))
        if k > 0.05:
            rotulo(d, 860, 640, "NADA...", int(56 * k) + 1, AMARELO)


def c_cerebelo(d, img, t, T):
    selo(d)
    # cérebro de lado com o cerebelo destacado
    bx, by = 420, 760
    d.ellipse([bx - 260, by - 170, bx + 230, by + 150], fill=CEREBRO, outline=O, width=7)
    for k in range(5):
        d.arc([bx - 220 + k * 80, by - 140, bx - 120 + k * 80, by + 20], 200, 340, fill=(200, 110, 140), width=6)
    pul = 1 + 0.06 * math.sin(T * 6)
    d.ellipse([bx + 60, by + 70, bx + 60 + 170 * pul, by + 70 + 120 * pul], fill=CEREBELO, outline=O, width=7)
    for k in range(4):
        d.line([(bx + 80, by + 100 + k * 22), (bx + 210, by + 100 + k * 22)], fill=(60, 150, 140), width=4)
    # balão de pensamento com a mão e um "OK"
    tx, ty = 830, 640
    d.ellipse([tx - 130, ty - 90, tx + 130, ty + 90], fill=(255, 255, 255), outline=O, width=6)
    for r, (x, y) in ((22, (690, 760)), (14, (650, 800))):
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255), outline=O, width=4)
    rotulo(d, tx, ty, "JÁ SEI!", 50, (60, 160, 90))
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 560, 1050, "CEREBELO", int(56 * k) + 1, CEREBELO)
        rotulo(d, 540, 1150, "PREVÊ O PRÓPRIO TOQUE", int(44 * k) + 1, AMARELO)


def c_robo(d, img, t, T):
    # pessoa rindo, braço de robô com pena
    pessoa(d, 330, 760, 0.9, T, rindo=True, mao_propria=False)
    # robô
    rx, ry = 860, 1080
    d.rounded_rectangle([rx - 110, ry - 70, rx + 110, ry + 70], radius=20, fill=(170, 180, 200), outline=O, width=6)
    d.ellipse([rx - 60, ry - 30, rx - 20, ry + 10], fill=CIANO, outline=O, width=4)
    d.ellipse([rx + 20, ry - 30, rx + 60, ry + 10], fill=CIANO, outline=O, width=4)
    ax, ay = rx - 40, ry - 70
    jx, jy = 760, 840
    d.line([(ax, ay), (jx, jy)], fill=(150, 160, 180), width=30)
    hx = 520 + math.sin(T * 12) * 18
    hy = 1000
    d.line([(jx, jy), (hx + 90, hy)], fill=(150, 160, 180), width=26)
    d.ellipse([jx - 22, jy - 22, jx + 22, jy + 22], fill=(90, 100, 120), outline=O, width=4)
    pena(d, hx, hy, 0.3 + math.sin(T * 12) * 0.25, 0.6)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 860, 640, "ATRASO DE", int(44 * k) + 1, (255, 255, 255))
        rotulo(d, 860, 715, idioma.num(0.2, 1) + " s", int(84 * k) + 1, AMARELO, traduzir=False)
        rotulo(d, 330, 1220, "HA HA HA!", int(48 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_cocegas(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="NÃO DÁ!", titulo_y=400, desenho=g_cocegas, fundo=(FUNDO1, FUNDO2),
         fala="Você não consegue fazer cócegas em você mesmo!"),
    dict(tipo="fato", titulo="O ESPIÃO", desenho=c_cerebelo, fundo=((110, 60, 110), (28, 14, 30)),
         fala="O cerebelo prevê o toque da sua mão e apaga a surpresa."),
    dict(tipo="fato", titulo="O ROBÔ", desenho=c_robo, fundo=((60, 70, 120), (15, 18, 35)),
         fala="Mas com um robô atrasando o toque em dois décimos de segundo, a cócega volta! Cérebro estraga-prazeres!"),
    dict(tipo="cta", titulo="NÃO DÁ!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520, desenho=c_cta,
         fundo=(FUNDO1, FUNDO2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Porque você..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "cocegas.mp4"))
