"""Faz o teste: tenta enrolar a língua em tubo — e a "regra genética" da escola é mito (CIÊNCIA BIZARRA #35).
Formato v3 + ESTRATÉGIA DA SEMANA 07/12: avulso "FAZ O TESTE" (testável agora, sentado, em 5 s, sem risco), instrução no
1º segundo, 15–20 s, opinião da MAIA, final em loop.
Fatos (John H. McDonald, Univ. of Delaware, "Myths of Human Genetics: Tongue rolling"; Wikipedia "Tongue rolling";
PBS NewsHour "The genetic myth textbooks get wrong"): entre 65% e 81% das pessoas conseguem enrolar a língua; Sturtevant
(1940) propôs um gene dominante simples e isso foi parar nos livros escolares, mas Matlock (1952) achou pares de gêmeos
idênticos em que um enrola e o outro não (7 de 33 pares), então não é herança simples de um gene. Curiosidade, sem
conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #35"
LIM1 = (150, 200, 70); LIM2 = (24, 50, 10)
PELE = (240, 195, 160); PELE2 = (205, 150, 115); LINGUA = (235, 95, 115); LINGUA2 = (190, 60, 85)
VERDE = (90, 220, 120); VERM = (240, 70, 70)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def rosto(d, cx, cy, s, T, enrola=1.0, cabelo=(60, 40, 30), olho_fechado=False):
    """Rosto de frente com a boca aberta e a língua pra fora. enrola 1 = tubo (U), 0 = língua chata."""
    w = max(4, int(8 * s))
    r = 220 * s
    d.ellipse([cx - r, cy - r * 1.12, cx + r, cy + r * 1.08], fill=PELE, outline=O, width=w)
    d.chord([cx - r, cy - r * 1.12, cx + r, cy + r * 0.05], 180, 360, fill=cabelo, outline=O, width=w)
    for k in (-1, 1):
        ex, ey = cx + k * 80 * s, cy - 15 * s
        if olho_fechado:
            d.arc([ex - 26 * s, ey - 12 * s, ex + 26 * s, ey + 16 * s], 200, 340, fill=O, width=max(3, int(7 * s)))
        else:
            d.ellipse([ex - 26 * s, ey - 26 * s, ex + 26 * s, ey + 26 * s], fill=(255, 255, 255), outline=O, width=max(3, int(5 * s)))
            d.ellipse([ex - 11 * s, ey - 11 * s, ex + 11 * s, ey + 11 * s], fill=(40, 26, 18))
    d.polygon([(cx, cy + 10 * s), (cx - 26 * s, cy + 70 * s), (cx + 26 * s, cy + 70 * s)], fill=PELE2, outline=O)
    # boca aberta
    by = cy + 140 * s
    d.ellipse([cx - 80 * s, by - 40 * s, cx + 80 * s, by + 50 * s], fill=(90, 20, 30), outline=O, width=w)
    # língua pra fora
    lw = (95 - 35 * enrola) * s
    top, bot = by - 5 * s, by + 150 * s
    d.rounded_rectangle([cx - lw, top, cx + lw, bot], radius=int(lw * 0.9), fill=LINGUA, outline=O, width=w)
    if enrola > 0.2:
        # bordas que sobem (tubo): lóbulos laterais mais escuros + buraco do tubo na ponta
        for k in (-1, 1):
            x = cx + k * lw * 0.62
            d.line([(x, top + 20 * s), (x, bot - 25 * s)], fill=LINGUA2, width=int(20 * s * enrola) + 1)
        d.ellipse([cx - lw * 0.38, bot - 45 * s, cx + lw * 0.38, bot - 10 * s], fill=(120, 30, 45), outline=O, width=max(2, int(4 * s)))
    else:
        d.line([(cx, top + 25 * s), (cx, bot - 30 * s)], fill=LINGUA2, width=max(3, int(6 * s)))
    return cx, bot


def marca_ok(d, x, y, ok, s=1.0):
    if ok:
        d.line([(x - 40 * s, y), (x - 10 * s, y + 32 * s), (x + 45 * s, y - 35 * s)], fill=O, width=int(26 * s))
        d.line([(x - 40 * s, y), (x - 10 * s, y + 32 * s), (x + 45 * s, y - 35 * s)], fill=VERDE, width=int(16 * s))
    else:
        for a, b in (((-35, -35), (35, 35)), ((35, -35), (-35, 35))):
            d.line([(x + a[0] * s, y + a[1] * s), (x + b[0] * s, y + b[1] * s)], fill=O, width=int(26 * s))
            d.line([(x + a[0] * s, y + a[1] * s), (x + b[0] * s, y + b[1] * s)], fill=VERM, width=int(16 * s))


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    e = 0.5 + 0.5 * math.sin(T * 2.2)
    rosto(d, 560, 830, 0.95, T, enrola=e)
    brilhos(d, 560, 830, 300, T, n=6)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 560, 1235, "ENROLA A LÍNGUA EM TUBO", int(48 * k) + 1, AMARELO)


def c_maioria(d, img, t, T):
    selo(d)
    rosto(d, 290, 760, 0.62, T, enrola=1.0)
    rosto(d, 790, 760, 0.62, T, enrola=0.0, cabelo=(200, 150, 60))
    g = pop(min(1, max(0, t - 0.4) / 0.5))
    if g > 0.05:
        marca_ok(d, 290, 560, True, g)
        marca_ok(d, 790, 560, False, g)
    k = pop(min(1, max(0, t - 1.0) / 0.5))
    if k > 0.05:
        rotulo(d, 290, 1030, "A MAIORIA", int(46 * k) + 1, VERDE)
    k2 = pop(min(1, max(0, t - 2.4) / 0.5))
    if k2 > 0.05:
        # livro escolar
        d.rounded_rectangle([340, 1080, 740, 1200], radius=12, fill=(70, 110, 200), outline=O, width=6)
        d.line([(540, 1085), (540, 1195)], fill=O, width=5)
        rotulo(d, 540, 1140, "\"É GENÉTICA!\"", int(44 * k2) + 1, (255, 255, 255))


def c_mito(d, img, t, T):
    selo(d)
    # gêmeos idênticos: mesma roupa, mesmo cabelo
    for x in (290, 790):
        d.rounded_rectangle([x - 140, 955, x + 140, 1050], radius=40, fill=(230, 120, 60), outline=O, width=6)
    rosto(d, 290, 760, 0.6, T, enrola=1.0, cabelo=(40, 30, 30))
    rosto(d, 790, 760, 0.6, T, enrola=0.0, cabelo=(40, 30, 30))
    rotulo(d, 540, 560, "GÊMEOS IDÊNTICOS", 50, (255, 255, 255))
    g = pop(min(1, max(0, t - 0.8) / 0.5))
    if g > 0.05:
        marca_ok(d, 120, 700, True, g)
        marca_ok(d, 960, 700, False, g)
    k = pop(min(1, max(0, t - 2.2) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1100, "UM ENROLA, O OUTRO NÃO", int(48 * k) + 1, AMARELO)
        rotulo(d, 540, 1180, "MITO DE LIVRO ESCOLAR!", int(48 * k) + 1, (255, 255, 255))


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ENROLA?", titulo_y=400, desenho=g_teste, fundo=(LIM1, LIM2),
         fala="Faz isso agora: tenta enrolar a língua, em formato de tubo!"),
    dict(tipo="fato", titulo="CONSEGUIU?", desenho=c_maioria, fundo=((90, 150, 220), (12, 30, 70)),
         fala="A maioria das pessoas consegue. E a escola dizia que era genética!"),
    dict(tipo="fato", titulo="É MITO!", desenho=c_mito, fundo=((200, 90, 150), (50, 10, 36)),
         fala="Mas tem gêmeo idêntico em que um enrola, e o outro não! Mito de livro escolar!"),
    dict(tipo="cta", titulo="ENROLA?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(LIM1, LIM2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não enrolou? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "lingua_enrolada.mp4"))
