"""Faz o teste: de olhos fechados, adivinha quando o dedo chega na dobra do cotovelo (CIÊNCIA BIZARRA #53).
Teste de BRAÇO com um amigo, contagem 3-2-1, sem risco.
Fatos: de olhos fechados, com o dedo subindo devagar do pulso pro cotovelo, a pessoa costuma dizer "para!" uns 2,5 cm (1 polegada)
ou mais antes da dobra; Brugger & Meier ("A New Illusion at Your Elbow", Perception, 2015) testaram 90 adultos e propõem, como
parte da explicação, que os neurônios do toque continuam disparando depois do toque lento (Scientific American, "Discover
the Science of School Yard Illusions")."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_braco_sobe import membro
import idioma

SERIE = "CIÊNCIA BIZARRA #53"
T1 = (80, 150, 255); T2 = (14, 30, 110)
PELE = (222, 165, 120); PELE2 = (184, 122, 84); OUTRA = (120, 74, 52); CAM = (250, 120, 90); CAB = (60, 36, 40)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def rosto(d, cx, cy, s, T, aberto=False):
    w = max(5, int(8 * s))
    for sx in (-1, 1): membro(d, [(cx + sx * 88 * s, cy - 40 * s), (cx + sx * 104 * s, cy + 110 * s)], 56 * s, CAB)
    el(d, cx, cy - 22 * s, 118 * s, 118 * s, CAB, w); el(d, cx, cy + 8 * s, 98 * s, 106 * s, PELE, w)
    d.chord([cx - 100 * s, cy - 112 * s, cx + 100 * s, cy + 24 * s], 180, 360, fill=CAB)
    for sx in (-1, 1):
        ex, ey = cx + sx * 40 * s, cy + 8 * s
        if aberto: el(d, ex, ey, 24 * s, 28 * s, (255, 255, 255), max(3, w - 3)); el(d, ex + 8 * s, ey + 8 * s, 10 * s, 12 * s, O, 0)
        else: d.arc([ex - 22 * s, ey - 16 * s, ex + 22 * s, ey + 16 * s], 10, 170, fill=O, width=w)
        el(d, cx + sx * 62 * s, cy + 46 * s, 16 * s, 10 * s, (245, 130, 110), 0)
    if aberto: el(d, cx, cy + 72 * s, 20 * s, 24 * s, (130, 30, 50), w)
    else: d.arc([cx - 24 * s, cy + 46 * s, cx + 24 * s, cy + 76 * s], 15, 165, fill=O, width=w)


def braco(d, xp, y, xc, T, esp=1.0):
    """Braço deitado com a palma pra cima: mão na direita (xp = pulso), dobra do cotovelo em xc."""
    r = 92 * esp
    membro(d, [(xc - 260, y + 26), (xc - 10, y)], r * 1.28, PELE)
    membro(d, [(xc - 10, y), (xp, y + 6)], r * 1.1, PELE); membro(d, [(xc - 10, y), (xc + 190, y + 2)], r * 1.24, PELE)
    for k, (dy, L) in enumerate(((-34, 128), (-11, 150), (13, 146), (36, 118))):
        membro(d, [(xp + 70, y + dy * .8), (xp + 70 + L, y + dy * 1.25 + 3 * math.sin(T * 3 + k))], 25 * esp, PELE)
    membro(d, [(xp + 20, y - 34), (xp + 78, y - 92), (xp + 112, y - 96)], 30 * esp, PELE)
    d.rounded_rectangle([xp - 6, y - 54 * esp, xp + 104, y + 58 * esp], radius=34, fill=PELE, outline=O, width=7)
    d.rectangle([xp - 30, y - 42 * esp, xp + 18, y + 46 * esp], fill=PELE)
    el(d, xc - 10, y, r * .6, r * .52, PELE, 0)
    for dx in (0, 16): d.arc([xc - 40 + dx, y - 50 * esp, xc + 10 + dx, y + 50 * esp], 300, 60, fill=PELE2, width=9)


def dedo(d, x, y, T):
    """Mão de outra pessoa vindo de cima; a ponta do indicador encosta em (x, y)."""
    membro(d, [(x + 96, y - 230), (x + 60, y - 150)], 82, OUTRA)
    el(d, x + 62, y - 150, 62, 54, OUTRA, 8)
    membro(d, [(x + 34, y - 128), (x + 6, y - 64), (x, y - 14)], 31, OUTRA)
    for k in range(3): membro(d, [(x + 58 + k * 20, y - 116 - k * 8), (x + 46 + k * 22, y - 90 - k * 8)], 25, OUTRA)
    for k in (1, 2):
        r = 20 * k + 9 * ((T * 2) % 1); d.ellipse([x - r, y - r * .5, x + r, y + r * .5], outline=(255, 245, 160), width=5)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    d.rounded_rectangle([60, 1130, 1020, 1185], radius=20, fill=(150, 95, 60), outline=O, width=8)
    d.rounded_rectangle([60, 900, 235, 1150], radius=60, fill=CAM, outline=O, width=8)
    rosto(d, 165, 760, .95, T)
    braco(d, 800, 1060, 350, T)
    membro(d, [(130, 1010), (225, 1075)], 136, CAM)
    u = (T * .28) % 1
    dedo(d, 790 - 330 * u, 1035, T)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05:
            rotulo(d, 650, 600, "OLHO FECHADO", int(60 * k) + 1); rotulo(d, 560, 1238, "BEM DEVAGAR!", int(58 * k) + 1, AMARELO)


def c_errou(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    braco(d, 830, 1000, 330, T, 1.35)
    d.line([(330, 880), (330, 1125)], fill=(90, 255, 150), width=10)
    dedo(d, 520, 965, T)
    k = pop(min(1, (t - 1.5) / .35)); rotulo(d, 250, 640, "PARA!", int(96 * k) + 1, AMARELO)
    k = ease(min(1, max(0, t - 2.4) / .4))
    if k > .05:
        d.line([(520, 1100), (520 - 180 * k, 1100)], fill=O, width=24); d.line([(520, 1100), (520 - 180 * k, 1100)], fill=(255, 90, 90), width=12)
        for x in (520, 520 - 180 * k): d.line([(x, 1080), (x, 1120)], fill=(255, 90, 90), width=12)
        rotulo(d, 170, 850, "A DOBRA", int(46 * k) + 1, (140, 255, 180))
        rotulo(d, 540, 1230, "AINDA FALTAVA!", int(62 * k) + 1)


def c_neuronio(d, img, t, T):
    selo(d)
    braco(d, 800, 1130, 300, T, .95)
    x = 470
    # cabeça de perfil simples com cérebro
    cx, cy = 540, 740
    el(d, cx, cy, 235, 180, (255, 160, 180), 10)
    for j in range(5):
        y = cy - 110 + j * 55; L = int(14 - abs(j - 2) * 2.5)
        d.line([(cx - L * 13 + k * 13, y + 15 * math.sin(k * .9 + j * 2)) for k in range(L * 2 + 1)], fill=(205, 90, 125), width=10, joint="curve")
    pts = [(x + 70 * math.sin(v * math.pi), 1090 - 180 * v) for v in [k / 14 for k in range(15)]]
    d.line(pts, fill=O, width=26, joint="curve"); d.line(pts, fill=(255, 235, 130), width=13, joint="curve")
    for i in range(4):
        p = pts[int(((T * 1.6 + i / 4) % 1) * 14)]; el(d, p[0], p[1], 14, 14, (255, 255, 255), 4)
    if t > 1.2:
        for i in range(7):  # disparos
            a = i * .9 + T * .6; r = 110 + 30 * math.sin(i * 2.1); f = .5 + .5 * math.sin(T * 14 + i * 1.7)
            if f > .35:
                zx, zy = cx + math.cos(a) * r * 1.3, cy + math.sin(a) * r * .9; q = 34 * f
                d.polygon([(zx - q * .3, zy - q * 1.3), (zx + q * .6, zy - q * .2), (zx + q * .1, zy - q * .1), (zx + q * .4, zy + q * 1.3), (zx - q * .6, zy + q * .2), (zx - q * .05, zy + q * .1)], fill=AMARELO, outline=O)
    k = pop(min(1, max(0, t - .5) / .4))
    if k > .05: rotulo(d, 880, 600, "90", int(90 * k) + 1, AMARELO, traduzir=False); rotulo(d, 890, 672, "ADULTOS", int(44 * k) + 1)
    k = pop(min(1, max(0, t - 2.2) / .4))
    if k > .05: rotulo(d, 812, 985, "SEGUE DISPARANDO!", int(46 * k) + 1)
    k = pop(min(1, max(0, t - 3.7) / .4))
    if k > .05: rotulo(d, 540, 1238, "CÉREBRO APRESSADO!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="GRITA PARA!", titulo_y=400, desenho=g_teste, fundo=(T1, T2),
         fala="Fecha os olhos! Alguém sobe o dedo pelo seu braço. Chegou no cotovelo? Grita: para!"),
    dict(tipo="fato", titulo="ERROU?", desenho=c_errou, fundo=((250, 170, 80), (170, 60, 60)),
         fala="Três, dois, um... para! Agora olha: o dedo ainda nem chegou lá!"),
    dict(tipo="fato", titulo="A SUSPEITA", desenho=c_neuronio, fundo=((60, 170, 160), (10, 60, 90)),
         fala="A suspeita: os neurônios do toque seguem disparando! Cérebro apressado!"),
    dict(tipo="cta", titulo="GRITA PARA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(T1, T2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Acertou? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "dobra_cotovelo.mp4"))
