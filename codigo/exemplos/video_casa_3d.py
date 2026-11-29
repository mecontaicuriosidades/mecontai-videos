"""Casa impressa em 3D (TECNOLOGIA INSANA #8). Formato v3 + ESTRATÉGIA DA SEMANA 23/11.
Fatos (Apis Cor/PIK, Stupino, região de Moscou, fev/2017 — designboom, 3D Printing Industry, all3dp, IBTimes): as
paredes de uma casinha de ~38 m² foram impressas no próprio terreno em 24 horas de impressão, por uma impressora
que fica NO MEIO da obra e gira como um guindaste; a impressora espreme uma massa de concreto em camadas, como
pasta de dente, e sobe as paredes. Wolf Ranch (Georgetown, Texas): ICON + Lennar, 100 casas impressas em 3D,
anunciado e reportado como o maior bairro impresso em 3D do mundo (NBC News 2025, Dwell, IFLScience)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, contador, O
import idioma

SERIE = "TECNOLOGIA INSANA #8"
CONCRETO = (190, 185, 175); CONCRETO2 = (150, 145, 138); METAL = (255, 150, 40); METAL2 = (90, 95, 110)
CEU1 = (60, 120, 170); CEU2 = (15, 35, 60); CHAO = (110, 85, 60)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def paredes(d, x0, x1, ybase, h, camada=18):
    """Parede feita de camadas (listras) até a altura h."""
    n = int(h // camada)
    for i in range(n):
        y = ybase - (i + 1) * camada
        d.rounded_rectangle([x0, y, x1, y + camada], radius=8, fill=CONCRETO if i % 2 else CONCRETO2, outline=O, width=2)
    return ybase - n * camada


def impressora(d, cx, ybase, ang, alt=380, bico_y=None):
    """Impressora de braço giratório no centro da obra: torre + braço + bico."""
    d.rectangle([cx - 30, ybase - alt, cx + 30, ybase], fill=METAL2, outline=O, width=5)
    d.rectangle([cx - 70, ybase - 20, cx + 70, ybase + 10], fill=METAL2, outline=O, width=5)
    L = 330 * math.cos(ang)
    ty = ybase - alt + 20
    d.rectangle([min(cx, cx + L) - 10, ty - 22, max(cx, cx + L) + 10, ty + 22], fill=METAL, outline=O, width=5)
    by = bico_y if bico_y is not None else ybase - 120
    bx = cx + L
    d.rectangle([bx - 14, ty, bx + 14, by], fill=METAL2, outline=O, width=4)
    d.polygon([(bx - 26, by), (bx + 26, by), (bx, by + 30)], fill=METAL, outline=O)
    return bx, by + 30


def g_casa(d, img, t, T, label=True):
    etiqueta(d)
    ybase = 1180
    d.rectangle([0, ybase, 1080, 1920], fill=CHAO)
    k = min(1, 0.35 + t / 3.5)
    h = 300 * k
    topo = paredes(d, 170, 330, ybase, h)
    paredes(d, 750, 910, ybase, h)
    paredes(d, 330, 750, ybase, h * 0.35)
    ang = T * 1.6
    bx, by = impressora(d, 540, ybase, ang, alt=470, bico_y=topo - 60)
    d.ellipse([bx - 16, by - 4, bx + 16, by + 22], fill=CONCRETO, outline=O, width=3)
    if label:
        contador(d, 540, 590, 24, t, 1.2, 100, " HORAS", AMARELO)


def c_meio(d, img, t, T):
    selo(d)
    # vista de cima: círculo do giro, impressora no meio, paredes da casa
    cx, cy = 540, 860
    d.rounded_rectangle([220, 580, 860, 1140], radius=12, outline=CONCRETO, width=26)
    d.line([(540, 580), (540, 900)], fill=CONCRETO, width=22)
    ang = T * 1.4
    d.ellipse([cx - 330, cy - 330, cx + 330, cy + 330], outline=CIANO, width=4)
    x, y = cx + math.cos(ang) * 300, cy + math.sin(ang) * 300
    d.line([(cx, cy), (x, y)], fill=METAL, width=30)
    d.ellipse([cx - 50, cy - 50, cx + 50, cy + 50], fill=METAL2, outline=O, width=6)
    d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=METAL, outline=O, width=5)
    kk = pop(min(1, max(0, t - 0.4) / 0.5))
    if kk > 0.05:
        rotulo(d, 540, 1230, "RÚSSIA · 2017", int(52 * kk) + 1, (255, 255, 255))


def c_pasta(d, img, t, T):
    selo(d)
    # bico grande espremendo um cordão de concreto em zigue-zague
    ybase = 1150
    for i in range(5):
        y = ybase - i * 60
        d.rounded_rectangle([170, y - 60, 910, y], radius=28, fill=CONCRETO if i % 2 else CONCRETO2, outline=O, width=4)
    k = (T * 0.5) % 1
    x = 170 + 740 * k
    y = ybase - 5 * 60
    d.rounded_rectangle([170, y - 60, x, y], radius=28, fill=CONCRETO, outline=O, width=4)
    d.rectangle([x - 40, 540, x + 40, y - 120], fill=METAL2, outline=O, width=5)
    d.polygon([(x - 70, y - 120), (x + 70, y - 120), (x + 25, y - 50), (x - 25, y - 50)], fill=METAL, outline=O)
    kk = pop(min(1, max(0, t - 0.4) / 0.5))
    if kk > 0.05:
        rotulo(d, 540, 1230, "CAMADA POR CAMADA", int(50 * kk) + 1, AMARELO)


def casinha(d, x, y, s, cor):
    d.rectangle([x - 50 * s, y - 60 * s, x + 50 * s, y], fill=cor, outline=O, width=4)
    d.polygon([(x - 62 * s, y - 60 * s), (x + 62 * s, y - 60 * s), (x, y - 110 * s)], fill=(200, 90, 70), outline=O)
    d.rectangle([x - 12 * s, y - 32 * s, x + 12 * s, y], fill=(80, 60, 50))


def c_bairro(d, img, t, T):
    selo(d)
    n = int(min(1, t / 2.0) * 20)
    for i in range(20):
        r, c = divmod(i, 5)
        x = 170 + c * 185
        y = 680 + r * 135
        if i < n:
            casinha(d, x, y, 0.9, CONCRETO if (r + c) % 2 else CONCRETO2)
    contador(d, 540, 1210, 100, t, 1.8, 84, " CASAS", AMARELO)


def c_cta(d, img, t, T):
    g_casa(d, img, t + 3, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="IMPRESSA!", titulo_y=400, desenho=g_casa, fundo=(CEU1, CEU2),
         fala="Essa casa foi impressa em vinte e quatro horas! E o fim é o mais louco."),
    dict(tipo="fato", titulo="NO MEIO DA OBRA", desenho=c_meio, fundo=((50, 60, 90), (12, 15, 28)),
         fala="Foi na Rússia, em 2017. Segue a Maia, que tem mais: a impressora ficou no meio da obra, girando."),
    dict(tipo="fato", titulo="PASTA DE DENTE", desenho=c_pasta, fundo=((90, 70, 50), (25, 18, 12)),
         fala="Ela espreme concreto feito pasta de dente e sobe as paredes. Confeiteira de cimento!"),
    dict(tipo="fato", titulo="BAIRRO INTEIRO", desenho=c_bairro, fundo=((40, 100, 90), (10, 28, 25)),
         fala="E no Texas já existe um bairro com cem casas impressas: o maior do mundo."),
    dict(tipo="cta", titulo="IMPRESSA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520, desenho=c_cta,
         fundo=(CEU1, CEU2),
         fala="Segue a Maia: amanhã tem mais Tecnologia Insana! Porque essa casa..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "casa_3d.mp4"))
