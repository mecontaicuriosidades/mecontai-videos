"""Faz o teste: junta as pontas dos indicadores na frente dos olhos, olha pra longe e aparece uma "salsicha" de dedo
flutuando (CIÊNCIA BIZARRA #27). Formato v3 + ESTRATÉGIA DA SEMANA 07/12: avulso "FAZ O TESTE" (sentado, 5 s, sem
risco), instrução no 1º segundo, 15–20 s, opinião da MAIA, final em loop.
Fatos (Michael Bach, "The notorious Frankfurter Illusion", Optical Illusions & Visual Phenomena; Scientific American
"Seeing in Stereo: Illusions of Depth" e "When the Two Eyes Clash"; Wikipedia "Binocular disparity"): cada olho vê
os dedos de um ângulo um pouco diferente; quando a pessoa foca num ponto longe, os dedos próximos ficam fora do ponto
de fusão e cada olho manda uma imagem deslocada; o cérebro sobrepõe as duas e as pontas dos dedos se juntam no meio,
formando um pedaço de dedo "flutuando" (salsicha). Afastando os dedos um pouco, a salsicha fica solta no ar."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #27"
LILAS1 = (150, 90, 190); LILAS2 = (30, 14, 50)
PELE = (240, 195, 160); PELE2 = (205, 150, 115); UNHA = (250, 222, 212)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def dedo_h(d, x_base, x_ponta, y, larg=86, cor=PELE, alfa=255):
    """Indicador horizontal de x_base até x_ponta (ponta arredondada, unha virada para cima)."""
    c = cor + (alfa,)
    o = O + (alfa,)
    a, b = min(x_base, x_ponta), max(x_base, x_ponta)
    d.rounded_rectangle([a - 6, y - larg / 2 - 6, b + 6, y + larg / 2 + 6], radius=int(larg / 2 + 6), fill=o)
    d.rounded_rectangle([a, y - larg / 2, b, y + larg / 2], radius=int(larg / 2), fill=c)
    dirx = 1 if x_ponta > x_base else -1
    ux = x_ponta - dirx * larg * 0.45
    d.rounded_rectangle([ux - 22, y - larg / 2 + 8, ux + 22, y - 4], radius=10, fill=UNHA + (alfa,), outline=o, width=3)
    # dobrinhas das juntas
    for k in (1.4, 2.6):
        jx = x_ponta - dirx * larg * k
        if a < jx < b:
            d.arc([jx - 14, y - 22, jx + 14, y + 22], 100 if dirx > 0 else 280, 260 if dirx > 0 else 80, fill=PELE2 + (alfa,), width=4)


def pedaco(d, cx, y, comp=230, larg=80):
    """Pedaço de dedo com unha nas duas pontas (a 'salsicha' flutuante)."""
    a, b = cx - comp / 2, cx + comp / 2
    d.rounded_rectangle([a - 6, y - larg / 2 - 6, b + 6, y + larg / 2 + 6], radius=int(larg / 2 + 6), fill=O)
    d.rounded_rectangle([a, y - larg / 2, b, y + larg / 2], radius=int(larg / 2), fill=PELE)
    for ux in (a + larg * 0.45, b - larg * 0.45):
        d.rounded_rectangle([ux - 20, y - larg / 2 + 8, ux + 20, y - 4], radius=10, fill=UNHA, outline=O, width=3)


def punho(d, x, y, lado):
    d.rounded_rectangle([x - 110, y - 70, x + 110, y + 190], radius=70, fill=PELE, outline=O, width=8)
    for k in range(3):
        d.arc([x - 90 + k * 55, y + 40, x - 30 + k * 55, y + 100], 0, 180, fill=PELE2, width=5)


def fundo_longe(d):
    # paisagem distante (o ponto para onde se olha)
    d.polygon([(0, 1060), (200, 900), (380, 1040), (560, 870), (760, 1030), (930, 920), (1080, 1020), (1080, 1100), (0, 1100)],
              fill=(90, 60, 130))
    d.ellipse([820, 600, 900, 680], fill=(255, 230, 150), outline=O, width=4)


def g_teste(d, img, t, T, label=True, salsicha=False):
    etiqueta(d)
    fundo_longe(d)
    y = 800
    folga = 0 if not salsicha else 170 + 15 * math.sin(T * 2)
    punho(d, 130, y + 60, -1)
    punho(d, 950, y + 60, 1)
    dedo_h(d, 150, 540 - folga, y)
    dedo_h(d, 930, 540 + folga, y)
    if salsicha:
        sy = y + 4 * math.sin(T * 3)
        pedaco(d, 540, sy, comp=220)
        brilhos(d, 540, sy, 170, T, n=6)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 600, 1215, "E OLHA PRA LONGE", int(58 * k) + 1, AMARELO)
            rotulo(d, 860, 560, "LONGE", int(40 * k) + 1, (255, 255, 255))


def c_salsicha(d, img, t, T):
    selo(d)
    fundo_longe(d)
    y = 820
    folga = 180 + 15 * math.sin(T * 2)
    dedo_h(d, -40, 540 - folga, y)
    dedo_h(d, 1120, 540 + folga, y)
    g = ease(min(1, t / 0.8))
    sy = y + 6 * math.sin(T * 3)
    pedaco(d, 540, sy, comp=60 + 170 * g)
    brilhos(d, 540, sy, 160, T, n=8)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 640, "DEDO FLUTUANDO!", int(56 * k) + 1, AMARELO)
        rotulo(d, 540, 1200, "SALSICHA DE DEDO", int(48 * k) + 1, (255, 255, 255))


def c_olhos(d, img, t, T):
    selo(d)
    # vista de cima: dois olhos embaixo, dedo perto, ponto longe em cima
    ex = (400, 680); ey = 1130
    for x in ex:
        d.ellipse([x - 55, ey - 40, x + 55, ey + 40], fill=(255, 255, 255), outline=O, width=6)
        d.ellipse([x - 20, ey - 40, x + 20, ey - 5], fill=(60, 120, 200), outline=O, width=3)
    px, py = 540, 560
    d.ellipse([px - 26, py - 26, px + 26, py + 26], fill=AMARELO, outline=O, width=5)
    rotulo(d, px + 130, py, "LONGE", 38, AMARELO)
    g = ease(min(1, t / 0.8))
    for x in ex:
        d.line([(x, ey - 40), (x + (px - x) * g, ey - 40 + (py - ey + 40) * g)], fill=(140, 230, 255), width=7)
    # dedo perto (visto de cima: bolinha)
    fx, fy = 540, 900
    d.ellipse([fx - 40, fy - 40, fx + 40, fy + 40], fill=PELE, outline=O, width=6)
    rotulo(d, fx, fy - 75, "DEDO", 36, (255, 255, 255))
    # as duas "imagens" do dedo, uma para cada olho
    if t > 0.9:
        for sx in (-1, 1):
            d.ellipse([fx + sx * 170 - 34, fy - 34, fx + sx * 170 + 34, fy + 34], fill=PELE + (140,), outline=O, width=4)
        rotulo(d, fx, fy + 90, "2 IMAGENS", 34, (255, 200, 200))
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1230, "O CÉREBRO SOBREPÕE AS PONTAS", int(42 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False, salsicha=True)


CENAS = [
    dict(tipo="gancho", titulo="SALSICHA?", titulo_y=400, desenho=g_teste, fundo=(LILAS1, LILAS2),
         fala="Faz isso agora: encosta as pontas dos dedos na frente dos olhos e olha pra longe!"),
    dict(tipo="fato", titulo="APARECEU!", desenho=c_salsicha, fundo=((40, 130, 120), (6, 30, 30)),
         fala="Surge uma salsicha de dedo flutuando no ar!"),
    dict(tipo="fato", titulo="O MOTIVO", desenho=c_olhos, fundo=((180, 100, 50), (40, 18, 6)),
         fala="Cada olho vê de um ângulo, e o cérebro sobrepõe as pontas. Dedo extra de graça!"),
    dict(tipo="cta", titulo="SALSICHA?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(LILAS1, LILAS2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não viu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "dedo_salsicha.mp4"))
