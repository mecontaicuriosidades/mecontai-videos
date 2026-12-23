"""Faz o teste: passa o dedo na borda de cima da orelha — tem um carocinho? (tubérculo de Darwin) (CIÊNCIA BIZARRA #66).
Gancho "VOCÊ TEM?", sozinho e sem objeto (só o próprio dedo), contagem 3-2-1, sem risco.
Fatos: o tubérculo de Darwin é um espessamento na borda da orelha (hélice), na junção do terço de cima com o do meio;
a frequência varia muito: ~10,4% dos adultos na Espanha, ~40% dos adultos na Índia, ~58% de crianças em idade escolar na
Suécia; Darwin o descreveu nas primeiras páginas de "A Descendência do Homem" (1871) como possível resto da orelha pontuda de
primatas ancestrais (ele o chamou de "ponta de Woolner", em homenagem ao escultor Thomas Woolner) (Wikipedia "Darwin's
tubercle"; John H. McDonald, Univ. of Delaware, "Myths of Human Genetics: Darwin's tubercle"; IFLScience)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #66"
F1 = (160, 100, 220); F2 = (60, 20, 110)
PELE = (240, 190, 150); PELE2 = (205, 140, 105); CAB = (110, 60, 30)
MACACO = (140, 95, 60); MACACO2 = (215, 175, 135)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def orelha(d, cx, cy, s, T, carocinho=True, brilho=False, pele=PELE, pele2=PELE2, ponta=0.0):
    """Orelha direita vista de lado; (cx, cy) = centro. ponta 0..1 deixa a borda de cima pontuda (ancestral)."""
    w = max(5, int(9 * s))
    top = cy - 230 * s - 90 * s * ponta
    pts = [(cx - 40 * s, cy + 220 * s), (cx - 120 * s, cy + 60 * s), (cx - 130 * s, cy - 100 * s), (cx - 60 * s, cy - 210 * s),
           (cx + 30 * ponta * s, top), (cx + 110 * s, cy - 190 * s + 40 * s * ponta), (cx + 140 * s, cy - 80 * s),
           (cx + 120 * s, cy + 40 * s), (cx + 60 * s, cy + 130 * s), (cx + 45 * s, cy + 190 * s), (cx - 55 * s, cy + 190 * s)]
    pts[0] = (cx - 70 * s, cy + 170 * s)
    el(d, cx - 5 * s, cy + 205 * s, 62 * s, 58 * s, pele, w)
    d.polygon(pts, fill=pele, outline=O, width=w)
    d.line(pts + [pts[0]], fill=O, width=w, joint="curve")
    # dobra interna (antélice) e concha
    d.arc([cx - 80 * s, cy - 150 * s, cx + 100 * s, cy + 140 * s], 200, 80, fill=pele2, width=int(22 * s))
    el(d, cx - 10 * s, cy + 40 * s, 55 * s, 70 * s, pele2, 0)
    el(d, cx - 30 * s, cy + 40 * s, 22 * s, 30 * s, (150, 90, 70), 0)
    if carocinho and ponta < .3:
        bx, by = cx + 128 * s, cy - 120 * s
        el(d, bx, by, 26 * s, 22 * s, pele, w)
        if brilho:
            r = (40 + 8 * math.sin(T * 6)) * s
            d.ellipse([bx - r, by - r, bx + r, by + r], outline=AMARELO, width=max(5, int(9 * s)))


def dedo(d, x, y, s=1.0):
    """Dedo apontando pra baixo, com a ponta em (x, y)."""
    d.rounded_rectangle([x - 28 * s, y - 150 * s, x + 28 * s, y + 4 * s], radius=int(28 * s), fill=(225, 170, 130), outline=O, width=7)
    d.rounded_rectangle([x - 17 * s, y - 40 * s, x + 17 * s, y - 4 * s], radius=int(12 * s), fill=(250, 220, 210), outline=O, width=4)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    orelha(d, 520, 900, 1.25, T, brilho=not label)
    # dedo deslizando pela borda de cima
    u = 1 - abs(2 * ((T * .45) % 1) - 1)
    s = 1.25
    x0, y0 = 520 - 60 * s, 900 - 215 * s; x1, y1 = 520 + 130 * s, 900 - 125 * s
    fx = x0 + (x1 - x0) * u; fy = y0 + (y1 - y0) * u
    if label:
        dedo(d, fx, fy - 8, .9)
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1238, "PASSA O DEDO AQUI!", int(58 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    orelha(d, 290, 860, .85, T, carocinho=True, brilho=True)
    orelha(d, 790, 860, .85, T, carocinho=False, pele=(185, 130, 95), pele2=(150, 95, 65))
    k = pop(min(1, u / .4))
    if k > .05:
        rotulo(d, 290, 1150, "TEM", int(54 * k) + 1, (190, 255, 200))
        rotulo(d, 790, 1150, "NÃO TEM", int(54 * k) + 1, (255, 200, 200))
    k = pop(min(1, max(0, u - .9) / .4))
    if k > .05: rotulo(d, 540, 1238, "TUBÉRCULO DE DARWIN", int(54 * k) + 1, AMARELO)


def c_darwin(d, img, t, T):
    selo(d)
    k = ease(min(1, max(0, t - .3) / 1.2))
    orelha(d, 300, 840, .8, T, ponta=1 - k, pele=MACACO2 if k < .5 else PELE, pele2=MACACO if k < .5 else PELE2)
    seta(d, 470, 840, 610, 840, AMARELO, 14)
    orelha(d, 790, 840, .8, T, carocinho=True, brilho=True)
    k2 = pop(min(1, max(0, t - .2) / .4))
    if k2 > .05:
        rotulo(d, 300, 1120, "ANCESTRAL", int(48 * k2) + 1, (255, 230, 190))
        rotulo(d, 790, 1120, "VOCÊ", int(48 * k2) + 1, (255, 230, 190))
        rotulo(d, 540, 560, "DARWIN · 1871", int(50 * k2) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 2.4) / .4))
    if k > .05: rotulo(d, 540, 1238, "ORELHA DE ANCESTRAL!", int(56 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="CAROÇO?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: passa o dedo na borda de cima da sua orelha. Tem um carocinho?"),
    dict(tipo="fato", titulo="ACHOU?", desenho=c_contagem, fundo=((255, 200, 110), (190, 100, 20)),
         fala="Três, dois, um... achou? Uns têm, outros não: é o tubérculo de Darwin!"),
    dict(tipo="fato", titulo="DARWIN", desenho=c_darwin, fundo=((110, 210, 220), (20, 90, 120)),
         fala="O Darwin achou que é resto da orelha pontuda de ancestrais nossos!"),
    dict(tipo="cta", titulo="CAROÇO?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não achou? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "tuberculo_darwin.mp4"))
