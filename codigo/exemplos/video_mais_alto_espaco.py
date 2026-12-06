"""Você fica mais alto no espaço (CIÊNCIA BIZARRA #23). Formato v3 + ESTRATÉGIA DA SEMANA 30/11
(15–20 s, corpo humano/"você", selo visual sem fala, 1 frase de opinião da MAIA). Convite sem a palavra proibida.
Fatos (Scientific American / Space.com "Strange but True: Astronauts Get Taller in Space"; NASA NTRS 20110023150;
NASA Twins Study — Scott Kelly cresceu ~5 cm / 2 polegadas): sem a gravidade comprimindo a coluna, os discos entre
as vértebras se expandem e a coluna se alonga; astronautas ficam até ~3% mais altos (≈5 cm numa pessoa de 1,80 m);
de volta à Terra a altura volta ao normal, e dor nas costas é queixa comum dos astronautas. Curiosidade, sem
conselho médico."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, terra, O
import idioma

SERIE = "CIÊNCIA BIZARRA #23"
ESPACO1 = (30, 30, 80); ESPACO2 = (4, 4, 18)
TRAJE = (240, 240, 245); VISOR = (90, 170, 230); PELE = (235, 190, 150)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def astronauta(d, cx, base, s, alto=0.0, T=0.0, flutua=True):
    """Astronauta em pé; alto 0..1 estica o tronco. base = linha dos pés."""
    dy = (math.sin(T * 1.5) * 12 * s) if flutua else 0
    base = base + dy
    tronco = (200 + 60 * alto) * s
    # pernas
    for k in (-1, 1):
        d.rounded_rectangle([cx + k * 45 * s - 30 * s, base - 170 * s, cx + k * 45 * s + 30 * s, base],
                            radius=int(25 * s), fill=TRAJE, outline=O, width=5)
        d.rounded_rectangle([cx + k * 45 * s - 36 * s, base - 30 * s, cx + k * 45 * s + 36 * s, base + 10 * s],
                            radius=int(12 * s), fill=(180, 180, 190), outline=O, width=4)
    topo = base - 170 * s - tronco
    # mochila + tronco
    d.rounded_rectangle([cx - 105 * s, topo + 10 * s, cx + 105 * s, base - 150 * s], radius=int(40 * s),
                        fill=(200, 200, 210), outline=O, width=5)
    d.rounded_rectangle([cx - 90 * s, topo, cx + 90 * s, base - 160 * s], radius=int(40 * s), fill=TRAJE,
                        outline=O, width=6)
    d.rectangle([cx - 40 * s, topo + 60 * s, cx + 40 * s, topo + 110 * s], fill=(80, 140, 220), outline=O)
    # braços
    for k in (-1, 1):
        d.line([(cx + k * 85 * s, topo + 40 * s), (cx + k * 150 * s, topo + 150 * s)], fill=TRAJE,
               width=int(50 * s))
    # capacete
    hy = topo - 75 * s
    d.ellipse([cx - 85 * s, hy - 85 * s, cx + 85 * s, hy + 85 * s], fill=TRAJE, outline=O, width=6)
    d.ellipse([cx - 60 * s, hy - 50 * s, cx + 60 * s, hy + 50 * s], fill=VISOR, outline=O, width=4)
    d.ellipse([cx - 40 * s, hy - 35 * s, cx + 10 * s, hy - 5 * s], fill=(200, 235, 255))
    return hy - 85 * s


def regua(d, x, y_baixo, y_cima, cor=AMARELO):
    d.line([(x, y_baixo), (x, y_cima)], fill=cor, width=6)
    for y in (y_baixo, y_cima):
        d.line([(x - 22, y), (x + 22, y)], fill=cor, width=6)


def g_altura(d, img, t, T, label=True):
    etiqueta(d)
    terra(d, 900, 1190, 140, T, rosto=False)
    a = 0.5 - 0.5 * math.cos(T * 1.3) if label else 1.0
    base = 1200
    terra_topo = base - 170 - 200 - 160
    topo = astronauta(d, 440, base, 1.0, alto=a, T=T, flutua=False)
    d.line([(240, terra_topo), (640, terra_topo)], fill=(255, 255, 255), width=4)
    regua(d, 700, terra_topo, min(terra_topo - 4, topo))
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            rotulo(d, 830, 610, "+5 CM", int(70 * k) + 1, AMARELO)
            rotulo(d, 640, 1240, "EM ÓRBITA", int(46 * k) + 1, (255, 255, 255))


def coluna(d, cx, y0, n, esp, larg=120, disco=(120, 200, 255)):
    for i in range(n):
        y = y0 + i * (60 + esp)
        d.rounded_rectangle([cx - larg / 2, y, cx + larg / 2, y + 60], radius=16, fill=(240, 230, 210), outline=O,
                            width=4)
        d.polygon([(cx + larg / 2, y + 15), (cx + larg / 2 + 50, y + 30), (cx + larg / 2, y + 45)],
                  fill=(240, 230, 210), outline=O)
        if i < n - 1:
            d.ellipse([cx - larg / 2 + 10, y + 60, cx + larg / 2 - 10, y + 60 + esp], fill=disco, outline=O, width=3)


def c_coluna(d, img, t, T):
    selo(d)
    g = ease(min(1, max(0, t - 0.6) / 1.4))
    coluna(d, 300, 560, 6, 18, larg=110)
    coluna(d, 760, 560, 6, 18 + 26 * g, larg=110)
    rotulo(d, 300, 1180, "NA TERRA", 44, (255, 255, 255))
    rotulo(d, 760, 1180, "NO ESPAÇO", 44, AMARELO)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1235, "OS DISCOS SE EXPANDEM", int(44 * k) + 1, (150, 220, 255))


def c_volta(d, img, t, T):
    terra(d, 540, 1330, 300, T, rosto=False)
    g = ease(min(1, max(0, t - 0.5) / 1.2))
    astronauta(d, 540, 1040, 0.8, alto=1 - g, T=T, flutua=False)
    seta(d, 820, 560, 820, 760, cor=AMARELO)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 820, 520, "ENCOLHE", int(48 * k) + 1, AMARELO)
        rotulo(d, 250, 640, "AI, AS COSTAS!", int(46 * k) + 1, (255, 170, 170))


def c_cta(d, img, t, T):
    g_altura(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="MAIS ALTO!", titulo_y=400, desenho=g_altura, fundo=(ESPACO1, ESPACO2),
         fala="Você fica até cinco centímetros mais alto no espaço!"),
    dict(tipo="fato", titulo="A COLUNA", desenho=c_coluna, fundo=((60, 50, 110), (12, 10, 28)),
         fala="Sem gravidade, os discos entre as vértebras se expandem e a coluna estica."),
    dict(tipo="fato", titulo="A VOLTA", desenho=c_volta, fundo=((40, 80, 140), (8, 16, 34)),
         fala="Na Terra, encolhe tudo de volta, e dor nas costas é comum. Promoção que não dura!"),
    dict(tipo="cta", titulo="MAIS ALTO!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(ESPACO1, ESPACO2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Porque você..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "mais_alto_espaco.mp4"))
