"""Faz o teste: de olhos fechados, alguém toca um dedo do seu pé e você tenta adivinhar qual — nos do meio quase todo
mundo se confunde (CIÊNCIA BIZARRA #44). Teste com o próprio corpo (pé), contagem 3-2-1, sem risco.
Fatos: Universidade de Oxford (Cicmil, Meyer & Stein, revista Perception, 2015; ScienceDaily 22/09/2015): acerto de 94%
no dedão e no mindinho, 57% no 2º, 60% no 3º e 79% no 4º dedo; todos os testados erraram alguma vez; pouco menos da
metade sentiu que faltava um dedo. Curiosidade, sem conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #44"
R1 = (250, 150, 190); R2 = (120, 24, 90)
PELE = (250, 208, 178); PELE2 = (228, 172, 144); MAO = (140, 92, 62); VERM = (240, 80, 70); VERDE = (110, 230, 140)
# dedos: (x, y da ponta, raio) relativos ao pé
DEDOS = [(-120, -235, 58), (-32, -262, 38), (38, -240, 36), (98, -205, 34), (150, -155, 32)]


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def pe(d, cx, cy, s, aceso=None, some=None, T=0):
    """Pé visto de cima, dedos pra cima. aceso = índice que brilha; some = índice que desaparece."""
    P = lambda x, y: (cx + x * s, cy + y * s)
    base = [(-110, -120), (-30, -135), (35, -120), (90, -100), (132, -70)]
    for e, c in ((9, O), (0, PELE)):
        corpo = [(0, 250, 92), (-8, 150, 98), (-14, 50, 112), (-6, -40, 140)]
        for i in range(3):
            for k in range(12):
                u = k / 12
                x, y, r = [corpo[i][j] * (1 - u) + corpo[i + 1][j] * u for j in range(3)]
                a, b = P(x, y); q = r * s + e
                d.ellipse([a - q, b - q, a + q, b + q], fill=c)
        a, b = P(-6, -40); q = 140 * s + e; d.ellipse([a - q, b - q, a + q, b + q], fill=c)
        for i, ((bx, by), (x, y, r)) in enumerate(zip(base, DEDOS)):
            if i == some: continue
            cor = c
            if c != O and i == aceso:
                q = r * s
                a, b = P(bx, by); a1, b1 = P(x, y)
                d.line([(a, b), (a1, b1)], fill=c, width=int(q * 2)); cor = (255, 225, 90)
            p0, p1 = P(bx, by), P(x, y); q = r * s + e
            if cor != c:
                p0 = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
            d.line([p0, p1], fill=cor, width=int(q * 2))
            d.ellipse([p0[0] - q, p0[1] - q, p0[0] + q, p0[1] + q], fill=cor)
            d.ellipse([p1[0] - q, p1[1] - q, p1[0] + q, p1[1] + q], fill=cor)
    for i, (x, y, r) in enumerate(DEDOS):
        a, b = P(x, y); q = r * s
        if i == some:
            for k in range(0, 360, 40):
                d.arc([a - q, b - q, a + q, b + q * 1.6], k, k + 22, fill=(255, 255, 255), width=8)
            continue
        d.ellipse([a - q * .55, b - q * .7, a + q * .55, b + q * .3], fill=(255, 235, 228), outline=O, width=max(2, int(4 * s)))
    return [P(x, y) for x, y, _ in DEDOS]


def rosto(d, cx, cy, s, T, duvida=True):
    """Rosto de olhos fechados."""
    d.ellipse([cx - 118 * s, cy - 128 * s, cx + 118 * s, cy + 90 * s], fill=(60, 40, 40), outline=O, width=7)
    d.ellipse([cx - 100 * s, cy - 88 * s, cx + 100 * s, cy + 108 * s], fill=MAO, outline=O, width=7)
    d.chord([cx - 100 * s, cy - 105 * s, cx + 100 * s, cy + 30 * s], 190, 350, fill=(60, 40, 40))
    for sx in (-1, 1):
        x = cx + sx * 40 * s
        d.arc([x - 22 * s, cy - 14 * s, x + 22 * s, cy + 18 * s], 10, 170, fill=O, width=int(8 * s))
    if duvida:
        d.line([(cx - 26 * s, cy + 66 * s), (cx + 26 * s, cy + (58 + 6 * math.sin(T * 5)) * s)], fill=O, width=int(8 * s))
    else:
        d.ellipse([cx - 18 * s, cy + 44 * s, cx + 18 * s, cy + 80 * s], fill=(110, 30, 40), outline=O, width=5)


def cutuca(d, x, y):
    """Mão que cutuca, vinda de cima à direita."""
    membro(d, [(x + 350, y - 88), (x + 240, y - 62)], 96, (80, 190, 180))
    membro(d, [(x + 232, y - 60), (x + 190, y - 50)], 88, PELE)
    membro(d, [(x + 160, y - 56), (x + 14, y - 8)], 34, PELE)
    for k in range(3):
        membro(d, [(x + 186 + k * 18, y - 34 - k * 4), (x + 156 + k * 20, y - 20 - k * 4)], 30, PELE)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    ps = pe(d, 600, 1030, .98, aceso=1)
    f = 14 * abs(math.sin(T * 5))
    cutuca(d, ps[1][0] + 14 + f, ps[1][1] - 24 - f)
    rosto(d, 210, 760, .95, T)
    for i in range(2):
        rotulo(d, 90 + i * 250, 640 - 12 * math.sin(T * 3 + i), "?", 84, AMARELO, traduzir=False)
    if label:
        k = pop(min(1, max(0, t - 0.2) / 0.5))
        if k > 0.05:
            rotulo(d, 225, 915, "OLHO FECHADO", int(42 * k) + 1, (255, 255, 255))
            rotulo(d, 540, 1235, "ADIVINHA O DEDO!", int(58 * k) + 1, AMARELO)


def c_errou(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / 0.5); u = (t % 0.5) / 0.5
        pe(d, 380, 930, 1.0, aceso=None)
        rotulo(d, 820, 860, str(max(1, n)), int(300 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    ps = pe(d, 540, 1000, 1.15, aceso=1 + int(T * 2.5) % 2)
    pct = [94, 57, 60, 79, 94]
    pos = [(225, 665), (405, 585), (655, 585), (830, 675), (910, 810)]
    for i, (x, y) in enumerate(pos):
        k = pop(min(1, max(0, t - 1.6 - i * .15) / .35))
        if k > 0.05:
            ruim = i in (1, 2)
            d.line([(x, y + 20), (ps[i][0], ps[i][1] - 20)], fill=(255, 255, 255), width=6)
            rotulo(d, x, y, f"{pct[i]}%", int((78 if ruim else 60) * k) + 1, VERM if ruim else VERDE, traduzir=False)
    k = pop(min(1, max(0, t - 2.4) / .4))
    if k > 0.05:
        rotulo(d, 540, 1225, "ACERTOS POR DEDO", int(56 * k) + 1, AMARELO)


def c_sumiu(d, img, t, T):
    selo(d)
    g = t > .9
    ps = pe(d, 330, 980, 1.05, some=1 if g else None)
    if g:
        rotulo(d, ps[1][0], ps[1][1] - 80 + 8 * math.sin(T * 6), "?", 100, AMARELO, traduzir=False)
    # quase metade das pessoas
    for i in range(10):
        k = pop(min(1, max(0, t - .5 - i * .06) / .3))
        if k < .05: continue
        x = 660 + (i % 5) * 82; y = 800 + (i // 5) * 190
        c = (255, 225, 90) if i < 4 or (i == 4) else (150, 140, 175)
        if i == 4:  # "quase" metade: ícone pela metade
            c = (205, 185, 120)
        d.ellipse([x - 24, y - 74, x + 24, y - 26], fill=c, outline=O, width=5)
        d.rounded_rectangle([x - 30, y - 20, x + 30, y + 72], radius=20, fill=c, outline=O, width=5)
    k = pop(min(1, max(0, t - 1.0) / .4))
    if k > 0.05:
        rotulo(d, 820, 655, "QUASE METADE", int(50 * k) + 1, (255, 225, 90))
        rotulo(d, 820, 1110, "OXFORD · 2015", int(44 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 2.6) / .4))
    if k > 0.05:
        rotulo(d, 540, 1225, "CÉREBRO PERDIDO NO PÉ!", int(54 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="QUAL DEDO?", titulo_y=400, desenho=g_teste, fundo=(R1, R2),
         fala="Fecha os olhos e pede pra alguém tocar um dedo do seu pé!"),
    dict(tipo="fato", titulo="ERROU?", desenho=c_errou, fundo=((90, 140, 220), (16, 26, 84)),
         fala="Três, dois, um... qual foi? Nos dedos do meio, todo mundo se enrola!"),
    dict(tipo="fato", titulo="CADÊ O DEDO?", desenho=c_sumiu, fundo=((240, 160, 80), (120, 44, 30)),
         fala="Em Oxford, quase metade sentiu até que faltava um dedo! Cérebro perdido no pé!"),
    dict(tipo="cta", titulo="QUAL DEDO?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(R1, R2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Acertou todos? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "dedo_pe.mp4"))
