"""Faz o teste: fecha os olhos e encosta a ponta do dedo no nariz — você acerta sem ver (CIÊNCIA BIZARRA #60). Sozinho, sem objeto,
contagem 3-2-1, sem risco. Fatos: propriocepção, o "sexto sentido" — sensores nos músculos, tendões e articulações (fusos
musculares) informam o cérebro sobre a posição de cada parte do corpo, mesmo de olhos fechados (The Conversation "Proprioception,
our imperceptible 6th sense"; The Scientist "Proprioception: The Sense Within"); Ian Waterman perdeu esse sentido aos 19 anos
(1971) e reaprendeu a andar guiando os movimentos com os olhos (Jonathan Cole, "Losing Touch", Oxford University Press). O vídeo
não traz conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_dois_narizes import dedo
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #60"
F1 = (250, 200, 80); F2 = (170, 90, 20)
PELE = (205, 150, 110); PELE2 = (175, 120, 85); CAB = (30, 25, 25); BLUSA = (90, 70, 200)
SENS = (120, 255, 200)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def pessoa(d, cx, cy, s, T, prog=0.0, sensores=False, feliz=False):
    """Busto de frente, olhos fechados; prog 0..1 leva a ponta do indicador direito até a ponta do nariz.
    (cx, cy) = centro do rosto. Devolve a ponta do nariz."""
    w = max(5, int(8 * s))
    # ombros / blusa
    d.rounded_rectangle([cx - 260 * s, cy + 190 * s, cx + 260 * s, cy + 520 * s], radius=int(120 * s), fill=BLUSA, outline=O, width=w)
    el(d, cx, cy - 10 * s, 160 * s, 175 * s, CAB, w)  # cabelo atrás
    el(d, cx, cy + 10 * s, 130 * s, 150 * s, PELE, w)
    d.chord([cx - 134 * s, cy - 150 * s, cx + 134 * s, cy - 20 * s], 180, 360, fill=CAB)
    for sx in (-1, 1):  # olhos fechados
        ex, ey = cx + sx * 50 * s, cy + 4 * s
        d.arc([ex - 24 * s, ey - 14 * s, ex + 24 * s, ey + 14 * s], 20, 160, fill=O, width=w)
        d.line([(ex - 26 * s, ey - 38 * s), (ex + 24 * s, ey - 42 * s)], fill=O, width=w)
    nx, ny = cx, cy + 50 * s
    d.polygon([(nx, ny - 50 * s), (nx - 26 * s, ny + 10 * s), (nx + 26 * s, ny + 10 * s)], fill=PELE2, outline=O)
    el(d, nx, ny + 6 * s, 28 * s, 18 * s, PELE2, max(3, w - 3))
    if feliz: d.chord([cx - 44 * s, cy + 86 * s, cx + 44 * s, cy + 126 * s], 0, 180, fill=(150, 40, 60), outline=O, width=w)
    else: d.arc([cx - 36 * s, cy + 86 * s, cx + 36 * s, cy + 116 * s], 15, 165, fill=O, width=w)
    alvo = (nx + 4 * s, ny + 4 * s)
    # braço direito (lado esquerdo da tela): ombro -> cotovelo -> mão
    p = ease(prog)
    ombro = (cx - 210 * s, cy + 260 * s)
    cot = (cx - 330 * s + 40 * s * p, cy + 380 * s - 160 * s * p)
    mao = (cx - 420 * s + (alvo[0] - (cx - 420 * s) - 60 * s) * p, cy + 470 * s + (alvo[1] + 80 * s - (cy + 470 * s)) * p)
    membro(d, [ombro, cot, mao], 74 * s, BLUSA)
    el(d, mao[0], mao[1], 46 * s, 42 * s, PELE, w)
    ponta = (mao[0] + (alvo[0] - mao[0]) * .98, mao[1] + (alvo[1] - mao[1]) * .98) if p > .99 else (mao[0] + 60 * s, mao[1] - 80 * s)
    dedo(d, (mao[0] + 10 * s, mao[1] - 20 * s), ponta, 30 * s, PELE)
    if sensores:
        for q in ((ombro[0] + cot[0]) / 2, (ombro[1] + cot[1]) / 2), ((cot[0] + mao[0]) / 2, (cot[1] + mao[1]) / 2), cot, mao:
            r = (10 + 4 * math.sin(T * 7 + q[0])) * s
            el(d, q[0], q[1], r * 1.8, r * 1.8, SENS, 4)
    return alvo


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    prog = .55 + .25 * math.sin(T * 2.2) if label else .7
    pessoa(d, 600, 780, 1.05, T, prog=prog)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1238, "OLHO FECHADO!", int(62 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    prog = min(1, u / .9)
    alvo = pessoa(d, 600, 760, 1.05, T, prog=prog, feliz=prog >= 1)
    if prog >= 1:
        k = pop(min(1, (u - .9) / .3))
        brilhos(d, alvo[0], alvo[1], 90, T, n=6)
        rotulo(d, 780, 545, "BEM NA PONTA!", int(46 * k) + 1, (190, 255, 200))
        k = pop(min(1, max(0, u - 1.3) / .4))
        if k > .05: rotulo(d, 540, 1238, "SEXTO SENTIDO!", int(62 * k) + 1, AMARELO)


def cerebro(d, cx, cy, s, T):
    el(d, cx, cy, 150 * s, 110 * s, (255, 170, 190), 8)
    for k in range(3):
        y = cy - 50 * s + k * 45 * s
        d.arc([cx - 100 * s, y - 20 * s, cx + 100 * s, y + 20 * s], 200, 340, fill=O, width=5)
    d.line([(cx, cy - 110 * s), (cx, cy + 110 * s)], fill=O, width=6)


def c_segredo(d, img, t, T):
    selo(d)
    cerebro(d, 790, 640, .75, T)
    # braço grande dobrado com sensores
    pts = [(180, 1180), (380, 900), (640, 1000)]
    membro(d, pts, 110, PELE)
    el(d, 690, 1000, 70, 60, PELE, 8)
    for i, q in enumerate(((280, 1040), (510, 950), (380, 900), (640, 1000))):
        r = 16 + 5 * math.sin(T * 7 + i)
        el(d, q[0], q[1], r, r, SENS, 5)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05:
        rotulo(d, 330, 760, "SENSORES", int(50 * k) + 1, SENS)
        rotulo(d, 330, 820, "NOS MÚSCULOS", int(44 * k) + 1, SENS)
    if t > 1.0:
        u = ((T * 1.2) % 1)
        x = 520 + (720 - 520) * u; y = 940 + (740 - 940) * u
        seta(d, 540, 920, 700, 740, (255, 255, 255), 10)
        el(d, x, y, 12, 12, AMARELO, 4)
    k = pop(min(1, max(0, t - 2.4) / .4))
    if k > .05: rotulo(d, 540, 1238, "RADAR INTERNO!", int(60 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="NO NARIZ!", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Fecha os olhos e encosta a ponta do dedo no nariz! Agora!"),
    dict(tipo="fato", titulo="ACERTOU?", desenho=c_contagem, fundo=((150, 120, 255), (40, 20, 110)),
         fala="Três, dois, um... acertou sem ver? É o seu sexto sentido!"),
    dict(tipo="fato", titulo="O SEGREDO", desenho=c_segredo, fundo=((90, 210, 230), (20, 80, 120)),
         fala="Sensores nos músculos contam pro cérebro onde está cada parte do corpo. Radar interno!"),
    dict(tipo="cta", titulo="NO NARIZ!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Errou o nariz? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "dedo_nariz.mp4"))
