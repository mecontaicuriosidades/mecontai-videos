"""Faz o teste: cruza o dedo do meio sobre o indicador e esfrega a ponta do nariz — parece que você tem dois narizes
(ilusão de Aristóteles) (CIÊNCIA BIZARRA #32). Formato v3 + ESTRATÉGIA DA SEMANA 07/12: avulso "FAZ O TESTE" (fato que
a pessoa testa agora, sentada, em 5 s, sem risco), instrução no 1º segundo, 15–20 s, opinião da MAIA, final em loop.
Fatos (Scientific American "Touching Illusions", 2007/2008; Illusions Index "Aristotle's Illusion"; Popular Science
"Three ancient optical illusions explained by modern science"; Gustavus Adolphus College "The Aristotle Illusion",
2020): com os dedos cruzados, os lados de fora dos dois dedos tocam o mesmo objeto; normalmente esses dois lados nunca
encostam juntos numa coisa só, então o cérebro interpreta como dois objetos (dois narizes / duas bolinhas). Descrita
por Aristóteles. Curiosidade de percepção, sem conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #32"
MAG1 = (190, 70, 130); MAG2 = (42, 8, 32)
PELE = (240, 195, 160); PELE2 = (205, 150, 115); CABELO = (90, 60, 40)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def dedo(d, p0, p1, larg, cor=PELE):
    d.line([p0, p1], fill=O, width=int(larg + 12))
    for p in (p0, p1):
        d.ellipse([p[0] - larg / 2 - 6, p[1] - larg / 2 - 6, p[0] + larg / 2 + 6, p[1] + larg / 2 + 6], fill=O)
    d.line([p0, p1], fill=cor, width=int(larg))
    for p in (p0, p1):
        d.ellipse([p[0] - larg / 2, p[1] - larg / 2, p[0] + larg / 2, p[1] + larg / 2], fill=cor)


def mao_cruzada(d, alvo_x, alvo_y, s, T, esfrega=0.0):
    """Mão vindo de baixo com o dedo do meio cruzado sobre o indicador; as pontas ficam dos dois lados do alvo."""
    dx = 8 * s * math.sin(T * 8) * esfrega
    ax, ay = alvo_x + dx, alvo_y
    bx, by = ax - 10 * s, ay + 330 * s  # base dos dedos (nó)
    # palma/punho
    d.rounded_rectangle([bx - 120 * s, by - 20 * s, bx + 110 * s, by + 220 * s], radius=int(70 * s), fill=PELE, outline=O, width=8)
    d.rounded_rectangle([bx - 80 * s, by + 180 * s, bx + 90 * s, by + 420 * s], radius=int(40 * s), fill=PELE, outline=O, width=8)
    # dedos dobrados (anelar e mindinho) como nós
    for k in (0, 1):
        x = bx + (40 + k * 50) * s
        d.ellipse([x - 32 * s, by - 50 * s, x + 32 * s, by + 10 * s], fill=PELE2, outline=O, width=6)
    larg = 58 * s
    # indicador: sai da esquerda e termina à DIREITA do alvo
    dedo(d, (bx - 70 * s, by), (ax + 48 * s, ay + 30 * s), larg)
    # dedo do meio: sai da direita, cruza por cima e termina à ESQUERDA do alvo
    dedo(d, (bx + 10 * s, by - 10 * s), (ax - 48 * s, ay + 30 * s), larg, cor=(250, 205, 172))
    # polegar
    dedo(d, (bx - 110 * s, by + 120 * s), (bx - 170 * s, by + 20 * s), 64 * s)


def rosto(d, cx, cy, s, T, narizes=1, surpresa=False):
    r = 230 * s
    d.ellipse([cx - r, cy - r * 1.1, cx + r, cy + r * 1.1], fill=PELE, outline=O, width=8)
    d.chord([cx - r, cy - r * 1.1, cx + r, cy + r * 0.2], 180, 360, fill=CABELO, outline=O, width=8)
    for k in (-1, 1):
        ex, ey = cx + k * 85 * s, cy - 10 * s
        rr = (34 if surpresa else 26) * s
        d.ellipse([ex - rr, ey - rr, ex + rr, ey + rr], fill=(255, 255, 255), outline=O, width=5)
        d.ellipse([ex - 12 * s, ey - 12 * s, ex + 12 * s, ey + 12 * s], fill=(40, 26, 18))
    # nariz(es)
    offs = [0] if narizes == 1 else [-70 * s, 70 * s]
    for o in offs:
        nx, ny = cx + o, cy + 70 * s
        d.polygon([(nx, ny - 70 * s), (nx - 38 * s, ny + 30 * s), (nx + 38 * s, ny + 30 * s)], fill=PELE2, outline=O)
        d.ellipse([nx - 40 * s, ny + 5 * s, nx + 40 * s, ny + 45 * s], fill=PELE2, outline=O, width=5)
    by = cy + 170 * s
    if surpresa:
        d.ellipse([cx - 30 * s, by - 20 * s, cx + 30 * s, by + 35 * s], fill=(150, 50, 60), outline=O, width=5)
    else:
        d.arc([cx - 60 * s, by - 30 * s, cx + 60 * s, by + 20 * s], 20, 160, fill=O, width=6)
    return cx, cy + 95 * s  # ponta do nariz


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    nx, ny = rosto(d, 540, 760, 0.95, T)
    mao_cruzada(d, nx, ny, 0.9, T, esfrega=1.0)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1235, "CRUZA E ESFREGA O NARIZ", int(48 * k) + 1, AMARELO)


def c_dois(d, img, t, T):
    selo(d)
    g = ease(min(1, max(0, t - 0.2) / 0.6))
    rosto(d, 540, 790, 0.95, T, narizes=2 if g > 0.5 else 1, surpresa=g > 0.5)
    if g > 0.5:
        rotulo(d, 820, 560, "?!", 80, AMARELO, traduzir=False)
        brilhos(d, 540, 880, 170, T, n=6)
    k = pop(min(1, max(0, t - 1.0) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1150, "DOIS NARIZES!", int(66 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1235, "COM UMA BOLINHA TAMBÉM", int(44 * k) + 1, (140, 230, 255))


def c_motivo(d, img, t, T):
    selo(d)
    # bolinha com os dois dedos cruzados, os lados de fora marcados
    bx, by = 330, 600
    mao_cruzada(d, bx, by, 0.55, T)
    d.ellipse([bx - 26, by - 6, bx + 26, by + 46], fill=(255, 120, 90), outline=O, width=5)
    for k in (-1, 1):
        d.ellipse([bx + k * 30 - 22, by + 17 - 22, bx + k * 30 + 22, by + 17 + 22], outline=AMARELO, width=6)
    # cérebro contando 2
    g = ease(min(1, max(0, t - 0.8) / 0.6))
    cx, cy = 790, 720
    d.ellipse([cx - 160, cy - 110, cx + 160, cy + 110], fill=(245, 160, 190), outline=O, width=7)
    for i in range(4):
        d.arc([cx - 130 + i * 60, cy - 70, cx - 50 + i * 60, cy + 30], 200, 340, fill=(200, 100, 140), width=5)
    if g > 0.05:
        for k in (-1, 1):
            x = cx + k * 70
            d.ellipse([x - 40 * g, cy + 170 - 40 * g, x + 40 * g, cy + 170 + 40 * g], fill=(255, 120, 90), outline=O, width=5)
        rotulo(d, cx, cy + 270, "= 2 OBJETOS", 46, AMARELO)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 330, 1010, "LADOS QUE NUNCA", 40, (140, 230, 255))
        rotulo(d, 330, 1055, "TOCAM JUNTOS", 40, (140, 230, 255))
    k = pop(min(1, max(0, t - 1.8) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1150, "ILUSÃO DE ARISTÓTELES", int(50 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1235, "CÉREBRO TEIMOSO!", int(50 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="2 NARIZES?", titulo_y=400, desenho=g_teste, fundo=(MAG1, MAG2),
         fala="Faz isso agora: cruza esses dois dedos e esfrega a ponta do nariz!"),
    dict(tipo="fato", titulo="DOIS?!", desenho=c_dois, fundo=((80, 170, 210), (10, 36, 60)),
         fala="Parece que você tem dois narizes! Com uma bolinha também funciona."),
    dict(tipo="fato", titulo="O MOTIVO", desenho=c_motivo, fundo=((120, 170, 80), (22, 44, 12)),
         fala="Esses lados dos dedos nunca tocam juntos uma coisa só. Aí o cérebro conta dois! Teimoso!"),
    dict(tipo="cta", titulo="2 NARIZES?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(MAG1, MAG2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não sentiu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "dois_narizes.mp4"))
