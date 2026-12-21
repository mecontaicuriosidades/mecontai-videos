"""Golfinho: dorme com metade do cérebro de cada vez, de olho aberto, e cada um tem um assobio que funciona como nome
(BICHOS INSANOS #36). Vídeo ÚNICO do dia (sem Parte 1/2), "ADIVINHA" A ou B. A = golfinho, B = cachorro. Resposta certa: A.
Fatos: golfinhos fazem sono de ondas lentas unihemisférico — um lado do cérebro dorme enquanto o outro fica acordado, e o
olho do lado oposto ao hemisfério acordado fica aberto (Scientific American "Meet the Animals That Literally Sleep with One
Eye Open"; University of Texas Marine Science Institute "Sleeping Dolphins"); cada golfinho-nariz-de-garrafa cria um
assobio-assinatura próprio, e golfinhos selvagens respondem quando ouvem a cópia do próprio assobio (King & Janik, PNAS 2013;
University of St Andrews; National Geographic)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_cavalo_marinho_p1 import cartao
from video_braco_sobe import membro

SERIE = "BICHOS INSANOS #36"
GOLF = (120, 150, 185); GOLF2 = (205, 220, 235); NAD = (95, 120, 155)
CAO = (200, 150, 90); CAO2 = (150, 100, 55); NARIZ = (40, 30, 30)
MAR1 = (40, 140, 200); MAR2 = (10, 50, 100)
CER = (255, 170, 190); CER2 = (150, 120, 170)
G1 = (255, 190, 90); G2 = (170, 70, 40)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def golfinho(d, cx, cy, s, T, lado=1, olho_aberto=True, dorme_um=False, boca=False):
    """De perfil, nadando pro lado `lado` (1 = direita). (cx, cy) = centro do corpo."""
    w = max(5, int(8 * s)); L = lado
    cy = cy + 8 * math.sin(T * 2.4) * s
    # cauda
    tx = cx - L * 230 * s
    membro(d, [(cx - L * 120 * s, cy + 10 * s), (tx, cy - 10 * s)], 60 * s, GOLF)
    a = 10 * math.sin(T * 5) * s
    d.polygon([(tx, cy - 10 * s), (tx - L * 80 * s, cy - 70 * s + a), (tx - L * 40 * s, cy - 10 * s), (tx - L * 80 * s, cy + 50 * s + a)],
              fill=GOLF, outline=O, width=w)
    # nadadeira dorsal
    d.polygon([(cx - L * 40 * s, cy - 80 * s), (cx - L * 110 * s, cy - 170 * s), (cx + L * 40 * s, cy - 85 * s)], fill=NAD, outline=O, width=w)
    # corpo
    el(d, cx, cy, 190 * s, 92 * s, GOLF, w)
    d.chord([cx - 170 * s, cy - 20 * s, cx + 170 * s, cy + 88 * s], 0, 180, fill=GOLF2)
    # focinho
    fx = cx + L * 175 * s
    el(d, fx + L * 50 * s, cy + 22 * s, 66 * s, 26 * s, GOLF, w)
    d.chord([fx - 16 * s, cy + 18 * s, fx + 116 * s, cy + 48 * s] if L == 1 else [fx - 116 * s, cy + 18 * s, fx + 16 * s, cy + 48 * s], 0, 180, fill=GOLF2)
    if boca: d.line([(fx, cy + 26 * s), (fx + L * 100 * s, cy + 22 * s)], fill=O, width=max(3, w - 2))
    else: d.arc([fx - 10 * s, cy + 6 * s, fx + 20 * s, cy + 36 * s] if L == 1 else [fx - 20 * s, cy + 6 * s, fx + 10 * s, cy + 36 * s], 0, 180, fill=O, width=max(3, w - 3))
    # nadadeira peitoral
    d.polygon([(cx + L * 60 * s, cy + 40 * s), (cx + L * 10 * s, cy + 130 * s), (cx - L * 20 * s, cy + 50 * s)], fill=NAD, outline=O, width=w)
    # olho
    ex, ey = cx + L * 140 * s, cy - 18 * s
    if olho_aberto and not (T % 3.3 < .12 and not dorme_um):
        el(d, ex, ey, 17 * s, 19 * s, O, 0); el(d, ex + L * 5 * s, ey - 6 * s, 6 * s, 6 * s, (255, 255, 255), 0)
    else:
        d.arc([ex - 18 * s, ey - 12 * s, ex + 18 * s, ey + 12 * s], 20, 160, fill=O, width=max(4, int(6 * s)))
    # respiradouro
    el(d, cx + L * 70 * s, cy - 86 * s, 12 * s, 6 * s, O, 0)


def cachorro(d, cx, cy, s, T):
    """Cachorro sentado de frente; (cx, cy) = centro do peito."""
    w = max(5, int(8 * s))
    for sx in (-1, 1):
        el(d, cx + sx * 70 * s, cy + 150 * s, 50 * s, 34 * s, CAO, w)
    el(d, cx, cy + 40 * s, 110 * s, 140 * s, CAO, w)
    el(d, cx, cy + 50 * s, 60 * s, 90 * s, (240, 215, 170), 0)
    rabo = 20 * math.sin(T * 9) * s
    membro(d, [(cx + 100 * s, cy + 140 * s), (cx + 190 * s, cy + 60 * s + rabo)], 30 * s, CAO)
    hx, hy = cx, cy - 140 * s
    for sx in (-1, 1):
        el(d, hx + sx * 100 * s, hy + 20 * s, 40 * s, 80 * s, CAO2, w)
    el(d, hx, hy, 105 * s, 95 * s, CAO, w)
    el(d, hx, hy + 45 * s, 58 * s, 42 * s, (240, 215, 170), max(3, w - 3))
    el(d, hx, hy + 22 * s, 22 * s, 16 * s, NARIZ, 0)
    d.arc([hx - 30 * s, hy + 40 * s, hx, hy + 70 * s], 0, 160, fill=O, width=max(3, w - 3))
    d.arc([hx, hy + 40 * s, hx + 30 * s, hy + 70 * s], 20, 180, fill=O, width=max(3, w - 3))
    el(d, hx + 10 * s, hy + 80 * s, 16 * s, 20 * s, (240, 110, 130), max(3, w - 4))
    for sx in (-1, 1):
        x, y = hx + sx * 42 * s, hy - 22 * s
        if (T + .7) % 2.9 < .12: d.line([(x - 14 * s, y), (x + 14 * s, y)], fill=O, width=w)
        else: el(d, x, y, 13 * s, 15 * s, O, 0); el(d, x + 4 * s, y - 5 * s, 4 * s, 4 * s, (255, 255, 255), 0)


def mar(d, y, T, cor=MAR1):
    d.rectangle([0, y, 1080, 1920], fill=cor); d.line([(0, y), (1080, y)], fill=O, width=8)
    for i in range(7):
        x = (i * 180 + T * 60) % 1260 - 90
        d.arc([x, y + 30 + i % 3 * 50, x + 110, y + 70 + i % 3 * 50], 200, 340, fill=(150, 220, 240), width=7)


def g_adivinha(d, img, t, T, label=True):
    etiqueta(d)
    cartao(d, 285, 870, "A")
    d.rectangle([60, 960, 510, 1130], fill=MAR1)
    golfinho(d, 290, 930, .78, T)
    cartao(d, 795, 870, "B"); cachorro(d, 795, 930, .95, T)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 540, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def cerebro(d, cx, cy, s, acordado_esq, T):
    """Cérebro visto de cima: metade acordada (rosa, brilhando) e metade dormindo (lilás, com z)."""
    for lado in (-1, 1):
        cor = CER if (lado == -1) == acordado_esq else CER2
        el(d, cx + lado * 82 * s, cy, 80 * s, 110 * s, cor, 8)
        for k in range(3):
            y = cy - 60 * s + k * 55 * s
            d.arc([cx + lado * 82 * s - 50 * s, y - 20 * s, cx + lado * 82 * s + 50 * s, y + 20 * s], 200, 340, fill=O, width=5)
    d.line([(cx, cy - 110 * s), (cx, cy + 110 * s)], fill=O, width=8)


def c_metade(d, img, t, T):
    selo(d)
    mar(d, 520, T, MAR2)
    golfinho(d, 540, 1060, 1.25, T, lado=1, olho_aberto=True, dorme_um=True)
    troca = int(t / 2.4) % 2 == 1  # a metade acordada troca de lado
    cerebro(d, 540, 700, .85, not troca, T)
    k = pop(min(1, max(0, t - .4) / .4))
    if k > .05:
        rotulo(d, 330 if not troca else 750, 560, "ACORDADO", int(44 * k) + 1, (255, 220, 230))
        rotulo(d, 750 if not troca else 330, 560, "DORMINDO", int(44 * k) + 1, (210, 200, 255))
    for j in range(3):
        u = ((T * .6) + j / 3) % 1
        x = (800 if not troca else 280) + 40 * u
        rotulo(d, x, 840 - 100 * u, "z", int(28 + 26 * u), (220, 230, 255), traduzir=False)
    k = pop(min(1, max(0, t - 1.6) / .4))
    if k > .05:
        rotulo(d, 540, 1238, "UM OLHO ABERTO!", int(58 * k) + 1, AMARELO)


def c_nome(d, img, t, T):
    selo(d)
    mar(d, 560, T, MAR1)
    golfinho(d, 290, 1000, .85, T, lado=1, boca=t > .3 and t < 2.0)
    golfinho(d, 800, 840, .75, T + 1.3, lado=-1, boca=t > 2.4)
    # ondas de som saindo do primeiro golfinho
    if .3 < t < 2.2:
        for j in range(3):
            r = 40 + ((T * 160 + j * 50) % 150)
            d.arc([450 - r, 1010 - r, 450 + r, 1010 + r], -40, 40, fill=(255, 240, 150), width=8)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05: rotulo(d, 330, 760, "FIIIU-FIU!", int(56 * k) + 1, AMARELO, traduzir=False)
    k = pop(min(1, max(0, t - 1.4) / .4))
    if k > .05: rotulo(d, 780, 640, "É COMIGO!", int(54 * k) + 1, (190, 255, 200))
    k = pop(min(1, max(0, t - 2.6) / .4))
    if k > .05: rotulo(d, 540, 1238, "CHAMADA DE ESCOLA!", int(56 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="METADE!", titulo_y=400, desenho=g_adivinha, fundo=(G1, G2),
         fala="Adivinha: qual desses bichos dorme com metade do cérebro acordada? A ou B?"),
    dict(tipo="fato", titulo="É O A!", desenho=c_metade, fundo=((80, 70, 170), (15, 15, 60)),
         fala="É o A! O golfinho desliga um lado do cérebro de cada vez, e dorme com um olho aberto!"),
    dict(tipo="fato", titulo="TEM NOME!", desenho=c_nome, fundo=((120, 220, 200), (20, 100, 110)),
         fala="E cada golfinho tem um assobio que é o nome dele. Chamou, ele responde!"),
    dict(tipo="cta", titulo="METADE!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(G1, G2),
         fala="Segue a Maia: amanhã tem outro bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "golfinho.mp4"))
