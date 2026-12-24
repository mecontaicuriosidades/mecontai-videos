"""Você TEM o anelar maior que o indicador? Olha a sua mão agora (CIÊNCIA BIZARRA #68).
Gancho "VOCÊ TEM?", sozinho e sem objeto (só olhar a própria mão), contagem 3-2-1, sem risco.
Fatos: razão digital 2D:4D (comprimento do indicador ÷ anelar): em média os homens têm 2D:4D menor que as mulheres, ou
seja, nos homens o anelar costuma ser mais comprido que o indicador e nas mulheres os dois ficam mais parecidos (é média,
não regra: muita gente foge dela); a diferença entre os sexos já aparece em fetos, antes de nascer (Wikipedia "Digit ratio";
Manning et al. 1998; Malas et al. 2006, fetos). A ligação com hormônios antes do nascimento é muito debatida — o vídeo NÃO
diz nada sobre hormônio, personalidade ou saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #68"
F1 = (255, 150, 120); F2 = (165, 45, 60)
PELE = (240, 190, 150); UNHA = (250, 220, 210)
BARRIGA = (255, 200, 205); BEBE = (250, 185, 160)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def mao(d, cx, cy, s, T, anelar=1.0, pele=PELE, guia=True, destaque=False):
    """Mão direita aberta, costas pra cima, dedos pra cima; (cx, cy) = centro da palma.
    anelar: comprimento do anelar em relação ao indicador (1.0 = iguais)."""
    w = max(5, int(8 * s))
    base = cy - 95 * s
    ind = 165
    dedos = [(-78, ind, "IND"), (-26, 185, "MED"), (26, ind * anelar, "ANE"), (78, 125, "MIN")]
    tops = {}
    for dx, h, nome in dedos:
        x = cx + dx * s
        top = base - h * s
        tops[nome] = (x, top)
        d.rounded_rectangle([x - 24 * s, top, x + 24 * s, base + 40 * s], radius=int(24 * s), fill=pele, outline=O, width=w)
        d.rounded_rectangle([x - 14 * s, top + 8 * s, x + 14 * s, top + 40 * s], radius=int(10 * s), fill=UNHA, outline=O, width=max(3, w - 4))
        if destaque and nome in ("IND", "ANE"):
            r = (34 + 5 * math.sin(T * 6)) * s
            d.ellipse([x - r, top - r + 20 * s, x + r, top + r + 20 * s], outline=AMARELO, width=max(4, int(7 * s)))
    # polegar
    d.line([(cx - 95 * s, cy + 40 * s), (cx - 170 * s, cy - 60 * s)], fill=O, width=int(56 * s) + 2 * w)
    d.line([(cx - 95 * s, cy + 40 * s), (cx - 170 * s, cy - 60 * s)], fill=pele, width=int(56 * s))
    d.rounded_rectangle([cx - 112 * s, cy - 110 * s, cx + 108 * s, cy + 120 * s], radius=int(50 * s), fill=pele, outline=O, width=w)
    d.rounded_rectangle([cx - 70 * s, cy + 105 * s, cx + 70 * s, cy + 230 * s], fill=pele, outline=O, width=w)
    d.rectangle([cx - 66 * s, cy + 95 * s, cx + 66 * s, cy + 125 * s], fill=pele)
    if guia:  # linha na altura da ponta do indicador
        y = tops["IND"][1]
        for k in range(10):
            x0 = cx - 130 * s + k * 30 * s
            d.line([(x0, y), (x0 + 16 * s, y)], fill=AMARELO, width=max(4, int(6 * s)))
    return tops


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    a = 1.0 + .09 * math.sin(T * 1.6)
    mao(d, 540, 905, 1.15, T, anelar=a, destaque=True)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1250, "OLHA A SUA MÃO!", int(58 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    mao(d, 290, 930, .72, T, anelar=1.12, pele=(205, 145, 105))
    mao(d, 790, 930, .72, T, anelar=1.0, pele=(250, 210, 180))
    k = pop(min(1, u / .4))
    if k > .05:
        rotulo(d, 290, 600, "ANELAR MAIOR", int(48 * k) + 1, (190, 255, 200))
        rotulo(d, 790, 600, "QUASE IGUAIS", int(48 * k) + 1, (255, 230, 190))
        rotulo(d, 290, 1170, "HOMENS", int(50 * k) + 1, (255, 255, 255))
        rotulo(d, 790, 1170, "MULHERES", int(50 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, u - 1.0) / .4))
    if k > .05: rotulo(d, 540, 1250, "EM MÉDIA!", int(54 * k) + 1, AMARELO)


def bebe(d, cx, cy, s, T):
    """Bebê encolhidinho dentro da barriga, com a mãozinha aberta perto do rosto."""
    w = max(5, int(7 * s))
    el(d, cx + 20 * s, cy + 60 * s, 120 * s, 95 * s, BEBE, w)  # corpo
    el(d, cx + 110 * s, cy + 150 * s, 70 * s, 38 * s, BEBE, w)  # perna
    el(d, cx - 70 * s, cy - 70 * s, 95 * s, 90 * s, BEBE, w)  # cabeça
    d.arc([cx - 115 * s, cy - 85 * s, cx - 85 * s, cy - 65 * s], 0, 180, fill=O, width=max(3, w - 2))
    d.arc([cx - 60 * s, cy - 85 * s, cx - 30 * s, cy - 65 * s], 0, 180, fill=O, width=max(3, w - 2))
    hx, hy = cx - 5 * s, cy - 10 * s  # mãozinha
    for k in range(4):
        x = hx - 22 * s + k * 15 * s
        d.rounded_rectangle([x, hy - 45 * s, x + 12 * s, hy], radius=int(6 * s), fill=BEBE, outline=O, width=max(3, w - 3))
    el(d, hx, hy + 8 * s, 32 * s, 24 * s, BEBE, max(3, w - 2))


def c_barriga(d, img, t, T):
    selo(d)
    el(d, 540, 880, 300, 300, BARRIGA, 9)
    el(d, 540, 880, 250, 250, (255, 170, 180), 0)
    bebe(d, 560, 880 + 6 * math.sin(T * 1.5), 1.2, T)
    r = 55 + 6 * math.sin(T * 6)
    d.ellipse([554 - r, 820 - r, 554 + r, 820 + r], outline=AMARELO, width=8)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05: rotulo(d, 540, 1235, "ANTES DE NASCER!", int(56 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ANELAR?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Seu anelar é maior que o indicador? Olha a sua mão agora!"),
    dict(tipo="fato", titulo="OLHOU?", desenho=c_contagem, fundo=((160, 210, 255), (40, 90, 190)),
         fala="Três, dois, um... olhou? Em média, nos homens o anelar ganha. Nas mulheres, ficam mais parecidos!"),
    dict(tipo="fato", titulo="NA BARRIGA", desenho=c_barriga, fundo=((200, 170, 255), (80, 40, 150)),
         fala="E essa diferença já aparece antes de nascer, ainda na barriga da mãe. Régua de fábrica!"),
    dict(tipo="cta", titulo="ANELAR?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! E aí..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "anelar_indicador.mp4"))
