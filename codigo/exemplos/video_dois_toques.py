"""Faz o teste: duas tampas de caneta encostadas no braço (a ~2 cm) parecem uma só; na ponta do dedo dá pra sentir duas
(CIÊNCIA BIZARRA #45). Teste com o próprio corpo (braço), contagem 3-2-1, sem risco (tampas, nada pontudo).
Fatos (discriminação de dois pontos): limiar de ~2 a 3 mm na ponta do dedo e ~35 a 40 mm no braço (Eric Chudler,
University of Washington, "Our Sense of Touch"); pontas dos dedos têm muito mais sensores e ocupam área maior do cérebro
(Scientific American "Sensitive Skin"). Curiosidade, sem conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #45"
L1 = (170, 120, 240); L2 = (44, 14, 100)
PELE = (240, 190, 150); PELE2 = (215, 155, 118); MANGA = (60, 190, 170); AZUL = (70, 130, 240); VERM = (240, 85, 75)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def braco(d, y, T=0, x0=-40):
    """Antebraço na horizontal, mão à direita."""
    d.polygon([(x0, y - 120), (760, y - 72), (760, y + 72), (x0, y + 130)], fill=PELE)
    d.line([(x0, y - 120), (760, y - 72)], fill=O, width=9); d.line([(x0, y + 130), (760, y + 72)], fill=O, width=9)
    for i, (dx, dy) in enumerate(((250, -52), (268, -14), (258, 26), (226, 60))):  # dedos
        membro(d, [(800, y - 30 + i * 22), (800 + dx - 40, y + dy)], 40, PELE)
    membro(d, [(770, y - 40), (850, y - 118), (915, y - 128)], 44, PELE)
    for e, c in ((9, O), (0, PELE)):
        d.ellipse([715 - e, y - 88 - e, 905 + e, y + 88 + e], fill=c)
    d.polygon([(690, y - 70), (770, y - 66), (770, y + 66), (690, y + 70)], fill=PELE)
    d.polygon([(x0, y - 140), (110, y - 130), (110, y + 138), (x0, y + 150)], fill=MANGA)
    d.line([(110, y - 132), (110, y + 138)], fill=O, width=16)
    d.line([(x0, y - 140), (110, y - 130)], fill=O, width=9); d.line([(x0, y + 150), (110, y + 138)], fill=O, width=9)


def caneta(d, x, y, cor, s=1.0):
    """Caneta tampada encostando a tampa em (x, y), na vertical."""
    d.rounded_rectangle([x - 20 * s, y - 330 * s, x + 20 * s, y - 130 * s], radius=int(8 * s), fill=(245, 245, 250), outline=O, width=6)
    d.rounded_rectangle([x - 27 * s, y - 165 * s, x + 27 * s, y], radius=int(22 * s), fill=cor, outline=O, width=6)
    d.line([(x + 34 * s, y - 155 * s), (x + 34 * s, y - 60 * s)], fill=O, width=int(16 * s))
    d.line([(x + 34 * s, y - 152 * s), (x + 34 * s, y - 64 * s)], fill=cor, width=int(8 * s))


def toque(d, x, y, T):
    r = 24 + 12 * math.sin(T * 7)
    d.ellipse([x - r - 14, y - (r + 14) * .45, x + r + 14, y + (r + 14) * .45], outline=(255, 255, 255), width=7)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    y = 1030
    braco(d, y, T)
    b = 26 * abs(math.sin(T * 4))
    for x, c in ((400, AZUL), (500, VERM)):
        toque(d, x, y - 40, T)
        caneta(d, x, y - 36 - b, c)
    if label:
        k = pop(min(1, max(0, t - 0.2) / 0.5))
        if k > 0.05:
            d.line([(400, 1072), (500, 1072)], fill=O, width=18); d.line([(400, 1072), (500, 1072)], fill=AMARELO, width=8)
            rotulo(d, 450, 1108, "2 CM", int(48 * k) + 1, AMARELO)
            rotulo(d, 760, 740, "SEM OLHAR!", int(58 * k) + 1, (255, 255, 255))
            rotulo(d, 540, 1225, "DUAS TAMPAS DE CANETA", int(54 * k) + 1, AMARELO)


def balao(d, cx, cy, txt, cor, k):
    if k < .05: return
    r = 105 * k
    for i, (dx, dy, q) in enumerate(((-.2, 1.5, .16), (-.05, 1.2, .24))):
        d.ellipse([cx + dx * r - q * r, cy + dy * r - q * r, cx + dx * r + q * r, cy + dy * r + q * r], fill=(255, 255, 255), outline=O, width=6)
    d.ellipse([cx - r * 1.2, cy - r, cx + r * 1.2, cy + r], fill=(255, 255, 255), outline=O, width=8)
    rotulo(d, cx, cy, txt, int(140 * k) + 1, cor, traduzir=False)


def c_uma(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / 0.5); u = (t % 0.5) / 0.5
        braco(d, 1060)
        for x, c in ((330, AZUL), (430, VERM)): caneta(d, x, 1030 - 60 * (1 - u), c, .9)
        rotulo(d, 760, 750, str(max(1, n)), int(280 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    # em cima: braço sente 1 · embaixo: dedo sente 2
    for yy, c in ((520, (90, 60, 150)), (880, (40, 110, 130))):
        d.rounded_rectangle([40, yy, 1040, yy + 330], radius=40, fill=c, outline=O, width=8)
    membro(d, [(60, 775), (640, 775)], 120, PELE)
    for x, c in ((300, AZUL), (370, VERM)):
        caneta(d, x, 745, c, .58)
    balao(d, 850, 660, "1", VERM, pop(min(1, (t - 1.6) / .4)))
    rotulo(d, 560, 570, "BRAÇO", 48, (255, 255, 255))
    if t > 2.9:
        membro(d, [(60, 1135), (470, 1135)], 110, PELE)
        for xx in (170, 330): d.line([(xx, 1086), (xx + 8, 1112)], fill=PELE2, width=8)
        for x, c in ((468, AZUL), (516, VERM)):
            caneta(d, x, 1098, c, .5)
        balao(d, 850, 1020, "2", (60, 200, 110), pop(min(1, (t - 3.0) / .4)))
        rotulo(d, 240, 935, "DEDO", 48, (255, 255, 255))


def lente(d, cx, cy, r, passo, cor, k):
    r *= k
    if r < 10: return
    d.ellipse([cx - r - 10, cy - r - 10, cx + r + 10, cy + r + 10], fill=O)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PELE)
    n = int(r // passo) + 1
    for i in range(-n, n + 1):
        v = i * passo
        if abs(v) < r:
            h = math.sqrt(r * r - v * v)
            d.line([(cx + v, cy - h), (cx + v, cy + h)], fill=PELE2, width=5)
            d.line([(cx - h, cy + v), (cx + h, cy + v)], fill=PELE2, width=5)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=cor, width=12)


def c_mapa(d, img, t, T):
    selo(d)
    k1 = pop(min(1, max(0, t - .1) / .4)); k2 = pop(min(1, max(0, t - .7) / .4))
    lente(d, 285, 800, 205, 34, (110, 230, 140), k1)
    lente(d, 795, 800, 205, 150, VERM, k2)
    p = .5 + .5 * math.sin(T * 6)
    # dois pontos: caem em quadradinhos diferentes (dedo) e no mesmo quadradão (braço)
    if k1 > .9:
        for x in (268, 302):
            q = 13 + 4 * p; d.ellipse([x - q, 817 - q, x + q, 817 + q], fill=AZUL, outline=O, width=4)
        rotulo(d, 285, 560, "DEDO", 54, (110, 230, 140))
        rotulo(d, 285, 1060, "2 A 3 MM", 60, (255, 255, 255))
    if k2 > .9:
        for x in (842, 900):
            q = 13 + 4 * p; d.ellipse([x - q, 875 - q, x + q, 875 + q], fill=AZUL, outline=O, width=4)
        rotulo(d, 795, 560, "BRAÇO", 54, VERM)
        rotulo(d, 795, 1060, "QUASE 4 CM", 60, (255, 255, 255))
    k = pop(min(1, max(0, t - 3.0) / .4))
    if k > 0.05:
        rotulo(d, 540, 1215, "PELE EM BAIXA RESOLUÇÃO!", int(54 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="1 OU 2?", titulo_y=400, desenho=g_teste, fundo=(L1, L2),
         fala="Encosta duas tampas de caneta no seu braço, bem pertinho, sem olhar!"),
    dict(tipo="fato", titulo="SENTIU UMA?", desenho=c_uma, fundo=((250, 170, 110), (130, 40, 60)),
         fala="Três, dois, um... parece uma só! Na ponta do dedo, são duas!"),
    dict(tipo="fato", titulo="O MAPA", desenho=c_mapa, fundo=((70, 150, 170), (10, 40, 70)),
         fala="O braço só separa toques a quase quatro centímetros. Pele em baixa resolução!"),
    dict(tipo="cta", titulo="1 OU 2?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(L1, L2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Sentiu as duas? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "dois_toques.mp4"))
