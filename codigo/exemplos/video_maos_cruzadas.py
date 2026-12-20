"""Faz o teste: cruza os braços, entrelaça os dedos e vira as mãos pro peito; alguém aponta um dedo SEM encostar e você tenta mexer
— quase sempre mexe o dedo errado (CIÊNCIA BIZARRA #57). Teste de MÃOS com um amigo, contagem 3-2-1, sem risco.
Fatos: é a "ilusão japonesa" (hand-reversal illusion), descrita desde 1904 (Burnett); Van Riper (1935) atribuiu à briga entre o que
o olho vê e o que o corpo sente e relatou que os erros quase sumiam quando o dedo era indicado pelo toque, de olhos vendados;
Hong, Xu, Kang & Tong, "The hand-reversal illusion revisited", Frontiers in Integrative Neuroscience, 2012; passo a passo em
BrainFacts.org (Society for Neuroscience), "Point-to-Finger Illusion"."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_braco_sobe import membro
from video_dobra_cotovelo import dedo

SERIE = "CIÊNCIA BIZARRA #57"
T1 = (255, 140, 120); T2 = (140, 35, 70)
PELE = (226, 170, 128); PELE2 = (196, 138, 98); UNHA = (250, 215, 205); MANGA = (60, 170, 120)
XS = [330 + 60 * k for k in range(8)]


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def maos(d, y, T, alvo=None, mexe=None, ok=None, dy=0):
    """Mãos cruzadas e entrelaçadas, vistas de cima (do jeito que você vê no seu peito). alvo = índice do dedo apontado (brilha),
    mexe = índice do dedo que mexe, ok = True/False mostra ✓/✗ no dedo que mexeu."""
    y = y + dy
    # antebraços cruzando em X
    membro(d, [(130, 1300 + dy), (700, y + 140)], 120, MANGA)
    membro(d, [(950, 1300 + dy), (380, y + 140)], 120, MANGA)
    membro(d, [(560, y + 170), (700, y + 130)], 96, PELE)
    membro(d, [(520, y + 170), (380, y + 130)], 96, PELE2)
    # dorso das mãos (bolo)
    d.rounded_rectangle([290, y - 10, 790, y + 170], radius=80, fill=PELE, outline=O, width=8)
    d.line([(540, y + 10), (540, y + 160)], fill=PELE2, width=6)
    # polegares
    membro(d, [(470, y + 150), (430, y + 220)], 46, PELE2); membro(d, [(610, y + 150), (650, y + 220)], 46, PELE)
    for k, x in enumerate(XS):
        cor = PELE if k % 2 == 0 else PELE2
        wig = 16 * math.sin(T * 22) if mexe == k else 0
        if alvo == k:
            r = 46 + 6 * math.sin(T * 6); d.ellipse([x - r, y - 40 - r, x + r, y - 40 + r], fill=(255, 240, 120), outline=O, width=6)
        el(d, x, y - 30 + wig, 27, 48, cor, 7)
        el(d, x, y - 56 + wig, 15, 14, UNHA, 3)
        if mexe == k and ok is not None:
            if ok: d.line([(x - 24, y - 140), (x - 6, y - 118), (x + 28, y - 166)], fill=(80, 230, 120), width=16)
            else:
                for a, b in (((-24, -166), (24, -118)), ((24, -166), (-24, -118))):
                    d.line([(x + a[0], y + a[1]), (x + b[0], y + b[1])], fill=O, width=24); d.line([(x + a[0], y + a[1]), (x + b[0], y + b[1])], fill=(255, 80, 80), width=14)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    maos(d, 900, T)
    if label:
        for j, (txt, t0) in enumerate((("1. CRUZA", .2), ("2. ENTRELAÇA", 1.0), ("3. VIRA PRO PEITO", 1.8))):
            k = pop(min(1, max(0, t - t0) / .4))
            if k > .05: rotulo(d, 540, 620 + j * 70, txt, int(50 * k) + 1, AMARELO if j == 2 else (255, 255, 255))


def c_aponta(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    alvo, errado = 2, 5
    maos(d, 980, T, alvo=alvo, mexe=errado if u > 1.4 else None, ok=False if u > 2.0 else None)
    k = ease(min(1, u / .5))
    dedo(d, XS[alvo], 980 - 150 - 120 * (1 - k), T)
    k = pop(min(1, max(0, u - .4) / .35))
    if k > .05: rotulo(d, 820, 600, "SEM ENCOSTAR!", int(52 * k) + 1)
    k = pop(min(1, max(0, u - 2.0) / .35))
    if k > .05: rotulo(d, 540, 1238, "MEXEU O ERRADO!", int(60 * k) + 1, AMARELO)


def cerebro(d, cx, cy, s, T):
    el(d, cx, cy, 200 * s, 150 * s, (255, 160, 185), 9)
    d.line([(cx, cy - 140 * s), (cx, cy + 140 * s)], fill=(205, 90, 125), width=9)
    for j in range(4):
        y = cy - 90 * s + j * 60 * s
        for sx in (-1, 1):
            d.line([(cx + sx * (30 + k * 13) * s, y + 14 * s * math.sin(k * .9 + j * 2)) for k in range(11)], fill=(205, 90, 125), width=8, joint="curve")


def c_motivo(d, img, t, T):
    selo(d)
    cerebro(d, 540, 690, 1.0, T)
    a = ease(min(1, max(0, t - .3) / .6))
    for sx in (-1, 1):  # setas E/D trocando de lado
        x0, x1 = 540 + sx * 120, 540 - sx * 120
        x = x0 + (x1 - x0) * a
        rotulo(d, x, 690, "E" if sx < 0 else "D", 80, AMARELO, traduzir=False)
    k = pop(min(1, max(0, t - .5) / .4))
    if k > .05 and t < 2.6: rotulo(d, 540, 880, "MÃOS TROCADAS DE LADO", int(48 * k) + 1)
    k = pop(min(1, max(0, t - 2.6) / .4))
    if k > .05:
        maos(d, 1060, T, mexe=6, ok=True, dy=0)
        dedo(d, XS[6], 1010, T)
        rotulo(d, 250, 930, "ENCOSTOU:", int(48 * k) + 1, (140, 255, 170)); rotulo(d, 250, 990, "ACERTA!", int(56 * k) + 1, (140, 255, 170))
    k = pop(min(1, max(0, t - 4.3) / .4))
    if k > .05: rotulo(d, 540, 1238, "GPS DO CORPO PIFOU!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="MEXE ESSE!", titulo_y=400, desenho=g_teste, fundo=(T1, T2),
         fala="Cruza os braços, entrelaça os dedos e vira as mãos pro peito!"),
    dict(tipo="fato", titulo="MEXEU?", desenho=c_aponta, fundo=((120, 200, 255), (30, 70, 150)),
         fala="Três, dois, um... alguém aponta um dedo, sem encostar. Mexeu o da outra mão?"),
    dict(tipo="fato", titulo="O MOTIVO", desenho=c_motivo, fundo=((250, 210, 110), (190, 110, 40)),
         fala="As mãos trocam de lado e o cérebro se confunde. Se encostar no dedo, o erro quase some!"),
    dict(tipo="cta", titulo="MEXE ESSE!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(T1, T2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Acertou? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "maos_cruzadas.mp4"))
