"""Faz o teste: fecha um olho e tenta encostar a ponta dos dois indicadores — quase sempre erra (CIÊNCIA BIZARRA #37).
Formato v3 + ESTRATÉGIA DA SEMANA 07/12: avulso "FAZ O TESTE" (testável agora, sentado, em 5 s, sem risco), instrução no
1º segundo, 15–20 s, opinião da MAIA, final em loop.
Fatos (Scientific American / Science Buddies "Exploring the Depths of Vision"; NEI for Kids "Cool Eye Tricks"; Oxford
Learning Link "Binocular disparity"): os dois olhos ficam a alguns centímetros um do outro e cada um vê a cena de um
ângulo um pouco diferente (disparidade binocular); o cérebro compara as duas imagens para calcular a distância
(estereopsia). Com um olho só essa pista some e fica bem mais difícil acertar coisas de perto. Curiosidade, sem
conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #37"
TEAL1 = (60, 190, 180); TEAL2 = (8, 48, 50)
PELE = (240, 195, 160); PELE2 = (205, 150, 115); MANGA = (230, 110, 60)
VERDE = (90, 220, 120); VERM = (240, 70, 70)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def olho(d, cx, cy, r, aberto=True, T=0.0):
    if aberto:
        d.ellipse([cx - r, cy - r * 0.62, cx + r, cy + r * 0.62], fill=(255, 255, 255), outline=O, width=max(3, int(r * 0.12)))
        d.ellipse([cx - r * 0.42, cy - r * 0.42, cx + r * 0.42, cy + r * 0.42], fill=(70, 130, 200), outline=O, width=max(2, int(r * 0.06)))
        d.ellipse([cx - r * 0.2, cy - r * 0.2, cx + r * 0.2, cy + r * 0.2], fill=O)
        d.ellipse([cx - r * 0.18, cy - r * 0.32, cx - r * 0.02, cy - r * 0.16], fill=(255, 255, 255))
    else:
        d.arc([cx - r, cy - r * 0.5, cx + r, cy + r * 0.5], 10, 170, fill=O, width=max(4, int(r * 0.14)))
        for k in (-0.6, 0, 0.6):
            x = cx + k * r
            d.line([(x, cy + r * 0.48), (x + k * r * 0.2, cy + r * 0.75)], fill=O, width=max(3, int(r * 0.08)))


def mao(d, x, y, s, lado=1):
    """Mão fechada com o indicador esticado apontando pro centro. lado 1 = mão à esquerda apontando pra direita.
    Retorna a ponta do dedo."""
    L = lado
    w = max(3, int(6 * s))
    # manga
    if L == 1:
        d.rectangle([x - 260 * s, y - 55 * s, x - 90 * s, y + 70 * s], fill=MANGA, outline=O, width=w)
    else:
        d.rectangle([x + 90 * s, y - 55 * s, x + 260 * s, y + 70 * s], fill=MANGA, outline=O, width=w)
    # punho
    d.rounded_rectangle([x - 100 * s, y - 60 * s, x + 100 * s, y + 80 * s], radius=int(45 * s), fill=PELE, outline=O, width=w)
    for j in range(3):  # dedos dobrados
        yy = y + (5 + j * 22) * s
        d.arc([x + (L * 40 - 40) * s, yy, x + (L * 40 + 40) * s, yy + 30 * s], 0, 180, fill=PELE2, width=max(2, int(4 * s)))
    # indicador
    if L == 1:
        d.rounded_rectangle([x + 40 * s, y - 60 * s, x + 230 * s, y - 18 * s], radius=int(20 * s), fill=PELE, outline=O, width=w)
        d.arc([x + 190 * s, y - 56 * s, x + 222 * s, y - 24 * s], 270, 90, fill=PELE2, width=max(2, int(4 * s)))
        return (x + 230 * s, y - 39 * s)
    d.rounded_rectangle([x - 230 * s, y - 60 * s, x - 40 * s, y - 18 * s], radius=int(20 * s), fill=PELE, outline=O, width=w)
    d.arc([x - 222 * s, y - 56 * s, x - 190 * s, y - 24 * s], 90, 270, fill=PELE2, width=max(2, int(4 * s)))
    return (x - 230 * s, y - 39 * s)


def marca_ok(d, x, y, ok, s=1.0):
    if ok:
        d.line([(x - 40 * s, y), (x - 10 * s, y + 32 * s), (x + 45 * s, y - 35 * s)], fill=O, width=int(26 * s))
        d.line([(x - 40 * s, y), (x - 10 * s, y + 32 * s), (x + 45 * s, y - 35 * s)], fill=VERDE, width=int(16 * s))
    else:
        for a, b in (((-35, -35), (35, 35)), ((35, -35), (-35, 35))):
            d.line([(x + a[0] * s, y + a[1] * s), (x + b[0] * s, y + b[1] * s)], fill=O, width=int(26 * s))
            d.line([(x + a[0] * s, y + a[1] * s), (x + b[0] * s, y + b[1] * s)], fill=VERM, width=int(16 * s))


def dedos(d, cx, cy, s, g, erra=True):
    """Duas mãos se aproximando; g 0..1 = quanto já andaram. Se erra, passam uma acima da outra."""
    off = 46 * s if erra else 0
    dx = (1 - g) * 220 * s
    mao(d, cx - 230 * s - dx, cy - off, s, 1)
    mao(d, cx + 230 * s + dx, cy + off, s, -1)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    olho(d, 400, 620, 85, aberto=False)
    olho(d, 680, 620, 85, aberto=True)
    g = 0.5 + 0.5 * math.sin(T * 2.4)
    dedos(d, 540, 960, 0.95, g, erra=True)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1235, "E ENCOSTA AS PONTAS", int(50 * k) + 1, AMARELO)


def c_errou(d, img, t, T):
    selo(d)
    g = ease(min(1, max(0, t - 0.2) / 1.2))
    for cx, aberto, erra in ((290, False, True), (790, True, False)):
        d.rounded_rectangle([cx - 240, 540, cx + 240, 1120], radius=36, fill=(255, 242, 246), outline=O, width=6)
        olho(d, cx - 75, 640, 50, aberto=aberto)
        olho(d, cx + 75, 640, 50, aberto=True)
        dedos(d, cx, 860, 0.5, g, erra=erra)
        rotulo(d, cx, 1060, "1 OLHO" if erra else "2 OLHOS", 50, VERM if erra else VERDE)
        if g > 0.95:
            k = pop(min(1, max(0, t - 1.5) / 0.4))
            marca_ok(d, cx, 960, not erra, k)
    k2 = pop(min(1, max(0, t - 2.4) / 0.5))
    if k2 > 0.05:
        rotulo(d, 540, 1210, "QUASE TODO MUNDO ERRA!", int(48 * k2) + 1, AMARELO)


def c_motivo(d, img, t, T):
    selo(d)
    ex = (390, 690); ey = 1060
    alvo = (540, 600)
    # o dedo-alvo
    d.rounded_rectangle([alvo[0] - 22, alvo[1] - 20, alvo[0] + 22, alvo[1] + 150], radius=20, fill=PELE, outline=O, width=6)
    g = ease(min(1, max(0, t - 0.3) / 0.9))
    cores = ((120, 220, 255), (255, 170, 90))
    for x, cor in zip(ex, cores):
        xe = x + (alvo[0] - x) * g; ye = ey + (alvo[1] + 60 - ey) * g
        d.line([(x, ey - 40), (xe, ye)], fill=cor, width=10)
        olho(d, x, ey, 70, aberto=True)
    k = pop(min(1, max(0, t - 1.1) / 0.5))
    if k > 0.05:
        rotulo(d, 230, 840, "ÂNGULO 1", int(42 * k) + 1, cores[0])
        rotulo(d, 850, 840, "ÂNGULO 2", int(42 * k) + 1, cores[1])
    k2 = pop(min(1, max(0, t - 2.2) / 0.5))
    if k2 > 0.05:
        rotulo(d, 540, 520, "O CÉREBRO CALCULA A DISTÂNCIA", int(40 * k2) + 1, (255, 255, 255))
    k3 = pop(min(1, max(0, t - 3.4) / 0.5))
    if k3 > 0.05:
        rotulo(d, 540, 1210, "ÓCULOS 3D DE FÁBRICA!", int(50 * k3) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="UM OLHO SÓ", titulo_y=400, desenho=g_teste, fundo=(TEAL1, TEAL2),
         fala="Faz isso agora: fecha um olho e encosta as pontas dos dedos!"),
    dict(tipo="fato", titulo="ERROU?", desenho=c_errou, fundo=((240, 130, 150), (70, 14, 40)),
         fala="Quase todo mundo erra, ou demora! Com os dois olhos abertos, é fácil."),
    dict(tipo="fato", titulo="O MOTIVO", desenho=c_motivo, fundo=((120, 120, 220), (16, 14, 60)),
         fala="Cada olho vê de um ângulo, e o cérebro calcula a distância. Óculos 3D de fábrica!"),
    dict(tipo="cta", titulo="UM OLHO SÓ", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(TEAL1, TEAL2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não errou? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "um_olho.mp4"))
