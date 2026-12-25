"""Você TEM essa meia-lua branca na unha? Olha o seu polegar (CIÊNCIA BIZARRA #71).
Gancho "VOCÊ TEM?", sozinho e sem objeto (só olhar as próprias unhas), contagem 3-2-1, sem risco.
Fatos: a lúnula, a meia-lua esbranquiçada na base da unha, é a única parte visível da matriz da unha — o lugar onde a
unha é fabricada; aparece mais no polegar e pode não aparecer em outros dedos, escondida embaixo da pele (Cleveland Clinic
"Nail Anatomy" e "Nail Matrix"). As unhas das mãos crescem uns 3 mm por mês e uma unha inteira leva pelo menos 6 meses
pra se refazer (Cleveland Clinic "Nail Anatomy"). O vídeo NÃO fala de doenças nem diz que não ter lúnula é problema."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #71"
F1 = (255, 160, 190); F2 = (170, 40, 100)
PELE = (240, 190, 150); PELE2 = (200, 140, 100); UNHA = (250, 200, 200); LUA = (255, 248, 240)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def dedo_unha(d, cx, cy, s, T, lua=1.0, pele=PELE, destaque=False, cresce=0.0):
    """Dedo de frente, pra cima, com a unha grande; (cx, cy) = centro da unha. lua (0..1) = tamanho da meia-lua visível."""
    w = max(5, int(8 * s))
    d.rounded_rectangle([cx - 95 * s, cy - 150 * s, cx + 95 * s, cy + 330 * s], radius=int(90 * s), fill=pele, outline=O, width=w)
    # unha
    top = cy - 125 * s - cresce * 25 * s
    d.rounded_rectangle([cx - 65 * s, top, cx + 65 * s, cy + 110 * s], radius=int(55 * s), fill=UNHA, outline=O, width=w)
    d.rounded_rectangle([cx - 60 * s, top + 4 * s, cx + 60 * s, top + 30 * s], radius=int(20 * s), fill=(255, 245, 240))
    # meia-lua na base
    if lua > .05:
        rx = 48 * s; ry = 40 * s * lua
        d.chord([cx - rx, cy + 105 * s - 2 * ry, cx + rx, cy + 105 * s], 180, 360, fill=LUA, outline=O, width=max(3, w - 4))
    # cutícula / pele por cima da base
    d.arc([cx - 75 * s, cy + 80 * s, cx + 75 * s, cy + 150 * s], 180, 360, fill=PELE2, width=max(4, w - 1))
    if destaque:
        r = (60 + 6 * math.sin(T * 6)) * s
        d.ellipse([cx - r, cy + 70 * s - r, cx + r, cy + 70 * s + r], outline=AMARELO, width=max(5, int(8 * s)))


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    dedo_unha(d, 540, 860 + 8 * math.sin(T * 1.5), 1.45, T, lua=1.0, destaque=True)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1250, "OLHA O SEU POLEGAR!", int(56 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    dedo_unha(d, 290, 800, .85, T, lua=1.0, pele=(220, 165, 120))
    dedo_unha(d, 790, 800, .85, T, lua=0.0, pele=(245, 205, 175))
    k = pop(min(1, u / .4))
    if k > .05:
        rotulo(d, 290, 560, "POLEGAR", int(50 * k) + 1, (190, 255, 200))
        rotulo(d, 790, 560, "OUTRO DEDO", int(50 * k) + 1, (255, 230, 190))
    k = pop(min(1, max(0, u - 1.2) / .4))
    if k > .05: rotulo(d, 790, 1150, "ESCONDIDA!", int(52 * k) + 1, AMARELO)


def c_fabrica(d, img, t, T):
    selo(d)
    # ponta do dedo de lado, em corte: a unha nasce na matriz, embaixo da pele
    y0, y1 = 660, 1010
    d.rounded_rectangle([60, y0, 1010, y1], radius=175, fill=PELE, outline=O, width=8)
    g = ease(min(1, max(0, t - 2.2) / 3))
    ux1 = 900 + 50 * g
    d.rounded_rectangle([480, y0 - 30, ux1, y0 + 30], radius=28, fill=UNHA, outline=O, width=7)
    # matriz (fábrica) embaixo da pele
    d.rounded_rectangle([250, y0 + 20, 500, y0 + 120], radius=30, fill=(255, 150, 165), outline=O, width=6)
    for i in range(3):
        a = T * 3 + i * 2
        x = 305 + i * 70; y = y0 + 70
        for j in range(6):
            bb = a + j * math.pi / 3
            d.line([(x, y), (x + math.cos(bb) * 22, y + math.sin(bb) * 22)], fill=O, width=5)
        el(d, x, y, 12, 12, (255, 220, 120), 4)
    # meia-lua: o pedacinho da fábrica que aparece
    d.chord([470, y0 - 40, 590, y0 + 40], 180, 360, fill=LUA, outline=O, width=6)
    r = 50 + 6 * math.sin(T * 6)
    d.ellipse([530 - r, y0 - 10 - r, 530 + r, y0 - 10 + r], outline=AMARELO, width=8)
    k = pop(min(1, max(0, t - .4) / .4))
    if k > .05:
        rotulo(d, 375, 870, "FÁBRICA DA UNHA", int(48 * k) + 1, (255, 255, 255))
        rotulo(d, 530, 560, "MEIA-LUA", int(52 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 2.2) / .4))
    if k > .05:
        seta(d, 640, 1090, 900, 1090, (255, 255, 255), 12)
        rotulo(d, 540, 1160, "~3 MM POR MÊS", int(54 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 3.6) / .4))
    if k > .05: rotulo(d, 540, 1238, "UNHA NOVA EM 6 MESES", int(54 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="MEIA-LUA?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Você TEM essa meia-lua branca na unha? Olha o seu polegar agora!"),
    dict(tipo="fato", titulo="ACHOU?", desenho=c_contagem, fundo=((170, 225, 255), (40, 100, 180)),
         fala="Três, dois, um... achou? No polegar é mais fácil. Nos outros, ela pode estar escondida!"),
    dict(tipo="fato", titulo="A FÁBRICA", desenho=c_fabrica, fundo=((255, 215, 140), (200, 110, 30)),
         fala="Essa meia-lua é o único pedaço visível da fábrica da unha. E a unha cresce uns três milímetros por mês!"),
    dict(tipo="cta", titulo="MEIA-LUA?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! E aí..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "lunula.mp4"))
