"""Faz o teste: tapa o nariz, deixa um pedacinho de chocolate derreter na boca e depois solta (CIÊNCIA BIZARRA #54).
Teste de NARIZ + LÍNGUA, contagem 3-2-1, sem risco (a pessoa respira pela boca; o chocolate derrete, não precisa mastigar).
Fatos: a língua sente só os gostos básicos (doce, amargo, azedo, salgado, umami); com o nariz tapado sobra quase só o doce, e o
resto do sabor é cheiro que sobe da boca pro nariz por trás da garganta, o olfato retronasal (Scientific American, "Savory
Science: Jelly Bean Taste Test"; The Franklin Institute, "Jelly Bean Taste Test"; Yale News 2015)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #54"
T1 = (255, 130, 170); T2 = (110, 20, 70)
PELE = (196, 132, 92); PELE2 = (160, 100, 68); CAB = (30, 24, 40); CHOCO = (110, 60, 36); CHOCO2 = (150, 90, 56); LING = (240, 100, 120)
AROMA = (255, 205, 110)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def choco(d, x, y, r):
    d.rounded_rectangle([x - r, y - r * .8, x + r, y + r * .8], radius=int(r * .25), fill=CHOCO, outline=O, width=6)
    d.rounded_rectangle([x - r * .6, y - r * .45, x + r * .6, y + r * .4], radius=int(r * .18), outline=CHOCO2, width=max(4, int(r * .16)))


def cara(d, cx, cy, s, T, tapa=1.0, feliz=False):
    """De frente. tapa 1 = mão apertando o nariz; 0 = mão longe."""
    w = max(6, int(9 * s))
    membro(d, [(cx, cy + 130 * s), (cx, cy + 250 * s)], 96 * s, PELE)
    d.rounded_rectangle([cx - 200 * s, cy + 215 * s, cx + 200 * s, cy + 420 * s], radius=int(80 * s), fill=(80, 200, 190), outline=O, width=w)
    for a in range(0, 181, 22):
        r = math.radians(180 + a); el(d, cx + math.cos(r) * 150 * s, cy - 30 * s + math.sin(r) * 150 * s, 58 * s, 58 * s, CAB, 0)
    for sx in (-1, 1): el(d, cx + sx * 152 * s, cy + 20 * s, 28 * s, 38 * s, PELE, w)
    el(d, cx, cy + 10 * s, 152 * s, 160 * s, PELE, w)
    d.chord([cx - 140 * s, cy - 150 * s, cx + 140 * s, cy - 10 * s], 190, 350, fill=CAB)
    for sx in (-1, 1):
        ex, ey = cx + sx * 64 * s, cy - 14 * s
        if feliz: d.arc([ex - 30 * s, ey - 20 * s, ex + 30 * s, ey + 34 * s], 200, 340, fill=O, width=w + 2)
        elif T % 2.6 < .12: d.line([(ex - 24 * s, ey), (ex + 24 * s, ey)], fill=O, width=w)
        else: el(d, ex, ey, 30 * s, 34 * s, (255, 255, 255), w - 3); el(d, ex - sx * 8 * s, ey + 6 * s, 13 * s, 16 * s, O, 0)
        el(d, cx + sx * 100 * s, cy + 58 * s, 26 * s, 17 * s, (235, 110, 100), 0)
    el(d, cx, cy + 38 * s, 27 * s, 23 * s, PELE2, w - 2)
    if feliz:
        d.chord([cx - 62 * s, cy + 46 * s, cx + 62 * s, cy + 142 * s], 0, 180, fill=(130, 24, 44), outline=O, width=w); el(d, cx, cy + 122 * s, 30 * s, 16 * s, LING, 0)
    else:
        el(d, cx, cy + 104 * s, 44 * s, 32 * s, (130, 24, 44), w); el(d, cx, cy + 116 * s, 30 * s, 16 * s, LING, 0); choco(d, cx, cy + 103 * s, 19 * s)
    hx, hy = cx + (34 + 150 * (1 - tapa)) * s, cy + (40 - 40 * (1 - tapa)) * s
    membro(d, [(cx + 330 * s, cy + 330 * s), (hx + 120 * s, hy + 84 * s)], 74 * s, PELE)
    el(d, hx + 100 * s, hy + 62 * s, 66 * s, 58 * s, PELE, w)
    ab = 34 * (1 - tapa)
    membro(d, [(hx + 74 * s, hy + 30 * s), (hx + 24 * s, hy - (34 + ab) * s), (hx - 18 * s, hy - (12 + ab) * s)], 32 * s, PELE)
    membro(d, [(hx + 60 * s, hy + 66 * s), (hx + 14 * s, hy + (40 + ab * .4) * s), (hx - 14 * s, hy + (14 + ab * .4) * s)], 34 * s, PELE)
    for k in (0, 1, 2): d.arc([hx + (78 + k * 20) * s, hy + (20 + k * 12) * s, hx + (138 + k * 20) * s, hy + (64 + k * 12) * s], 170, 280, fill=O, width=w - 3)


def onda(d, pts, T, cor=AROMA, w=16):
    d.line(pts, fill=O, width=w + 10, joint="curve"); d.line(pts, fill=cor, width=w, joint="curve")


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    cara(d, 480, 800, 1.0, T)
    choco(d, 170, 1080, 62 + 3 * math.sin(T * 4))
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05:
            rotulo(d, 860, 640, "TAPA O", int(56 * k) + 1); rotulo(d, 860, 704, "NARIZ!", int(56 * k) + 1)
            rotulo(d, 540, 1238, "E DEIXA DERRETER", int(58 * k) + 1, AMARELO)


def c_solta(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    g = ease((t - 1.5) / .4)
    for i in range(10):  # explosão de sabor atrás da cabeça
        a = i * math.pi / 5 + T * .5; r0, r1 = 210, 210 + 120 * g
        d.polygon([(500 + math.cos(a - .12) * r0, 830 + math.sin(a - .12) * r0), (500 + math.cos(a + .12) * r0, 830 + math.sin(a + .12) * r0), (500 + math.cos(a) * r1, 830 + math.sin(a) * r1)], fill=AROMA, outline=O)
    cara(d, 500, 820, .9, T, tapa=1 - g, feliz=True)
    for i, (x, y) in enumerate(((150, 640), (120, 950), (880, 610))): choco(d, x, y + 14 * math.sin(T * 4 + i), 44 * g)
    k = pop(min(1, max(0, t - 2.5) / .4))
    if k > .05: rotulo(d, 540, 1235, "OLHA O SABOR!", int(66 * k) + 1, AMARELO)


def c_perfil(d, img, t, T):
    selo(d)
    w = 10
    # cabeça em corte, olhando pra direita
    cont = [(330, 1200), (330, 1060), (250, 940), (235, 780), (300, 640), (430, 575), (580, 580), (680, 640), (705, 730), (790, 830), (800, 862), (728, 880),
            (738, 925), (724, 950), (742, 990), (716, 1050), (640, 1085), (520, 1090), (510, 1200)]
    d.polygon(cont, fill=PELE); d.line(cont, fill=O, width=w, joint="curve")
    d.polygon([(250, 940), (235, 780), (300, 640), (430, 575), (580, 580), (670, 634), (560, 665), (430, 680), (350, 780), (330, 930)], fill=CAB)
    el(d, 628, 740, 24, 28, (255, 255, 255), 6); el(d, 636, 744, 11, 14, O, 0)
    canal = [(760, 850), (690, 835), (560, 825), (470, 860), (440, 940), (440, 1030), (430, 1195)]  # nariz -> garganta
    d.line(canal, fill=O, width=66, joint="curve"); d.line(canal, fill=(120, 30, 50), width=48, joint="curve")
    boca = [(724, 950), (600, 950), (440, 985)]
    d.line(boca, fill=O, width=78, joint="curve"); d.line(boca, fill=(120, 30, 50), width=60, joint="curve")
    d.line(canal[3:], fill=(120, 30, 50), width=48, joint="curve")
    membro(d, [(500, 1000), (600, 978), (690, 974)], 40, LING); choco(d, 618, 948, 25)
    el(d, 590, 792, 60, 22, (255, 235, 120), 6)  # sensores de cheiro
    if t > 2.2:
        cam = [(600, 930), (500, 945), (448, 925), (462, 870), (540, 828), (600, 820), (720, 842)]
        for i in range(8):
            u = ((T * .45 + i / 8) % 1) * 6; k = int(u); f = u - k; p, q = cam[k], cam[min(6, k + 1)]
            el(d, p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f, 13, 13, AROMA, 4)
    k = pop(min(1, max(0, t - .4) / .4))
    if k > .05:
        rotulo(d, 900, 1060, "SÓ DOCE,", int(44 * k) + 1, (255, 190, 205)); rotulo(d, 900, 1114, "AMARGO...", int(44 * k) + 1, (255, 190, 205)); seta(d, 800, 1050, 690, 996, (255, 190, 205), 11)
    k = pop(min(1, max(0, t - 2.6) / .4))
    if k > .05: rotulo(d, 870, 620, "O CHEIRO", int(50 * k) + 1, AROMA); rotulo(d, 870, 680, "SOBE!", int(50 * k) + 1, AROMA); seta(d, 790, 715, 650, 790, AROMA, 11)
    k = pop(min(1, max(0, t - 4.4) / .4))
    if k > .05: rotulo(d, 540, 1240, "VOCÊ COME COM O NARIZ!", int(56 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="SEM GOSTO?", titulo_y=400, desenho=g_teste, fundo=(T1, T2),
         fala="Tapa o nariz e deixa um pedacinho de chocolate derreter na boca! Cadê o gosto?"),
    dict(tipo="fato", titulo="SOLTA!", desenho=c_solta, fundo=((110, 90, 210), (40, 20, 100)),
         fala="Três, dois, um... solta! O gosto de chocolate chega de uma vez!"),
    dict(tipo="fato", titulo="O SEGREDO", desenho=c_perfil, fundo=((70, 180, 200), (14, 60, 100)),
         fala="A língua só sente o básico, tipo doce e amargo. O resto é cheiro! Você come com o nariz!"),
    dict(tipo="cta", titulo="SEM GOSTO?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(T1, T2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não sentiu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "gosto_nariz.mp4"))
