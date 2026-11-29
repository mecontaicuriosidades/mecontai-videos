"""Soluço de 68 anos (CIÊNCIA BIZARRA #10). Formato v3 + ESTRATÉGIA DA SEMANA 23/11.
Fatos (Guinness World Records, "longest attack of hiccups"; Smithsonian Magazine 2022; Wikipedia "Hiccup";
Straus et al., BioEssays 2003; Live Science): o americano Charles Osborne (Iowa) soluçou de 1922 a 1990 — 68 anos —,
estimados ~430 milhões de soluços pelo Guinness; começou ao levantar um porco. O soluço é uma contração
involuntária do diafragma seguida, ~35 ms depois, do fechamento brusco da glote (cordas vocais), que faz o "hic".
Uma das teorias (Straus et al. 2003): é um reflexo herdado de ancestrais que respiravam por guelras, parecido com o
movimento de respiração dos girinos."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, contador, O
import idioma

SERIE = "CIÊNCIA BIZARRA #10"
PELE = (240, 195, 160); CAMISA = (70, 120, 200); CABELO = (230, 230, 235)
FUNDO1 = (110, 60, 120); FUNDO2 = (30, 14, 36); GIRINO = (80, 110, 70)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def homem(d, cx, cy, s=1.0, T=0.0, pulo=0.0, velho=True):
    """Senhor de busto que dá um tranco (pulo>0 sobe o corpo)."""
    y = cy - pulo * 40 * s
    d.rounded_rectangle([cx - 150 * s, y + 90 * s, cx + 150 * s, y + 330 * s], radius=int(60 * s), fill=CAMISA,
                        outline=O, width=6)
    d.ellipse([cx - 95 * s, y - 100 * s, cx + 95 * s, y + 110 * s], fill=PELE, outline=O, width=6)
    if velho:
        d.chord([cx - 100 * s, y - 110 * s, cx + 100 * s, y + 20 * s], 180, 360, fill=CABELO, outline=O, width=5)
        d.line([(cx - 60 * s, y + 5 * s), (cx + 60 * s, y + 5 * s)], fill=O, width=3)
    # olhos arregalados no tranco
    r = (14 + 6 * pulo) * s
    for ex in (-35, 35):
        d.ellipse([cx + ex * s - r, y - 20 * s - r, cx + ex * s + r, y - 20 * s + r], fill=(255, 255, 255), outline=O, width=4)
        d.ellipse([cx + ex * s - 6 * s, y - 26 * s, cx + ex * s + 6 * s, y - 14 * s], fill=O)
    # boca: bico de "hic"
    d.ellipse([cx - 16 * s, y + 45 * s, cx + 16 * s, y + 70 * s], fill=(150, 50, 60), outline=O, width=4)


def hic(d, x, y, k, cor=AMARELO):
    k = 0.55 + 0.45 * k
    rotulo(d, x, y, "HIC!", int(80 * k) + 1, cor)


def tranco(T, freq=1.3):
    f = (T * freq) % 1
    return max(0, 1 - f * 5)


def g_soluco(d, img, t, T, label=True):
    etiqueta(d)
    p = tranco(T)
    homem(d, 540, 820, 1.35, T, pulo=p)
    hic(d, 850, 640, p)
    hic(d, 230, 720, tranco(T + 0.35), CIANO)


def c_anos(d, img, t, T):
    selo(d)
    p = tranco(T)
    homem(d, 300, 760, 0.9, T, pulo=p)
    hic(d, 300, 560, p)
    # calendário
    d.rounded_rectangle([560, 560, 960, 900], radius=20, fill=(45, 50, 80), outline=O, width=6)
    d.rectangle([560, 560, 960, 640], fill=(220, 60, 60), outline=O, width=6)
    rotulo(d, 760, 720, "1922", 64, (255, 255, 255), traduzir=False)
    rotulo(d, 760, 810, "1990", 64, AMARELO, traduzir=False)
    rotulo(d, 600, 1000, "CHARLES OSBORNE · EUA", 46, CIANO)
    contador(d, 540, 1100, 430, t, 1.6, 96, " MILHÕES", AMARELO)
    kk = pop(min(1, max(0, t - 1.4) / 0.5))
    if kk > 0.05:
        rotulo(d, 540, 1200, "DE SOLUÇOS", int(50 * kk) + 1, (255, 255, 255))


def c_diafragma(d, img, t, T):
    selo(d)
    p = tranco(T, 0.9)
    # pulmões + diafragma (arco) que dá o tranco; cordas vocais que fecham
    for x in (390, 690):
        d.ellipse([x - 120, 640, x + 120, 980], fill=(240, 140, 150), outline=O, width=6)
    d.line([(540, 540), (540, 700)], fill=(240, 140, 150), width=40)
    yb = 1010 + 50 * p
    d.arc([240, yb - 120, 840, yb + 120], 180, 360, fill=CIANO, width=22)
    # cordas vocais no topo
    gap = 26 * (1 - p)
    d.line([(470, 560), (540 - gap, 600)], fill=AMARELO, width=12)
    d.line([(610, 560), (540 + gap, 600)], fill=AMARELO, width=12)
    hic(d, 820, 560, p)
    kk = pop(min(1, max(0, t - 0.3) / 0.5))
    if kk > 0.05:
        rotulo(d, 540, 1170, "DIAFRAGMA", int(52 * kk) + 1, CIANO)
        rotulo(d, 250, 520, "CORDAS VOCAIS", int(36 * kk) + 1, AMARELO)


def girino(d, cx, cy, s, T):
    d.ellipse([cx - 70 * s, cy - 55 * s, cx + 70 * s, cy + 55 * s], fill=GIRINO, outline=O, width=5)
    pts = []
    for i in range(12):
        x = cx + 60 * s + i * 16 * s
        pts.append((x, cy + math.sin(T * 8 + i * 0.6) * 18 * s))
    d.line(pts, fill=GIRINO, width=int(22 * s), joint="curve")
    d.ellipse([cx - 45 * s, cy - 25 * s, cx - 15 * s, cy + 5 * s], fill=(255, 255, 255), outline=O, width=3)
    d.ellipse([cx - 36 * s, cy - 16 * s, cx - 24 * s, cy - 4 * s], fill=O)
    # guelras
    for k in range(3):
        d.arc([cx + 5 * s + k * 14 * s, cy - 25 * s, cx + 35 * s + k * 14 * s, cy + 25 * s], 270, 90, fill=(30, 50, 30),
              width=4)


def c_girino(d, img, t, T):
    selo(d)
    girino(d, 280, 800, 1.5, T)
    p = tranco(T)
    homem(d, 880, 860, 0.7, T, pulo=p, velho=False)
    rotulo(d, 720, 800, "=", 90, (255, 255, 255), traduzir=False)
    kk = pop(min(1, max(0, t - 0.4) / 0.5))
    if kk > 0.05:
        rotulo(d, 280, 1010, "GUELRAS", int(50 * kk) + 1, (150, 230, 140))
        rotulo(d, 540, 1170, "HERANÇA DOS GIRINOS?", int(48 * kk) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_soluco(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="68 ANOS!", titulo_y=400, desenho=g_soluco, fundo=(FUNDO1, FUNDO2),
         fala="Esse homem soluçou sem parar por sessenta e oito anos! E o fim é o mais louco."),
    dict(tipo="fato", titulo="RECORDE", desenho=c_anos, fundo=((60, 70, 120), (15, 18, 35)),
         fala="Segue a Maia, que tem mais: foram uns quatrocentos e trinta milhões de soluços!"),
    dict(tipo="fato", titulo="O TRANCO", desenho=c_diafragma, fundo=((120, 50, 60), (30, 12, 15)),
         fala="O soluço é um tranco do diafragma, e as cordas vocais fecham de repente: hic!"),
    dict(tipo="fato", titulo="SOMOS GIRINOS?", desenho=c_girino, fundo=((40, 100, 80), (10, 28, 22)),
         fala="E uma teoria diz que é herança dos girinos, que respiram por guelras. Somos meio sapo!"),
    dict(tipo="cta", titulo="68 ANOS!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520, desenho=c_cta,
         fundo=(FUNDO1, FUNDO2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Porque esse homem..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "soluco.mp4"))
