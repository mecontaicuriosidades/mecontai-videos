"""Faz o teste: põe a base da mão no queixo e estica a mão pelo rosto — o dedo do meio chega quase no começo do cabelo
(CIÊNCIA BIZARRA #79). Teste de MÃO + ROSTO, sozinho e sem objeto, contagem 3-2-1.
Fatos: Vitrúvio, arquiteto romano, em "De Architectura" (livro III, cap. 1, séc. I a.C.): "o rosto, do queixo até o
começo do cabelo, é a décima parte da altura; a mão aberta, do pulso à ponta do dedo do meio, é igual"; e "de braços
abertos, a largura é igual à altura" (tradução de Morgan, Perseus/Perseids). Leonardo da Vinci desenhou essas proporções
no "Homem Vitruviano" (c. 1490; Gallerie dell'Accademia, Veneza). Hoje se sabe que é aproximado: a envergadura dos braços
fica perto da altura na maioria das pessoas (razão ~1; Wikipedia "Arm span"). Por isso a fala diz "quase" e "em muita gente"."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #79"
F1 = (255, 200, 120); F2 = (200, 90, 30)
PELE = (225, 170, 130); PELE2 = (195, 140, 100); CABELO = (60, 35, 25); BLUSA = (60, 170, 150)
MAO = (240, 195, 160); LINHA = (255, 255, 255)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def rosto(d, cx, cy, s, T, feliz=False):
    """Rosto de frente; queixo em cy+200s, começo do cabelo em cy-130s."""
    w = max(5, int(8 * s))
    d.rounded_rectangle([cx - 190 * s, cy + 170 * s, cx + 190 * s, cy + 420 * s], radius=int(90 * s), fill=BLUSA, outline=O, width=w)
    membro(d, [(cx, cy + 150 * s), (cx, cy + 230 * s)], 90 * s, PELE)
    el(d, cx, cy - 60 * s, 175 * s, 175 * s, CABELO, w)
    el(d, cx, cy + 20 * s, 150 * s, 180 * s, PELE, w)
    d.chord([cx - 155 * s, cy - 230 * s, cx + 155 * s, cy - 30 * s], 180, 360, fill=CABELO)
    for k in (-1, 1):
        el(d, cx + k * 152 * s, cy + 20 * s, 22 * s, 38 * s, PELE, w)
    pis = T % 3.1 < .12
    for k in (-1, 1):
        ex, ey = cx + k * 58 * s, cy + 5 * s
        if pis:
            d.line([(ex - 20 * s, ey), (ex + 20 * s, ey)], fill=O, width=w)
        else:
            el(d, ex, ey, 18 * s, 20 * s, (255, 255, 255), max(3, w - 3)); el(d, ex, ey + 3 * s, 9 * s, 10 * s, O, 0)
        d.line([(ex - 22 * s, ey - 38 * s), (ex + 20 * s, ey - 42 * s)], fill=CABELO, width=max(4, w - 1))
    d.line([(cx, cy + 20 * s), (cx - 14 * s, cy + 75 * s), (cx + 6 * s, cy + 80 * s)], fill=PELE2, width=max(4, w - 2), joint="curve")
    if feliz:
        d.chord([cx - 50 * s, cy + 100 * s, cx + 50 * s, cy + 160 * s], 0, 180, fill=(170, 40, 50), outline=O, width=max(3, w - 3))
    else:
        d.arc([cx - 40 * s, cy + 105 * s, cx + 40 * s, cy + 145 * s], 20, 160, fill=O, width=max(4, w - 2))


def mao(d, x, y_base, h, s=1.0, cor=MAO):
    """Mão aberta de pé: base do pulso em (x, y_base), ponta do dedo do meio em y_base - h."""
    w = max(4, int(7 * s))
    pw = h * .42; ph = h * .5
    py0 = y_base - ph
    d.rounded_rectangle([x - pw / 2, py0, x + pw / 2, y_base], radius=int(pw * .3), fill=cor, outline=O, width=w)
    dedos = [(-.36, .78), (-.12, .96), (.12, 1.0), (.36, .82)]
    larg = pw * .23
    for fx, fh in dedos:
        xx = x + fx * pw * .95
        topo = y_base - h * fh if fh < 1 else y_base - h
        if fx == .12:
            topo = y_base - h
        membro(d, [(xx, py0 + 20 * s), (xx, topo + larg / 2)], larg, cor)
    membro(d, [(x - pw / 2 + 12 * s, y_base - ph * .25), (x - pw * .72, y_base - ph * .75)], larg * 1.05, cor)
    d.rounded_rectangle([x - pw / 2 + 2 * s, py0 + 5 * s, x + pw / 2 - 2 * s, py0 + 40 * s], radius=int(15 * s), fill=cor)
    for j in (0, 1):
        d.arc([x - pw * .35, y_base - ph * (.75 - j * .25), x + pw * .35, y_base - ph * (.55 - j * .25)], 200, 340, fill=PELE2, width=max(3, w - 3))


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    cx, cy, s = 540, 820, 1.15
    rosto(d, cx, cy, s, T)
    sobe = ease(min(1, (T * .6) % 1.6))
    queixo = cy + 200 * s; cabelo = cy - 130 * s
    h = (queixo - cabelo) * (.6 + .4 * sobe)
    mao(d, cx + 95 * s, queixo + 10, h, s)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1245, "MÃO NO QUEIXO E ESTICA!", int(52 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    cx, cy, s = 400, 860, 1.0
    rosto(d, cx, cy, s, T, feliz=u > 1.2)
    queixo = cy + 200 * s; cabelo = cy - 130 * s
    mao(d, cx + 85 * s, queixo + 8, queixo - cabelo, s)
    k = ease(min(1, u / .6))
    if k > .05:
        for yy in (cabelo, queixo):
            d.line([(cx - 160, yy), (cx - 160 + 640 * k, yy)], fill=LINHA, width=6)
    k = pop(min(1, max(0, u - .6) / .4))
    if k > .05:
        x = 900
        seta(d, x, (cabelo + queixo) / 2, x, cabelo + 8, AMARELO, 10)
        seta(d, x, (cabelo + queixo) / 2, x, queixo - 8, AMARELO, 10)
        rotulo(d, 540, 560, "CHEGOU NO CABELO?", int(54 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, u - 1.6) / .4))
    if k > .05: rotulo(d, 540, 1235, "QUASE IGUAIS!", int(66 * k) + 1, AMARELO)


def pessoa_aberta(d, cx, cy, s, T, k=1.0):
    """Pessoa de braços abertos dentro de um quadrado (como o Homem Vitruviano, em versão de desenho)."""
    w = max(5, int(8 * s))
    H = 560 * s
    top, base = cy - H / 2, cy + H / 2
    d.rectangle([cx - H / 2, top, cx + H / 2, base], outline=(255, 240, 200), width=6)
    d.ellipse([cx - H * .62, cy - H * .62 + 40 * s, cx + H * .62, cy + H * .62 + 40 * s], outline=(255, 240, 200), width=4)
    # pernas
    membro(d, [(cx - 25 * s, cy + 60 * s), (cx - 40 * s, base - 10 * s)], 40 * s, (50, 80, 160))
    membro(d, [(cx + 25 * s, cy + 60 * s), (cx + 40 * s, base - 10 * s)], 40 * s, (50, 80, 160))
    # braços abertos
    ab = H / 2 - 10 * s
    membro(d, [(cx - 60 * s, top + 150 * s), (cx - ab * k, top + 150 * s)], 34 * s, PELE)
    membro(d, [(cx + 60 * s, top + 150 * s), (cx + ab * k, top + 150 * s)], 34 * s, PELE)
    d.rounded_rectangle([cx - 70 * s, top + 120 * s, cx + 70 * s, cy + 80 * s], radius=int(40 * s), fill=BLUSA, outline=O, width=w)
    el(d, cx, top + 65 * s, 52 * s, 58 * s, PELE, w)
    d.chord([cx - 55 * s, top + 2 * s, cx + 55 * s, top + 70 * s], 180, 360, fill=CABELO)
    for kk in (-1, 1):
        el(d, cx + kk * 20 * s, top + 65 * s, 6 * s, 7 * s, O, 0)
    d.arc([cx - 18 * s, top + 80 * s, cx + 18 * s, top + 100 * s], 20, 160, fill=O, width=4)
    return top, base, cx - ab, cx + ab


def c_vitruvio(d, img, t, T):
    selo(d)
    k = pop(min(1, max(0, t - .2) / .4))
    if k > .05:
        rotulo(d, 540, 545, "ROMA, HÁ ~2 MIL ANOS", int(48 * k) + 1, (255, 255, 255))
    abre = ease(min(1, max(0, t - 1.0) / .8))
    top, base, xe, xd = pessoa_aberta(d, 540, 910, .92, T, k=.35 + .65 * abre)
    k = pop(min(1, max(0, t - 2.6) / .4))
    if k > .05:
        y = top + 150
        seta(d, 540, y - 60, xe + 10, y - 60, AMARELO, 9); seta(d, 540, y - 60, xd - 10, y - 60, AMARELO, 9)
        seta(d, 850, 910, 850, top + 8, AMARELO, 9); seta(d, 850, 910, 850, base - 8, AMARELO, 9)
        rotulo(d, 540, 625, "BRAÇOS ABERTOS: SUA ALTURA", int(46 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 4.6) / .4))
    if k > .05: rotulo(d, 540, 1250, "FITA MÉTRICA EMBUTIDA!", int(52 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="MEDE ISSO!", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: põe a base da mão no queixo e estica a mão pelo rosto!"),
    dict(tipo="fato", titulo="CHEGOU?", desenho=c_contagem, fundo=((170, 220, 255), (40, 90, 180)),
         fala="Três, dois, um... o dedo do meio chegou no cabelo? Em muita gente, a mão tem quase o tamanho do rosto!"),
    dict(tipo="fato", titulo="VITRÚVIO", desenho=c_vitruvio, fundo=((120, 90, 70), (45, 30, 25)),
         fala="Um arquiteto romano já dizia isso há dois mil anos. E de braços abertos, você mede quase a sua altura. Fita métrica embutida!"),
    dict(tipo="cta", titulo="MEDE ISSO!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não chegou? Tenta de novo..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "mao_rosto.mp4"))
