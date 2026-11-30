"""Rato-toupeira-pelado, Parte 1 (BICHOS INSANOS #15). Formato v3 + ESTRATÉGIA DA SEMANA 30/11
(15–20 s, 1 fato + 1 virada, selo visual sem fala, 1 frase de opinião da MAIA). Convite sem a palavra proibida.
Fatos (Buffenstein, eLife 2018; Univ. Rochester / Gorbunova lab; San Diego Zoo; EarthSky): o rato-toupeira-pelado
(Heterocephalus glaber) vive em túneis no leste da África (Quênia, Etiópia, Somália); passa de 37 anos em cativeiro,
cerca de 10 vezes mais que um camundongo/rato comum do mesmo tamanho (2–3 anos); o risco de morrer quase não
aumenta com a idade ("quase não envelhece") e câncer é raríssimo nele."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "BICHOS INSANOS #15"
PELE = (245, 175, 170); PELE2 = (215, 135, 135); DENTE = (255, 235, 170)
TERRA1 = (120, 80, 50); TERRA2 = (40, 24, 14); TUNEL = (70, 45, 28)
CINZA = (150, 150, 160)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def rato_pelado(d, cx, cy, s=1.0, T=0.0, lado=1, olho_fechado=False, cor=None):
    """Rato-toupeira-pelado de lado: corpo rosado enrugado, dentões pra fora, olhinho miúdo. lado=1 olha à direita."""
    L = lado
    c1 = cor or PELE
    passo = math.sin(T * 7) * 8 * s
    # rabinho fino
    d.line([(cx - L * 150 * s, cy + 20 * s), (cx - L * 215 * s, cy + 45 * s)], fill=PELE2, width=int(10 * s))
    # patinhas
    for px, fase in ((-95, 0), (-40, 1), (70, 0), (120, 1)):
        dy = passo if fase else -passo
        x = cx + L * px * s
        d.line([(x, cy + 50 * s), (x + L * 6 * s, cy + 92 * s + dy)], fill=PELE2, width=int(16 * s))
    # corpo (salsicha)
    d.rounded_rectangle([cx - 165 * s, cy - 70 * s, cx + 165 * s, cy + 75 * s], radius=int(72 * s), fill=c1,
                        outline=O, width=6)
    # rugas
    for k in range(5):
        x = cx + L * (-110 + k * 45) * s
        d.arc([x - 22 * s, cy - 50 * s, x + 22 * s, cy + 40 * s], 200, 340, fill=PELE2, width=int(4 * s) + 1)
    # cabeça
    hx = cx + L * 165 * s
    d.ellipse([hx - 70 * s, cy - 60 * s, hx + 70 * s, cy + 55 * s], fill=c1, outline=O, width=6)
    # dentões pra fora da boca
    tx = hx + L * 55 * s
    for k in (-1, 1):
        x0 = tx + k * 9 * s
        d.rounded_rectangle([min(x0 - 8 * s, x0 + 8 * s), cy + 10 * s, max(x0 - 8 * s, x0 + 8 * s), cy + 62 * s],
                            radius=int(4 * s), fill=DENTE, outline=O, width=4)
    # bigodinhos
    for k in (-1, 1):
        d.line([(hx + L * 40 * s, cy - 5 * s), (hx + L * 95 * s, cy - 5 * s + k * 22 * s)], fill=O, width=3)
    # olhinho
    ex, ey = hx + L * 18 * s, cy - 22 * s
    if olho_fechado:
        d.line([(ex - 8 * s, ey), (ex + 8 * s, ey)], fill=O, width=4)
    else:
        d.ellipse([ex - 6 * s, ey - 6 * s, ex + 6 * s, ey + 6 * s], fill=O)


def rato_comum(d, cx, cy, s=1.0, T=0.0):
    d.ellipse([cx - 70 * s, cy - 40 * s, cx + 70 * s, cy + 40 * s], fill=CINZA, outline=O, width=5)
    d.ellipse([cx + 40 * s, cy - 45 * s, cx + 100 * s, cy + 15 * s], fill=CINZA, outline=O, width=5)
    d.ellipse([cx + 35 * s, cy - 75 * s, cx + 75 * s, cy - 35 * s], fill=(230, 170, 180), outline=O, width=4)
    d.ellipse([cx + 72 * s, cy - 22 * s, cx + 82 * s, cy - 12 * s], fill=O)
    d.line([(cx - 70 * s, cy + 10 * s), (cx - 130 * s, cy + 30 * s + math.sin(T * 5) * 8)], fill=CINZA, width=6)


def bolo(d, cx, cy, s, T, velas=5):
    d.rounded_rectangle([cx - 110 * s, cy - 60 * s, cx + 110 * s, cy + 40 * s], radius=int(14 * s),
                        fill=(250, 220, 235), outline=O, width=5)
    d.rectangle([cx - 110 * s, cy - 10 * s, cx + 110 * s, cy + 5 * s], fill=(230, 90, 140))
    for i in range(velas):
        x = cx - 80 * s + i * (160 * s / max(1, velas - 1))
        d.rectangle([x - 6 * s, cy - 110 * s, x + 6 * s, cy - 60 * s], fill=CIANO, outline=O, width=2)
        f = 10 * s + 3 * math.sin(T * 9 + i)
        d.ellipse([x - 7 * s, cy - 110 * s - f * 2, x + 7 * s, cy - 110 * s], fill=AMARELO)


def g_rato(d, img, t, T, label=True):
    etiqueta(d)
    rato_pelado(d, 430, 900, 1.25, T)
    bolo(d, 430, 690, 0.75, T, velas=6)
    rato_comum(d, 860, 1080, 0.8, T)
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            rotulo(d, 400, 1120, "10 VEZES MAIS", int(50 * k) + 1, AMARELO)
            rotulo(d, 860, 1190, "RATO: ~3 ANOS", int(40 * k) + 1, (230, 230, 235))


def c_tuneis(d, img, t, T):
    selo(d)
    # mapa: chão em corte com túneis
    d.rectangle([60, 600, 1020, 1240], fill=TERRA2, outline=O, width=6)
    d.rectangle([60, 520, 1020, 600], fill=(90, 150, 70), outline=O, width=6)
    caminhos = [[(120, 720), (400, 720), (520, 860), (900, 860)], [(520, 860), (560, 1080), (960, 1080)],
                [(400, 720), (330, 1000), (150, 1000)]]
    for c in caminhos:
        d.line(c, fill=TUNEL, width=70, joint="curve")
    # ratinhos andando nos túneis
    andar = (T * 0.15) % 1
    rato_pelado(d, 260 + 220 * andar, 712, 0.38, T)
    rato_pelado(d, 760 - 160 * andar, 1072, 0.38, T, lado=-1)
    rato_pelado(d, 700, 852, 0.38, T)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 560, "ÁFRICA", int(50 * k) + 1, (255, 255, 255))
        rotulo(d, 300, 1170, "TÚNEIS", int(46 * k) + 1, AMARELO)


def c_imortal(d, img, t, T):
    # rato com escudo e relógio parado
    rato_pelado(d, 360, 860, 1.0, T)
    # escudo
    sx, sy = 820, 760
    d.polygon([(sx - 120, sy - 130), (sx + 120, sy - 130), (sx + 110, sy + 40), (sx, sy + 150), (sx - 110, sy + 40)],
              fill=(60, 170, 110), outline=O, width=7)
    d.line([(sx, sy - 90), (sx, sy + 90)], fill=(255, 255, 255), width=22)
    d.line([(sx - 70, sy - 10), (sx + 70, sy - 10)], fill=(255, 255, 255), width=22)
    # relógio parado
    rx, ry = 300, 580
    d.ellipse([rx - 85, ry - 85, rx + 85, ry + 85], fill=(250, 250, 250), outline=O, width=7)
    d.line([(rx, ry), (rx, ry - 60)], fill=O, width=8)
    d.line([(rx, ry), (rx + 40, ry + 10)], fill=O, width=8)
    brilhos(d, 360, 860, 250, T * 0.6, n=8, cor=AMARELO)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 400, 1100, "QUASE NÃO ENVELHECE", int(48 * k) + 1, AMARELO)
        rotulo(d, 800, 990, "CÂNCER: RARÍSSIMO", int(42 * k) + 1, (150, 255, 170))


def c_cta(d, img, t, T):
    g_rato(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="37 ANOS!", titulo_y=400, desenho=g_rato, fundo=(TERRA1, TERRA2),
         fala="Esse rato pelado vive mais de trinta e sete anos, dez vezes um rato!"),
    dict(tipo="fato", titulo="RATO-TOUPEIRA", desenho=c_tuneis, fundo=((90, 60, 40), (25, 15, 8)),
         fala="É o rato-toupeira-pelado, dos túneis da África."),
    dict(tipo="fato", titulo="NÃO ENVELHECE", desenho=c_imortal, fundo=((60, 50, 100), (15, 12, 30)),
         fala="Quase não envelhece e quase nunca tem câncer. Dentuço imortal!"),
    dict(tipo="cta", titulo="37 ANOS!", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520, desenho=c_cta,
         fundo=(TERRA1, TERRA2),
         fala="O maior superpoder vem depois: segue a Maia pra ver a parte dois às seis! Porque esse rato..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "rato_toupeira_p1.mp4"))
