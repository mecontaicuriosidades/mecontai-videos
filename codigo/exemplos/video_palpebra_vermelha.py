"""Faz o teste: fecha os OLHOS virado pra uma janela clara (nunca pro sol) — fica tudo VERMELHO (CIÊNCIA BIZARRA #93).
VAGA OUTLIER (estratégia de 28/12): família OLHOS FECHADOS (como "fecha os olhos e toca no nariz", 2.095 views), com um
teste NOVO. Sozinho e sem objeto, contagem 3-2-1, sem risco (janela clara, NUNCA o sol).
Fatos: com os olhos fechados numa luz forte, parte da luz atravessa as pálpebras, e você vê um vermelho escuro:
"as pálpebras têm muitos vasos de sangue e a luz pega a cor do sangue que atravessa" (The Conversation, Curious Kids
"Why do we see different colours when we close our eyes?", 2021). Tapando com a mão, a luz não passa e escurece."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #93"
F1 = (30, 50, 110); F2 = (8, 12, 40)
PELE = (235, 185, 145); PELE2 = (200, 140, 105); CAB = (230, 180, 60); BLUSA = (90, 60, 170)
LUZ = (255, 245, 190); VERM = (200, 30, 40); VERM2 = (110, 10, 20); VASO = (170, 20, 40)
JANELA = (230, 240, 255); MOLDURA = (150, 100, 60)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def janela(d, x0, y0, x1, y1, T, raios=True):
    d.rectangle([x0 - 18, y0 - 18, x1 + 18, y1 + 18], fill=MOLDURA, outline=O, width=7)
    d.rectangle([x0, y0, x1, y1], fill=JANELA, outline=O, width=6)
    mx, my = (x0 + x1) // 2, (y0 + y1) // 2
    d.line([(mx, y0), (mx, y1)], fill=MOLDURA, width=14)
    d.line([(x0, my), (x1, my)], fill=MOLDURA, width=14)
    # nuvenzinha (céu claro, sem sol)
    el(d, x0 + 70, y0 + 60, 40, 20, (255, 255, 255), 0)
    el(d, x0 + 100, y0 + 50, 30, 20, (255, 255, 255), 0)


def raios(d, x0, y0, x1, y1, T, k=1.0):
    for i in range(5):
        u = (T * .9 + i / 5) % 1
        y = y0 + 40 + i * 60
        xa = x0 + (x1 - x0) * u
        d.line([(xa, y), (xa + 70, y + 8)], fill=LUZ, width=int(12 * k) + 1)


def rosto(d, cx, cy, s, T, tapa=0.0):
    """Rosto de perfil olhando pra esquerda, olhos fechados; tapa (0..1) traz a mão na frente dos olhos."""
    w = max(4, int(7 * s))
    X = lambda x: cx + x * s
    Y = lambda y: cy + y * s
    d.rounded_rectangle([X(-200), Y(230), X(260), Y(560)], radius=int(120 * s), fill=BLUSA, outline=O, width=w)
    d.rectangle([X(-20), Y(130), X(80), Y(260)], fill=PELE, outline=O, width=w)
    el(d, cx, cy, 150 * s, 165 * s, PELE, w)
    d.chord([X(-120), Y(-190), X(190), Y(110)], 250, 100, fill=CAB, outline=O, width=w)
    d.polygon([(X(-145), Y(-10)), (X(-185), Y(35)), (X(-140), Y(45))], fill=PELE, outline=O)   # nariz
    d.arc([X(-120), Y(-45), X(-70), Y(-15)], 0, 180, fill=O, width=w)                          # olho fechado
    for i in range(3):
        d.line([(X(-115 + 14 * i), Y(-22)), (X(-120 + 14 * i), Y(-8))], fill=O, width=max(2, w - 4))  # cílios
    d.arc([X(-130), Y(70), X(-80), Y(100)], 200, 340, fill=O, width=w)
    el(d, X(30), Y(0), 24 * s, 32 * s, PELE2, max(3, w - 3))
    if tapa > .02:
        hx = X(-150) - (1 - tapa) * 300 * s
        d.line([(X(60), Y(420)), (hx + 80 * s, Y(80))], fill=O, width=int(70 * s))
        d.line([(X(60), Y(420)), (hx + 80 * s, Y(80))], fill=PELE2, width=int(54 * s))
        d.rounded_rectangle([hx - 60 * s, Y(-110), hx + 30 * s, Y(80)], radius=int(40 * s), fill=PELE2, outline=O, width=w)
    return X(-100), Y(-30)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    janela(d, 60, 620, 380, 960, T)
    if label: raios(d, 380, 640, 560, 940, T)
    ox, oy = rosto(d, 760, 820, .95, T)
    if label:
        k = pop(min(1, max(0, t - .4) / .5))
        if k > .05: rotulo(d, 540, 1170, "OLHOS FECHADOS, PRA LUZ", int(46 * k) + 1, AMARELO)
        k = pop(min(1, max(0, t - 1.4) / .5))
        if k > .05: rotulo(d, 540, 1240, "(NUNCA PRO SOL!)", int(44 * k) + 1, (255, 255, 255))


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    # "o que você vê": tela de dentro do olho, vermelha; depois a mão tapa e escurece
    escuro = min(1, max(0, (u - 2.6) / .6))
    r = int(VERM[0] * (1 - escuro) + 25 * escuro); g = int(VERM[1] * (1 - escuro) + 10 * escuro); b = int(VERM[2] * (1 - escuro) + 15 * escuro)
    d.rounded_rectangle([90, 560, 990, 1200], radius=80, fill=(r, g, b), outline=O, width=8)
    if escuro < .5:
        for i in range(6):  # manchinhas de vasinhos
            a = T * .6 + i
            el(d, 540 + math.cos(a * 1.3) * 300, 880 + math.sin(a) * 200, 60, 40, (r - 30 if r > 40 else r, g, b), 0)
    k = pop(min(1, max(0, u - .2) / .4))
    if k > .05 and escuro < .5: rotulo(d, 540, 880, "TUDO VERMELHO!", int(70 * k) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, u - 2.4) / .4))
    if k2 > .05:
        rotulo(d, 540, 820, "TAPA COM A MÃO...", int(56 * k2) + 1, AMARELO)
    if escuro > .6:
        k3 = pop(min(1, (escuro - .6) / .4))
        rotulo(d, 540, 960, "ESCURECEU!", int(70 * k3) + 1, (255, 255, 255))


def palpebra(d, cx, cy, s, T, k):
    """Corte da pálpebra: faixa de pele com vasinhos; raios de luz entram brancos e saem vermelhos."""
    w = max(4, int(7 * s))
    X = lambda x: cx + x * s
    Y = lambda y: cy + y * s
    # olho (bolinha) atrás, à direita
    el(d, X(250), Y(0), 150 * s, 150 * s, (250, 250, 250), w)
    el(d, X(170), Y(0), 50 * s, 60 * s, (80, 140, 200), max(3, w - 2))
    el(d, X(150), Y(0), 22 * s, 26 * s, O, 0)
    # pálpebra (faixa vertical)
    d.rounded_rectangle([X(-60), Y(-260), X(40), Y(260)], radius=int(40 * s), fill=PELE, outline=O, width=w)
    for i in range(7):
        y = Y(-220 + i * 72)
        d.arc([X(-50), y - 18 * s, X(30), y + 18 * s], 0, 360, fill=VASO, width=max(3, w - 2))
    # raios: brancos antes, vermelhos depois
    for i in range(4):
        y = Y(-150 + i * 100)
        u = (T * 1.1 + i / 4) % 1
        xa = X(-420) + u * (X(120) - X(-420))
        cor = LUZ if xa < X(-50) else VERM
        d.line([(xa, y), (xa + 90 * s, y)], fill=O, width=int(22 * s))
        d.line([(xa, y), (xa + 90 * s, y)], fill=cor, width=int(12 * s))
    return X(-10), Y(-260)


def c_cortina(d, img, t, T):
    selo(d)
    px, py = palpebra(d, 540, 880, 1.0, T, 1)
    k1 = pop(min(1, max(0, t - .2) / .4))
    if k1 > .05: rotulo(d, 540, 540, "A LUZ ATRAVESSA", int(58 * k1) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 1.6) / .4))
    if k2 > .05:
        rotulo(d, 330, 640, "PÁLPEBRA", int(46 * k2) + 1, AMARELO)
        seta(d, 360, 670, px - 10, py + 60, AMARELO, 10)
    k3 = pop(min(1, max(0, t - 2.8) / .4))
    if k3 > .05: rotulo(d, 540, 1170, "VASINHOS DE SANGUE", int(48 * k3) + 1, VERM)
    k4 = pop(min(1, max(0, t - 4.6) / .4))
    if k4 > .05: rotulo(d, 540, 1240, "CORTINA VERMELHA DE FÁBRICA!", int(44 * k4) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="VERMELHO?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: fecha os olhos e vira o rosto pra uma janela clara. Nunca pro sol!"),
    dict(tipo="fato", titulo="FICOU?", desenho=c_contagem, fundo=((40, 40, 40), (10, 10, 10)),
         fala="Três, dois, um... ficou tudo vermelho? Agora tapa os olhos com a mão: escureceu!"),
    dict(tipo="fato", titulo="A CORTINA", desenho=c_cortina, fundo=((255, 240, 220), (240, 150, 110)),
         fala="A luz atravessa a pálpebra, que é fininha e cheia de vasinhos de sangue. E sai com a cor do sangue! Cortina vermelha de fábrica!"),
    dict(tipo="cta", titulo="VERMELHO?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não ficou vermelho? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "palpebra_vermelha.mp4"))
