"""Faz o teste: fica num pé só (perto de uma parede) e fecha os olhos — o equilíbrio desaba (CIÊNCIA BIZARRA #55).
Teste de PERNA/PÉ + OLHOS, contagem 3-2-1, com apoio por perto (sem risco).
Fatos: no teste de apoio unipodal, adultos de 18 a 39 anos ficaram em média ~43 s num pé só de olhos abertos e ~9 s de olhos
fechados (Springer et al., "Normative values for the unipedal stance test with eyes open and closed", Journal of Geriatric
Physical Therapy, 2007; tabela na Shirley Ryan AbilityLab). A visão é uma das 3 fontes do equilíbrio, junto com o ouvido interno
e os sensores dos pés e músculos."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #55"
T1 = (90, 210, 170); T2 = (15, 85, 85)
PELE = (232, 180, 140); CAB = (70, 45, 35); CAM = (90, 120, 240); CALCA = (50, 60, 90); TENIS = (250, 250, 250)
PAREDE = (240, 225, 200); PAREDE2 = (210, 190, 160)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def parede(d, x0, x1, y0=600, y1=1250):
    d.rectangle([x0, y0, x1, y1], fill=PAREDE, outline=O, width=8)
    for i, y in enumerate(range(y0 + 60, y1, 60)):
        d.line([(x0, y), (x1, y)], fill=PAREDE2, width=5)
        off = 0 if i % 2 else 50
        for x in range(x0 + off, x1, 100): d.line([(x, y - 60), (x, y)], fill=PAREDE2, width=5)


def pessoa(d, fx, fy, s, T, olhos=True, ang=0.0, bracos=0.0):
    """De frente, apoiada no pé direito (da tela: esquerdo) em (fx, fy); a outra perna dobrada. ang = inclinação (rad) em volta do pé.
    bracos 0..1 = braços abertos tentando se equilibrar."""
    ca, sa = math.cos(ang), math.sin(ang)
    def P(x, y):  # x,y relativos ao pé, y pra cima negativo
        return (fx + (x * ca - y * sa) * s, fy + (x * sa + y * ca) * s)
    w = max(5, int(8 * s))
    # perna de apoio
    membro(d, [P(0, -10), P(4, -170), P(10, -330)], 46 * s, CALCA)
    el(d, *P(18, -6), 40 * s, 20 * s, TENIS, w)
    # perna dobrada
    membro(d, [P(70, -330), P(120, -220), P(40, -170)], 44 * s, CALCA)
    el(d, *P(30, -170), 36 * s, 18 * s, TENIS, w)
    # tronco
    tr = [P(-30, -330), P(100, -330), P(110, -560), P(-40, -560)]
    d.polygon(tr, fill=CAM); d.line(tr + tr[:1], fill=O, width=w, joint="curve")
    # braços
    b = bracos
    for sx, ox in ((-1, -40), (1, 110)):
        sh = P(ox, -540); el_ = P(ox + sx * (40 + 80 * b), -460 + 40 * b); hd = P(ox + sx * (30 + 170 * b), -380 + 120 * b)
        membro(d, [sh, el_, hd], 36 * s, CAM); el(d, *hd, 22 * s, 22 * s, PELE, max(3, w - 2))
    # cabeça
    hx, hy = P(35, -660)
    el(d, hx, hy - 12 * s, 92 * s, 92 * s, CAB, w)
    el(d, hx, hy + 8 * s, 76 * s, 82 * s, PELE, w)
    d.chord([hx - 80 * s, hy - 100 * s, hx + 80 * s, hy + 10 * s], 180, 360, fill=CAB)
    for sx in (-1, 1):
        ex, ey = hx + sx * 30 * s, hy + 6 * s
        if olhos and T % 3.0 > .12:
            el(d, ex, ey, 17 * s, 20 * s, (255, 255, 255), max(3, w - 3)); el(d, ex + 3 * s, ey + 4 * s, 8 * s, 10 * s, O, 0)
        else: d.arc([ex - 17 * s, ey - 12 * s, ex + 17 * s, ey + 12 * s], 10, 170, fill=O, width=w)
    if olhos: d.arc([hx - 22 * s, hy + 34 * s, hx + 22 * s, hy + 62 * s], 15, 165, fill=O, width=w)
    else: el(d, hx, hy + 48 * s, 14 * s, 12 * s, (130, 30, 50), max(3, w - 3))


def chao(d, y=1200):
    d.rectangle([0, y, 1080, 1920], fill=(170, 120, 80)); d.line([(0, y), (1080, y)], fill=O, width=8)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    parede(d, 40, 210)
    chao(d)
    olhos = (t < 2.2) or not label
    pessoa(d, 380, 1205, .8, T, olhos=olhos)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 760, 640, "NUM PÉ SÓ", int(62 * k) + 1); rotulo(d, 760, 712, "PERTO DA PAREDE", int(44 * k) + 1, (200, 255, 230))
        k = pop(min(1, max(0, t - 2.2) / .4))
        if k > .05: rotulo(d, 760, 900, "FECHA OS", int(62 * k) + 1, AMARELO); rotulo(d, 760, 970, "OLHOS!", int(70 * k) + 1, AMARELO)


def c_balanca(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    parede(d, 870, 1060)
    chao(d)
    u = t - 1.5
    ang = .16 * math.sin(u * 5.5) * min(1, u / .6)
    pessoa(d, 470, 1205, .9, T, olhos=False, ang=ang, bracos=min(1, u / .5))
    for i in range(3):  # tremidinhas
        x = 470 + (-1) ** i * (220 + 20 * i); y = 640 + 60 * i
        d.arc([x - 40, y - 20, x + 40, y + 20], 200 if i % 2 else 20, 340 if i % 2 else 160, fill=(255, 255, 255), width=8)


def olho_icone(d, cx, cy, aberto):
    if aberto:
        el(d, cx, cy, 52, 30, (255, 255, 255), 7); el(d, cx, cy, 20, 20, (60, 120, 200), 0); el(d, cx, cy, 9, 9, O, 0)
    else:
        d.arc([cx - 52, cy - 30, cx + 52, cy + 30], 10, 170, fill=O, width=12)
        for k in (-30, 0, 30): d.line([(cx + k, cy + 28), (cx + k * 1.2, cy + 46)], fill=O, width=8)


def c_placar(d, img, t, T):
    selo(d)
    base = 1040
    d.line([(120, base), (960, base)], fill=O, width=10)
    for i, (x, alvo, aberto, cor, txt, t0) in enumerate(((330, 43, True, (90, 230, 140), "ABERTO", .3), (750, 9, False, (255, 110, 100), "FECHADO", 2.0))):
        k = ease(min(1, max(0, t - t0) / .9))
        h = 380 * alvo / 43 * k
        d.rounded_rectangle([x - 110, base - h - 2, x + 110, base], radius=24, fill=cor, outline=O, width=8)
        olho_icone(d, x, base + 55, aberto)
        if k > .02:
            rotulo(d, x, base - h - 60, f"{int(round(alvo * k))} s", 72, AMARELO, traduzir=False)
            rotulo(d, x, base + 130, txt, 46)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05: rotulo(d, 540, 515, "NUM PÉ SÓ: ADULTOS JOVENS", int(42 * k) + 1, (200, 255, 230))
    k = pop(min(1, max(0, t - 3.4) / .4))
    if k > .05: rotulo(d, 540, 1238, "O OLHO SEGURA VOCÊ!", int(56 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="EQUILIBRA!", titulo_y=400, desenho=g_teste, fundo=(T1, T2),
         fala="Fica num pé só, perto de uma parede. Agora fecha os olhos!"),
    dict(tipo="fato", titulo="BALANÇOU?", desenho=c_balanca, fundo=((250, 190, 90), (190, 80, 40)),
         fala="Três, dois, um... balançou todo, né?"),
    dict(tipo="fato", titulo="O PLACAR", desenho=c_placar, fundo=((110, 140, 250), (30, 30, 110)),
         fala="De olho aberto, adultos jovens aguentam uns quarenta segundos. Fechado, só uns nove! O olho segura você!"),
    dict(tipo="cta", titulo="EQUILIBRA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(T1, T2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Nem balançou? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "um_pe.mp4"))
