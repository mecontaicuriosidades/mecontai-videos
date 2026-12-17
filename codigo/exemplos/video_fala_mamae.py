"""Faz o teste: fala "mamãe" sem encostar os lábios — sai "nanãe" (CIÊNCIA BIZARRA #48). Teste de BOCA/voz, contagem
3-2-1, sem risco.
Fatos: M, P e B são consoantes bilabiais (só saem com os dois lábios se tocando); ventríloquos trocam M por N, P por T e B
por D (LINGUIST List 13.2072 "Ventriloquists & Labial Consonants", 2002); esses sons estão entre os mais fáceis de
produzir, e por isso palavras como mamá/papá aparecem cedo na fala dos bebês em muitas línguas (Roman Jakobson; The Week
"Why babies in every country on Earth say 'mama'"; Wikipedia "Mama and papa"). Sem conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #48"
T1 = (240, 110, 150); T2 = (100, 16, 70)
PELE = (252, 214, 184); PELE2 = (228, 172, 142); CAB = (214, 104, 48); CAB2 = (180, 80, 36); LAB = (226, 120, 120); LAB2 = (180, 70, 84); BLUSA = (90, 200, 180)
VERM = (240, 80, 70); VERDE = (110, 230, 140)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def boca(d, cx, cy, s, abre):
    """Boca de frente, lábios finos; abre 0 (lábios colados) .. 1."""
    h = 8 + 66 * abre; w = 96 - 14 * abre
    e = 17  # espessura do lábio
    d.ellipse([cx - (w + e) * s, cy - (h + e) * s, cx + (w + e) * s, cy + (h + e + 4) * s], fill=LAB, outline=O, width=max(4, int(6 * s)))
    if abre > .08:
        box = [cx - w * s, cy - h * s, cx + w * s, cy + h * s]
        d.ellipse(box, fill=(84, 18, 34), outline=O, width=max(3, int(5 * s)))
        d.chord([box[0] + 12 * s, box[1] + 4, box[2] - 12 * s, box[3] - 4], 208, 332, fill=(255, 255, 255))
        d.ellipse([cx - 46 * s, cy + h * .25 * s, cx + 46 * s, cy + (h - 4) * s], fill=(240, 130, 136))
    else:
        d.arc([cx - 90 * s, cy - 16 * s, cx + 90 * s, cy + 12 * s], 8, 172, fill=LAB2, width=int(8 * s))


def rosto(d, cx, cy, s, T, abre):
    """Menina ruiva de marias-chiquinhas e sardas."""
    for sx in (-1, 1):  # marias-chiquinhas
        b = math.sin(T * 3 + sx) * 6
        for e, c in ((8, O), (0, CAB)):
            for k in range(8):
                u = k / 7; r = (54 - 30 * u * u) * s + e
                x = cx + sx * (212 + 34 * math.sin(u * 2.6)) * s + b * u; y = cy + (-60 + 250 * u) * s
                d.ellipse([x - r, y - r, x + r, y + r], fill=c)
        x, y = cx + sx * 204 * s, cy - 78 * s; r = 24 * s
        d.ellipse([x - r, y - r, x + r, y + r], fill=BLUSA, outline=O, width=6)
    d.ellipse([cx - 208 * s, cy - 250 * s, cx + 208 * s, cy + 130 * s], fill=CAB, outline=O, width=9)
    d.ellipse([cx - 190 * s, cy - 195 * s, cx + 190 * s, cy + 240 * s], fill=PELE, outline=O, width=8)
    d.chord([cx - 190 * s, cy - 215 * s, cx + 190 * s, cy + 10 * s], 186, 354, fill=CAB)
    d.line([(cx, cy - 244 * s), (cx, cy - 120 * s)], fill=CAB2, width=int(8 * s))
    for sx in (-1, 1):
        ex, ey = cx + sx * 78 * s, cy - 40 * s; r = 38 * s
        if T % 3.1 < .12:
            d.line([(ex - r, ey), (ex + r, ey)], fill=O, width=9)
        else:
            d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(255, 255, 255), outline=O, width=7)
            q = 17 * s; oy = ey + 10 * s; d.ellipse([ex - q, oy - q, ex + q, oy + q], fill=O)
        for k in range(3):
            fx = cx + sx * (96 + k * 24) * s; fy = cy + (28 + (k % 2) * 16) * s; q = 5 * s
            d.ellipse([fx - q, fy - q, fx + q, fy + q], fill=(214, 140, 100))
    d.arc([cx - 20 * s, cy - 10 * s, cx + 20 * s, cy + 30 * s], 20, 160, fill=PELE2, width=int(9 * s))
    boca(d, cx, cy + 128 * s, s * .82, abre)


def balao(d, cx, cy, w, h, px, py, txt, tam, cor, k=1):
    if k < .05: return
    d.polygon([(cx - 40, cy + 20), (cx + 50, cy + 20), (px, py)], fill=(255, 255, 255), outline=O)
    d.line([(cx - 40, cy + 20), (px, py), (cx + 50, cy + 20)], fill=O, width=9)
    d.rounded_rectangle([cx - w * k, cy - h * k, cx + w * k, cy + h * k], radius=int(h * .8 * k), fill=(255, 255, 255), outline=O, width=9)
    d.polygon([(cx - 34, cy + 20), (cx + 44, cy + 20), (cx + 10 + (px - cx) * .3, cy + h * .9)], fill=(255, 255, 255))
    rotulo(d, cx, cy, txt, int(tam * k) + 1, cor)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    ab = .55 + .35 * math.sin(T * 7)
    rosto(d, 400, 900, .92, T, ab)
    balao(d, 830, 680, 205, 84, 610, 850, "MAMÃE", 84, VERM)
    # setas: lábios não se tocam
    y = 900 + 120 * .92
    for s in (-1, 1):
        seta(d, 690, y + s * 20, 690, y + s * 105, AMARELO, 14)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05:
            rotulo(d, 870, 985, "LÁBIOS", int(50 * k) + 1, (255, 255, 255)); rotulo(d, 870, 1045, "SEPARADOS!", int(44 * k) + 1, (255, 255, 255))
            rotulo(d, 640, 1235, "FALA SEM ENCOSTAR!", int(54 * k) + 1, AMARELO)


def c_saiu(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        boca(d, 330, 880, 1.7, .8)
        rotulo(d, 810, 880, str(max(1, n)), int(320 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    if t < 2.6:
        rosto(d, 400, 940, .92, T, .5 + .3 * math.sin(T * 7))
        balao(d, 780, 620, 240, 92, 600, 860, "NANÃE?!", 92, (110, 70, 220), pop(min(1, (t - 1.5) / .35)))
        return
    u = abs(math.sin((t - 2.6) * 4)); boca(d, 540, 900, 2.0, .55 * u if u > .25 else 0)
    for i, l in enumerate("MPB"):
        k = pop(min(1, max(0, t - 2.7 - i * .25) / .3))
        if k > .05:
            x = 270 + i * 270; d.ellipse([x - 78 * k, 590 - 78 * k, x + 78 * k, 590 + 78 * k], fill=(60, 40, 130), outline=O, width=8)
            rotulo(d, x, 590, l, int(104 * k) + 1, AMARELO, traduzir=False)
    k = pop(min(1, max(0, t - 3.8) / .4))
    if k > .05: rotulo(d, 540, 1215, "SÓ COM OS LÁBIOS JUNTOS", int(52 * k) + 1, (255, 255, 255))


def bebe(d, cx, cy, s, T):
    P = (255, 214, 186)
    d.rounded_rectangle([cx - 165 * s, cy + 150 * s, cx + 165 * s, cy + 420 * s], radius=int(90 * s), fill=(120, 210, 230), outline=O, width=9)
    for sx in (-1, 1):
        f = math.sin(T * 7 + sx) * 24
        membro(d, [(cx + sx * 145 * s, cy + 230 * s), (cx + sx * 245 * s, cy + 175 * s + f)], 62 * s, (120, 210, 230))
        q = 40 * s; x, y = cx + sx * 262 * s, cy + 160 * s + f; d.ellipse([x - q, y - q, x + q, y + q], fill=P, outline=O, width=7)
        q = 40 * s; x = cx + sx * 205 * s; d.ellipse([x - q, cy - q, x + q, cy + q], fill=P, outline=O, width=8)
    d.ellipse([cx - 210 * s, cy - 200 * s, cx + 210 * s, cy + 190 * s], fill=P, outline=O, width=9)
    d.arc([cx - 50 * s, cy - 250 * s, cx + 40 * s, cy - 150 * s], 60, 330, fill=O, width=int(14 * s))
    for sx in (-1, 1):
        ex, ey = cx + sx * 84 * s, cy - 6 * s; r = 40 * s
        if T % 2.6 < .12: d.line([(ex - r, ey), (ex + r, ey)], fill=O, width=9)
        else:
            d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=O); q = 14 * s
            d.ellipse([ex - q + 10 * s, ey - 24 * s, ex + q + 10 * s, ey - 24 * s + 2 * q], fill=(255, 255, 255))
        d.ellipse([cx + sx * 140 * s - 32 * s, cy + 50 * s, cx + sx * 140 * s + 32 * s, cy + 92 * s], fill=(255, 160, 160))
    boca(d, cx, cy + 92 * s, .42 * s, max(0, .7 * math.sin(T * 8)))


def c_bebe(d, img, t, T):
    selo(d)
    bebe(d, 540, 830, .82, T)
    balao(d, 265, 600, 185, 74, 420, 790, "MAMÁ!", 72, VERM, pop(min(1, max(0, t - .9) / .35)))
    balao(d, 815, 600, 185, 74, 670, 790, "PAPÁ!", 72, (60, 100, 220), pop(min(1, max(0, t - 1.5) / .35)))
    k = pop(min(1, max(0, t - 4.5) / .4))
    if k > .05: rotulo(d, 540, 1225, "PREGUIÇA GENIAL!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="FALA ISSO!", titulo_y=400, desenho=g_teste, fundo=(T1, T2),
         fala="Tenta falar mamãe sem encostar os lábios! Vai, agora!"),
    dict(tipo="fato", titulo="SAIU ERRADO?", desenho=c_saiu, fundo=((80, 170, 230), (14, 40, 110)),
         fala="Três, dois, um... saiu nanãe, né? Eme, pê e bê só saem com os lábios colados!"),
    dict(tipo="fato", titulo="E O BEBÊ?", desenho=c_bebe, fundo=((190, 220, 110), (40, 100, 60)),
         fala="São dos sons mais fáceis que existem! Por isso bebê começa por mamá e papá. Preguiça genial!"),
    dict(tipo="cta", titulo="FALA ISSO!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(T1, T2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Conseguiu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "fala_mamae.mp4"))
