"""Passa a língua no céu da boca: as ondinhas (rugas palatinas) têm um desenho só seu, como uma digital (CIÊNCIA BIZARRA #69).
Sozinho e sem objeto (só a língua), contagem 3-2-1, sem risco.
Fatos: as rugas palatinas são as dobrinhas atrás dos dentes da frente, no céu da boca; o desenho delas é diferente em cada
pessoa, comparável a uma digital; se formam por volta do 3º mês de gestação (~12ª semana) e depois só crescem; são usadas
na identificação de pessoas (rugoscopia/palatoscopia), proposta desde Allen, 1889 (revisão em PMC4614010, NCBI;
Office of Justice Programs, "Rugoscopy: predominant pattern, uniqueness and stability assessment")."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #69"
F1 = (250, 205, 90); F2 = (170, 105, 10)
GENGIVA = (240, 120, 140); CEU = (250, 165, 175); RUGA = (205, 85, 110)
DENTE = (255, 255, 250); LINGUA = (235, 95, 110); LINGUA2 = (200, 60, 80)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def rugas_pts(cx, cy, s, var=0):
    """Linhas onduladas das rugas palatinas (var muda o desenho = outra pessoa)."""
    linhas = []
    for k in range(4):
        for sx in (-1, 1):
            y0 = cy - 120 * s + k * 42 * s
            pts = []
            for j in range(7):
                u = j / 6
                x = cx + sx * (18 + u * (110 - k * 12)) * s
                y = y0 + (12 * math.sin(u * 6 + k + var * (2 + sx)) + 10 * u * (k - 1.5)) * s
                pts.append((x, y))
            linhas.append(pts)
    return linhas


def ceu(d, cx, cy, s, T, var=0, brilho=False):
    """Céu da boca visto de baixo: arco de dentes (frente em cima) e as rugas atrás dos dentes da frente."""
    w = max(5, int(8 * s))
    a, b = 230 * s, 250 * s
    pts = [(cx + a * math.cos(math.radians(th)), cy - b * math.sin(math.radians(th))) for th in range(0, 181, 10)]
    pts = [(cx + a, cy + 160 * s)] + pts + [(cx - a, cy + 160 * s)]
    d.polygon(pts, fill=GENGIVA, outline=O, width=w)
    a2, b2 = 175 * s, 195 * s
    pi = [(cx + a2 * math.cos(math.radians(th)), cy - b2 * math.sin(math.radians(th))) for th in range(0, 181, 10)]
    pi = [(cx + a2, cy + 160 * s)] + pi + [(cx - a2, cy + 160 * s)]
    d.polygon(pi, fill=CEU)
    for th in range(12, 172, 16):  # dentes
        x = cx + 203 * s * math.cos(math.radians(th)); y = cy - 223 * s * math.sin(math.radians(th))
        el(d, x, y, 22 * s, 20 * s, DENTE, max(3, w - 3))
    for sx in (-1, 1):
        for k in range(3):
            el(d, cx + sx * 203 * s, cy + (25 + k * 48) * s, 22 * s, 21 * s, DENTE, max(3, w - 3))
    d.line([(cx, cy - 170 * s), (cx, cy + 150 * s)], fill=RUGA, width=max(3, int(5 * s)))  # rafe no meio
    cor = AMARELO if brilho and (T % .8 < .4) else RUGA
    for ln in rugas_pts(cx, cy, s, var):
        d.line(ln, fill=cor, width=max(4, int(9 * s)), joint="curve")


def lingua(d, x, y, s):
    el(d, x, y, 70 * s, 52 * s, LINGUA, max(5, int(8 * s)))
    d.line([(x, y - 30 * s), (x, y + 30 * s)], fill=LINGUA2, width=max(3, int(5 * s)))


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    ceu(d, 540, 880, 1.25, T, brilho=not label)
    if label:
        u = math.sin(T * 2.4)
        lingua(d, 540 + 110 * u, 880 - 95 * 1.25, 1.0)
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1250, "LÍNGUA NO CÉU DA BOCA!", int(56 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    ceu(d, 290, 880, .78, T, var=0, brilho=True)
    ceu(d, 790, 880, .78, T, var=2.3, brilho=True)
    k = pop(min(1, u / .4))
    if k > .05:
        rotulo(d, 290, 1130, "VOCÊ", int(52 * k) + 1, (255, 255, 255))
        rotulo(d, 790, 1130, "OUTRA PESSOA", int(48 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, u - .8) / .4))
    if k > .05: rotulo(d, 540, 1250, "RUGAS PALATINAS", int(56 * k) + 1, AMARELO)


def digital(d, cx, cy, r, cor=(120, 70, 50)):
    el(d, cx, cy, r * .8, r, (250, 215, 185), 7)
    for k in range(1, 6):
        rr = r * k / 6
        d.arc([cx - rr * .8, cy - rr, cx + rr * .8, cy + rr], 200 + k * 7, 520 - k * 9, fill=cor, width=6)


def c_digital(d, img, t, T):
    selo(d)
    ceu(d, 330, 860, .78, T, brilho=True)
    k = pop(min(1, max(0, t - .4) / .4))
    if k > .05:
        rotulo(d, 600, 860, "=", int(90 * k) + 1, (255, 255, 255), traduzir=False)
        digital(d, 820, 860, 130 * k)
    k = pop(min(1, max(0, t - 1.6) / .4))
    if k > .05: rotulo(d, 540, 1130, "IDENTIFICA PESSOAS", int(52 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 2.8) / .4))
    if k > .05: rotulo(d, 540, 1250, "DIGITAL NA BOCA!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ONDINHAS?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Passa a língua no céu da boca, atrás dos dentes. Sentiu umas ondinhas?"),
    dict(tipo="fato", titulo="SENTIU?", desenho=c_contagem, fundo=((150, 220, 170), (30, 120, 70)),
         fala="Três, dois, um... sentiu? São as rugas palatinas. E o desenho delas é só seu!"),
    dict(tipo="fato", titulo="IGUAL DIGITAL", desenho=c_digital, fundo=((140, 180, 255), (40, 60, 160)),
         fala="Elas nascem na barriga da mãe e já ajudaram a identificar pessoas. Digital na boca!"),
    dict(tipo="cta", titulo="ONDINHAS?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Duvida? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "ceu_boca.mp4"))
