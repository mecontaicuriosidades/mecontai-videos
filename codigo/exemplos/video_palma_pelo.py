"""Faz o teste: olha a palma da mão e procura UM pelo — não tem nenhum (CIÊNCIA BIZARRA #80).
Teste de PALMA DA MÃO (e sola do pé), sozinho e sem objeto, contagem 3-2-1.
Fatos: a palma das mãos e a sola dos pés não têm pelo porque a pele dali produz naturalmente a proteína DKK2, que trava
o sinal WNT, que comanda o crescimento do pelo; em camundongos, tirando o gene, nasceu pelo na sola; coelhos (e ursos-
polares) têm pelo na sola do pé, e a pele da sola do coelho quase não produz DKK2 (Penn Medicine News, 08/11/2018,
"Researchers Discover Why Some Parts of the Body Have Hair and Others Don't"; Song et al., Cell Reports 2018, PMC6345517).
Sem conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_braco_sobe import membro
from video_mao_rosto import mao
from video_castor import coelho

SERIE = "CIÊNCIA BIZARRA #80"
F1 = (120, 220, 190); F2 = (20, 110, 100)
PELE = (240, 195, 160); PELE2 = (205, 150, 115); PELO = (90, 60, 40)
COELHO = (235, 235, 240); COELHO2 = (200, 200, 210)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def braco_pelos(d, x0, y0, x1, y1, larg, T):
    membro(d, [(x0, y0), (x1, y1)], larg, PELE)
    n = 9
    for i in range(n):
        u = (i + .5) / n
        x = x0 + (x1 - x0) * u; y = y0 + (y1 - y0) * u
        for k in (-1, 1):
            px = x + k * larg * .25
            d.line([(px, y), (px + 8, y - 16)], fill=PELO, width=4)


def lupa(d, x, y, r=95):
    d.line([(x + r * .7, y + r * .7), (x + r * 1.6, y + r * 1.6)], fill=O, width=40)
    d.line([(x + r * .7, y + r * .7), (x + r * 1.6, y + r * 1.6)], fill=(150, 90, 40), width=26)
    d.ellipse([x - r, y - r, x + r, y + r], outline=O, width=26)
    d.ellipse([x - r, y - r, x + r, y + r], outline=(200, 210, 220), width=14)
    d.arc([x - r * .65, y - r * .65, x + r * .2, y + r * .2], 190, 260, fill=(255, 255, 255), width=8)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    braco_pelos(d, 540, 1290, 540, 1080, 150, T)
    mao(d, 540, 1100, 520, 1.1, PELE)
    lx = 540 + 150 * math.sin(T * 1.3); ly = 820 + 90 * math.cos(T * 1.7)
    lupa(d, lx, ly)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1235, "PROCURA UM PELO!", int(58 * k) + 1, AMARELO)


def sola(d, cx, cy, s, cor=PELE, cor2=PELE2, peludo=False, T=0.0):
    """Sola de pé vista de baixo, dedos pra cima."""
    w = max(4, int(7 * s))
    if peludo:
        for i in range(26):
            a = i / 26 * 2 * math.pi
            fx, fy = cx + math.cos(a) * 95 * s, cy + math.sin(a) * 215 * s
            el(d, fx, fy, 30 * s, 30 * s, cor2, 0)
    el(d, cx, cy + 20 * s, 85 * s, 200 * s, cor, w)
    if not peludo:
        el(d, cx + 30 * s, cy + 40 * s, 30 * s, 80 * s, cor2, 0)
        for i, (dx, r) in enumerate(((-52, 34), (-8, 27), (28, 24), (58, 21), (82, 18))):
            el(d, cx + dx * s - 10 * s, cy - 205 * s + i * 14 * s, r * s, r * 1.2 * s, cor, max(3, w - 2))
    else:
        for j in range(18):
            fx = cx + (-60 + (j % 6) * 24) * s; fy = cy + (-150 + (j // 6) * 140) * s
            d.line([(fx, fy), (fx + 10 * s, fy - 22 * s)], fill=cor2, width=max(3, int(5 * s)))
        for i, dx in enumerate((-45, -15, 15, 45)):
            el(d, cx + dx * s, cy - 175 * s, 22 * s, 30 * s, cor, max(3, w - 2))


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    mao(d, 330, 1160, 470, 1.0, PELE)
    k = pop(min(1, max(0, u - 1.0) / .4))
    if k > .05:
        sola(d, 790, 920, .95)
    k = pop(min(1, u / .4))
    if k > .05: rotulo(d, 540, 560, "ACHOU? NENHUM!", int(62 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, u - 1.0) / .4))
    if k > .05: rotulo(d, 540, 1235, "PALMA E SOLA: ZERO PELO", int(50 * k) + 1, AMARELO)


def c_motivo(d, img, t, T):
    selo(d)
    # "freio" na pele: pelo tentando sair e uma trava
    k0 = pop(min(1, max(0, t - .2) / .4))
    if t < 3.2:
        d.rounded_rectangle([140, 900, 940, 1100], radius=30, fill=PELE, outline=O, width=8)
        d.rectangle([146, 900, 934, 960], fill=PELE2)
        for i in range(4):
            x = 260 + i * 180
            hh = 70 + 12 * math.sin(T * 8 + i)
            d.line([(x, 1060), (x, 1060 - hh)], fill=O, width=18)
            d.line([(x, 1060), (x, 1060 - hh)], fill=PELO, width=10)
            el(d, x, 1065, 20, 14, PELE2, 4)
            d.rounded_rectangle([x - 45, 870, x + 45, 905], radius=12, fill=(235, 70, 70), outline=O, width=5)
        if k0 > .05:
            rotulo(d, 540, 580, "A PELE SOLTA UM FREIO", int(52 * k0) + 1, (255, 255, 255))
            rotulo(d, 540, 760, "PROTEÍNA DKK2", int(56 * k0) + 1, (255, 120, 120))
    else:
        u = t - 3.2
        sola(d, 380, 940, 1.0, COELHO, COELHO2, peludo=True, T=T)
        k = pop(min(1, u / .4))
        if k > .05:
            rotulo(d, 540, 580, "O COELHO NÃO TEM O FREIO", int(48 * k) + 1, (255, 255, 255))
            rotulo(d, 790, 700, "PELO NA", int(54 * k) + 1, AMARELO)
            rotulo(d, 790, 765, "SOLA DO PÉ!", int(54 * k) + 1, AMARELO)
            coelho(d, 800, 1010, .6, T)
        k = pop(min(1, max(0, u - 2.4) / .4))
        if k > .05: rotulo(d, 540, 1240, "PANTUFA DE FÁBRICA!", int(56 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ZERO PELO?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: olha a palma da sua mão e procura um pelo. Um só!"),
    dict(tipo="fato", titulo="ACHOU?", desenho=c_contagem, fundo=((255, 230, 140), (210, 140, 20)),
         fala="Três, dois, um... nenhum! Palma da mão e sola do pé não têm pelo nenhum."),
    dict(tipo="fato", titulo="O FREIO", desenho=c_motivo, fundo=((220, 190, 255), (90, 50, 160)),
         fala="A pele dali solta uma proteína que trava o pelo. E o coelho não tem esse freio: tem pelo até na sola do pé. Pantufa de fábrica!"),
    dict(tipo="cta", titulo="ZERO PELO?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Achou um? Então olha de novo..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "palma_pelo.mp4"))
