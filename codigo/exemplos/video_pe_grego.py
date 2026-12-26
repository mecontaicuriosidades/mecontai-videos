"""Você TEM o segundo dedo do pé maior que o dedão? (CIÊNCIA BIZARRA #73). Gancho "VOCÊ TEM?", sozinho e sem objeto
(só olhar o próprio pé), contagem 3-2-1.
Fatos: o segundo dedo maior que o dedão (pé de Morton, chamado de "pé grego") aparece em uns 15% a 22% das pessoas
(Atlas Obscura, "Why the Venus de Milo Has Extra-Long Second Toes": 15 a 20%; News-Medical, "What is Morton's Toe": ~22%);
o mais comum é o "pé egípcio", com o dedão na frente (~69%, News-Medical); estátuas da Grécia antiga, como a Vênus de
Milo, costumam ter o segundo dedo mais comprido (Atlas Obscura). O vídeo NÃO fala de dor nem de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #73"
F1 = (120, 210, 200); F2 = (20, 110, 120)
PELE = (240, 195, 160); PELE2 = (215, 160, 120); UNHA = (255, 225, 220)
MARMORE = (240, 238, 232); MARMORE2 = (200, 196, 190)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def pe(d, cx, cy, s, T, grego=False, pele=PELE, destaque=False, mexe=True):
    """Pé visto de cima (dedos pra cima); (cx, cy) = centro da sola. grego=True: 2º dedo passa do dedão."""
    w = max(4, int(7 * s))
    d.rounded_rectangle([cx - 150 * s, cy - 150 * s, cx + 130 * s, cy + 260 * s], radius=int(130 * s), fill=pele, outline=O, width=w)
    # dedos: (x, comprimento, largura) do dedão ao mindinho
    base = cy - 120 * s
    dedos = [(-90, 75, 78), (-12, 100 if grego else 58, 50), (45, 52, 44), (93, 42, 40), (133, 30, 34)]
    tops = []
    for i, (x, comp, larg) in enumerate(dedos):
        wig = (6 * math.sin(T * 5 + i) if mexe else 0) * s
        x0 = cx + x * s
        top = base - comp * s + wig
        d.rounded_rectangle([x0 - larg / 2 * s, top, x0 + larg / 2 * s, base + 40 * s], radius=int(larg / 2 * s), fill=pele, outline=O, width=w)
        el(d, x0, top + larg * .45 * s, larg * .3 * s, larg * .28 * s, UNHA, max(2, w - 3))
        tops.append((x0, top))
    d.rectangle([cx - 140 * s, base, cx + 120 * s, base + 30 * s], fill=pele)
    if destaque:
        y = min(tops[0][1], tops[1][1]) - 12 * s
        d.line([(cx - 150 * s, y), (cx + 160 * s, y)], fill=AMARELO, width=max(4, int(6 * s)))
    return tops


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    pe(d, 360, 920, 1.05, T, grego=False, pele=(225, 175, 135))
    pe(d, 760, 920, 1.05, T, grego=True)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1250, "OLHA O SEU PÉ!", int(58 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    tops = pe(d, 540, 950, 1.2, T, grego=True, destaque=True, mexe=False)
    x2, y2 = tops[1]
    r = 55 + 6 * math.sin(T * 6)
    d.ellipse([x2 - r, y2 + 10 - r, x2 + r, y2 + 10 + r], outline=AMARELO, width=8)
    k = pop(min(1, u / .4))
    if k > .05: rotulo(d, 540, 560, "2º DEDO NA FRENTE!", int(56 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, u - 1.2) / .4))
    if k > .05: rotulo(d, 540, 1235, "SÓ 1 EM CADA 5!", int(62 * k) + 1, AMARELO)


def estatua(d, cx, cy, s, T):
    """Pé de estátua de mármore num pedestal, com o 2º dedo comprido."""
    d.rectangle([cx - 230 * s, cy + 180 * s, cx + 230 * s, cy + 300 * s], fill=MARMORE2, outline=O, width=7)
    for k in range(5):
        x = cx + (-180 + k * 90) * s
        d.line([(x, cy + 190 * s), (x, cy + 290 * s)], fill=(170, 166, 160), width=5)
    pe(d, cx, cy - 40 * s, .9 * s, T, grego=True, pele=MARMORE, mexe=False)
    for k in range(3):  # veios do mármore
        d.arc([cx - 90 * s + k * 50 * s, cy - 60 * s + k * 60 * s, cx + 10 * s + k * 50 * s, cy + 20 * s + k * 60 * s], 200, 300, fill=MARMORE2, width=4)


def c_nome(d, img, t, T):
    selo(d)
    estatua(d, 300, 900, 1.0, T)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05: rotulo(d, 300, 560, "PÉ GREGO", int(60 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 1.0) / .4))
    if k > .05: rotulo(d, 300, 1250, "ESTÁTUAS GREGAS", int(48 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 2.6) / .4))
    if k > .05:
        pe(d, 800, 880, .8, T, grego=False, pele=(200, 150, 110), mexe=False)
        rotulo(d, 800, 560, "PÉ EGÍPCIO", int(52 * k) + 1, (255, 230, 190))
        rotulo(d, 800, 1150, "O MAIS COMUM", int(46 * k) + 1, (255, 255, 255))


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="2º DEDO?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Você TEM o segundo dedo do pé maior que o dedão? Olha o seu pé agora!"),
    dict(tipo="fato", titulo="TEM?", desenho=c_contagem, fundo=((255, 190, 120), (200, 80, 40)),
         fala="Três, dois, um... tem? Só uma em cada cinco pessoas tem o segundo dedo na frente!"),
    dict(tipo="fato", titulo="O NOME", desenho=c_nome, fundo=((200, 180, 255), (80, 50, 170)),
         fala="O nome é pé grego: as estátuas da Grécia antiga têm muito esse pé. O mais comum é o pé egípcio, com o dedão na frente!"),
    dict(tipo="cta", titulo="2º DEDO?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! E aí..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "pe_grego.mp4"))
