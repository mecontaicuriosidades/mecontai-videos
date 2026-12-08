"""Pica-pau, Parte 1 (BICHOS INSANOS #23). Formato v3 + ESTRATÉGIA DA SEMANA 07/12
(15–20 s, 1º quadro legível com objeto concreto — pássaro batendo o bico no tronco —, selo visual sem fala,
opinião da MAIA). Convite sem a palavra proibida.
Fatos (ScienceABC/Discover Wildlife/Physics Today "Why woodpeckers don't get concussions"; Van Wassenbergh et al.,
"Woodpeckers minimize cranial absorption of shocks", Current Biology, 14/07/2022 — Universidade de Antuérpia;
Audubon "New Study Shakes Up Long-held Belief on Woodpecker Hammering"; ScienceDaily 14/07/2022): pica-paus batem o
bico na madeira até cerca de 20 vezes por segundo e milhares de vezes por dia sem ficar tontos; por décadas se achou
que a cabeça funcionava como amortecedor (capacete); em 2022, filmando em alta velocidade, cientistas mostraram que a
cabeça NÃO amortece: funciona como um martelo duro (amortecer atrapalharia a bicada), e o cérebro pequeno é que
aguenta o tranco. Os desenhos pica_pau/tronco/selo/SERIE e as cores são importados pela P2."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "BICHOS INSANOS #23"
CEU1 = (90, 170, 220); CEU2 = (20, 60, 100)
CASCA = (125, 85, 50); CASCA2 = (90, 58, 32); MADEIRA = (225, 185, 120)
PRETO = (35, 32, 40); BRANCO = (245, 245, 240); VERMELHO = (225, 40, 40); BICO = (120, 115, 110)
LINGUA = (245, 120, 150)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def tronco(d, x0, x1, y0=480, y1=1290, buraco=None):
    d.rectangle([x0, y0, x1, y1], fill=CASCA, outline=O, width=8)
    for i in range(9):
        xx = x0 + 25 + i * (x1 - x0 - 50) / 8
        d.line([(xx, y0 + 10), (xx + 10 * math.sin(i), y1 - 10)], fill=CASCA2, width=6)
    if buraco:
        bx, by, br = buraco
        d.ellipse([bx - br, by - br * 1.2, bx + br, by + br * 1.2], fill=(40, 25, 15), outline=O, width=6)


def pica_pau(d, cx, cy, s, T, bica=0.0, lado=1, lingua=0.0, olho_fechado=False):
    """Pica-pau de perfil virado para lado (1 = direita). bica (0..1) empurra a cabeça para a frente.
    lingua = comprimento (px na escala s) da língua para fora do bico."""
    def P(x, y):
        return (cx + lado * x * s, cy + y * s)

    w = max(3, int(6 * s))
    # cauda rígida apoiada no tronco
    d.polygon([P(-25, 120), P(10, 130), P(-20, 270), P(-50, 255)], fill=PRETO, outline=O)
    # corpo
    corpo = [P(55 * math.cos(a) - 10, 115 * math.sin(a) + 30) for a in [i * math.pi / 20 for i in range(40)]]
    d.polygon(corpo, fill=PRETO, outline=O)
    d.line(corpo + [corpo[0]], fill=O, width=w)
    # barriga clara
    bar = [P(28 * math.cos(a) + 22, 85 * math.sin(a) + 40) for a in [i * math.pi / 20 for i in range(40)]]
    d.polygon(bar, fill=BRANCO)
    # asa com barras brancas
    for k in range(5):
        x, y = P(-30, -5 + k * 30)
        x2, y2 = P(5, 5 + k * 30)
        d.line([(x, y), (x2, y2)], fill=BRANCO, width=max(3, int(9 * s)))
    # pés agarrados (à frente, no tronco)
    for yy in (100, 135):
        a, b = P(30, yy), P(60, yy + 12)
        d.line([a, b], fill=O, width=max(3, int(10 * s)))
    # cabeça (desloca com a bicada)
    dx = 30 * bica
    hx, hy = 30 + dx, -95
    # pescoço
    d.line([P(10, -40), P(hx - 5, hy + 20)], fill=PRETO, width=max(6, int(60 * s)))
    cab = [P(hx + 48 * math.cos(a), hy + 46 * math.sin(a)) for a in [i * math.pi / 20 for i in range(40)]]
    d.polygon(cab, fill=PRETO, outline=O)
    d.line(cab + [cab[0]], fill=O, width=w)
    # faixa branca do rosto
    d.line([P(hx - 20, hy + 12), P(hx + 30, hy + 18)], fill=BRANCO, width=max(4, int(14 * s)))
    # mancha vermelha na nuca
    nuca = [P(hx - 30 + 22 * math.cos(a), hy - 28 + 18 * math.sin(a)) for a in [i * math.pi / 12 for i in range(24)]]
    d.polygon(nuca, fill=VERMELHO, outline=O)
    # bico (cinzel)
    bx = hx + 42
    if lingua > 0:
        a, b = P(bx + 20, hy + 2), P(bx + 20 + lingua, hy + 2)
        d.line([a, b], fill=O, width=max(4, int(16 * s)))
        d.line([a, b], fill=LINGUA, width=max(2, int(9 * s)))
    d.polygon([P(bx, hy - 14), P(bx + 85, hy + 2), P(bx, hy + 14)], fill=BICO, outline=O)
    d.line([P(bx, hy - 14), P(bx + 85, hy + 2), P(bx, hy + 14)], fill=O, width=w)
    # olho
    ex, ey = P(hx + 12, hy - 8)
    r = 11 * s
    if olho_fechado:
        d.line([(ex - r, ey), (ex + r, ey)], fill=BRANCO, width=max(2, int(4 * s)))
    else:
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=BRANCO, outline=O, width=max(2, int(3 * s)))
        d.ellipse([ex - r * 0.45, ey - r * 0.45, ex + r * 0.45, ey + r * 0.45], fill=O)
    return P(bx + 85, hy + 2)


def lascas(d, x, y, T, n=7):
    for i in range(n):
        f = ((T * 3 + i / n) % 1)
        a = -2.4 + i * 0.25
        px, py = x + math.cos(a) * 160 * f, y + math.sin(a) * 160 * f + 120 * f * f
        d.polygon([(px, py), (px + 16, py + 6), (px + 4, py + 18)], fill=MADEIRA, outline=O)


def g_bica(d, img, t, T, label=True):
    etiqueta(d)
    tronco(d, 700, 960, buraco=(700, 760, 30))
    bica = abs(math.sin(T * 14))
    ponta = pica_pau(d, 430, 860, 1.35, T, bica=bica)
    lascas(d, 705, 760, T)
    if bica > 0.8:
        rotulo(d, 590, 600, "TOC!", 60, AMARELO)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 600, 1215, "ATÉ 20 POR SEGUNDO", int(58 * k) + 1, AMARELO)


def c_dia(d, img, t, T):
    selo(d)
    # sol atravessando o céu = o dia todo
    f = (t / 4.0) % 1
    sx, sy = 120 + 840 * f, 640 - 120 * math.sin(math.pi * f)
    d.ellipse([sx - 45, sy - 45, sx + 45, sy + 45], fill=(255, 210, 60), outline=O, width=5)
    tronco(d, 640, 880, y0=760, buraco=(640, 900, 34))
    pica_pau(d, 400, 990, 0.95, T, bica=abs(math.sin(T * 14)))
    lascas(d, 645, 900, T, n=9)
    # pilha de lascas no chão
    for i in range(14):
        x = 560 + (i * 37) % 300
        y = 1240 - (i % 4) * 14
        d.polygon([(x, y), (x + 22, y + 6), (x + 6, y + 20)], fill=MADEIRA, outline=O)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 560 + 140, "MILHARES DE BICADAS POR DIA", int(44 * k) + 1, (255, 255, 255))
        rotulo(d, 270, 1180, "SEM TONTURA", int(44 * k) + 1, (140, 240, 140))


def c_martelo(d, img, t, T):
    selo(d)
    # esquerda: amortecedor (mola) riscado
    x, y = 280, 820
    for i in range(8):
        d.line([(x - 70, y - 160 + i * 40), (x + 70, y - 140 + i * 40)], fill=(200, 200, 210), width=12)
    d.rectangle([x - 90, y - 190, x + 90, y - 165], fill=(160, 160, 170), outline=O, width=5)
    d.rectangle([x - 90, y + 160, x + 90, y + 185], fill=(160, 160, 170), outline=O, width=5)
    if t > 0.6:
        d.line([(x - 120, y - 200), (x + 120, y + 200)], fill=(255, 70, 70), width=18)
        d.line([(x + 120, y - 200), (x - 120, y + 200)], fill=(255, 70, 70), width=18)
    rotulo(d, x, y + 260, "AMORTECEDOR?", 40, (255, 150, 150))
    # direita: martelo
    g = ease(min(1, max(0, t - 0.8) / 0.5))
    mx, my = 790, 800
    ang = -0.6 + 0.6 * abs(math.sin(T * 6))
    ca, sa = math.cos(ang), math.sin(ang)

    def R(px, py):
        return (mx + px * ca - py * sa, my + px * sa + py * ca)
    d.polygon([R(-14, 0), R(14, 0), R(14, 260), R(-14, 260)], fill=(170, 110, 60), outline=O)
    d.polygon([R(-90, -50), R(90, -50), R(90, 20), R(-90, 20)], fill=(150, 155, 170), outline=O)
    if g > 0.05:
        rotulo(d, mx, my + 330, "MARTELO DURO", int(46 * g) + 1, (140, 240, 140))
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1210, "2022: A CABEÇA NÃO AMORTECE", int(42 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_bica(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="20 BICADAS", titulo_y=400, desenho=g_bica, fundo=(CEU1, CEU2),
         fala="Esse pássaro bate a cabeça na árvore até vinte vezes por segundo!"),
    dict(tipo="fato", titulo="O DIA TODO", desenho=c_dia, fundo=((230, 150, 70), (60, 30, 10)),
         fala="É o pica-pau: milhares de bicadas por dia, sem ficar tonto."),
    dict(tipo="fato", titulo="O SEGREDO", desenho=c_martelo, fundo=((70, 70, 130), (14, 14, 36)),
         fala="Em 2022 viram: a cabeça não amortece, é um martelo duro! Cabeça dura mesmo!"),
    dict(tipo="cta", titulo="20 BICADAS", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520,
         desenho=c_cta, fundo=(CEU1, CEU2),
         fala="Segue a Maia: parte dois às seis, mais louca! Porque esse pássaro..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "pica_pau_p1.mp4"))
