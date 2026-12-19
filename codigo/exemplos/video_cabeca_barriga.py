"""Faz o teste: bate na cabeça com uma mão e gira a outra na barriga (CIÊNCIA BIZARRA #52).
Teste de CABEÇA + BARRIGA (duas mãos), contagem 3-2-1, sem risco.
Fatos: os movimentos de uma mão tendem a ser puxados pelos da outra; pelo menos em parte por interações entre os dois lados
do cérebro, pelas áreas motoras secundárias e o corpo caloso (The Physiological Society, Physiology News, "Bilateral
interactions between the upper limbs"); trocar as mãos deixa mais difícil (mesma fonte)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #52"
T1 = (255, 190, 60); T2 = (176, 70, 30)
PELE = (240, 190, 150); CAB = (190, 80, 40); CAM = (60, 110, 220); CAM2 = (245, 245, 255)
AZ = (90, 200, 255); RS = (255, 110, 170)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def giro(d, cx, cy, r, a0, cor, w=14, sent=1):
    """Seta circular girando."""
    pts = [(cx + math.cos(a0 + sent * k * .2) * r, cy + math.sin(a0 + sent * k * .2) * r) for k in range(24)]
    d.line(pts, fill=O, width=w + 10, joint="curve"); d.line(pts, fill=cor, width=w, joint="curve")
    a = a0 + sent * 4.6; x, y = pts[-1]; tx, ty = -math.sin(a) * sent, math.cos(a) * sent; nx, ny = math.cos(a), math.sin(a); L = w * 2.4
    d.polygon([(x + tx * L, y + ty * L), (x + nx * L * .8, y + ny * L * .8), (x - nx * L * .8, y - ny * L * .8)], fill=cor, outline=O)


def pessoa(d, cx, cy, s, T, erra=False):
    """De frente; (cx, cy) = centro do rosto. Braço da esquerda da tela bate na cabeça; o da direita gira na barriga.
    erra = a mão da cabeça também gira."""
    a = T * 5
    w = max(5, int(8 * s))
    membro(d, [(cx, cy + 90 * s), (cx, cy + 160 * s)], 70 * s, PELE)
    d.rounded_rectangle([cx - 150 * s, cy + 150 * s, cx + 150 * s, cy + 520 * s], radius=int(70 * s), fill=CAM, outline=O, width=w)
    for y in (235, 315, 395, 475): d.rectangle([cx - 146 * s, cy + y * s, cx + 146 * s, cy + (y + 30) * s], fill=CAM2)
    for sx in (-1, 1): el(d, cx + sx * 106 * s, cy + 8 * s, 24 * s, 32 * s, PELE, w)
    el(d, cx, cy - 34 * s, 124 * s, 116 * s, CAB, w)
    el(d, cx, cy + 4 * s, 108 * s, 112 * s, PELE, w)
    for x, r in ((-66, 40), (-20, 46), (32, 44), (74, 34)): el(d, cx + x * s, cy - 92 * s, r * s, r * .8 * s, CAB, 0)
    for sx in (-1, 1):
        ex, ey = cx + sx * 42 * s, cy + 2 * s
        if erra:
            el(d, ex, ey, 25 * s, 28 * s, (255, 255, 255), max(3, w - 3)); el(d, ex + math.cos(a) * 9 * s, ey + math.sin(a) * 10 * s, 9 * s, 10 * s, O, 0)
        elif T % 2.8 < .12: d.line([(ex - 18 * s, ey), (ex + 18 * s, ey)], fill=O, width=w)
        else: el(d, ex, ey, 20 * s, 24 * s, (255, 255, 255), max(3, w - 3)); el(d, ex + 3 * s, ey, 10 * s, 13 * s, O, 0)
        el(d, cx + sx * 70 * s, cy + 44 * s, 18 * s, 12 * s, (255, 150, 140), 0)
    if erra:
        pts = [(cx + (-34 + k * 8.5) * s, cy + (62 + 9 * math.sin(k * 1.6)) * s) for k in range(9)]; d.line(pts, fill=O, width=w, joint="curve")
    else: d.chord([cx - 32 * s, cy + 34 * s, cx + 32 * s, cy + 84 * s], 0, 180, fill=(170, 40, 60), outline=O, width=w)
    # mão da barriga
    mx, my = cx + (10 + 62 * math.cos(a)) * s, cy + (350 + 62 * math.sin(a)) * s
    membro(d, [(cx + 128 * s, cy + 200 * s), (cx + 232 * s, cy + 330 * s), (mx + 34 * s, my)], 56 * s, PELE)
    membro(d, [(cx + 126 * s, cy + 196 * s), (cx + 168 * s, cy + 250 * s)], 74 * s, CAM)
    el(d, mx, my, 46 * s, 38 * s, PELE, w)
    for k in (-1, 0, 1): d.line([(mx - 40 * s, my + k * 13 * s), (mx - 12 * s, my + k * 11 * s)], fill=O, width=max(3, w - 3))
    # mão da cabeça
    if erra: hx, hy = cx + (-20 + 62 * math.cos(a)) * s, cy + (-158 + 26 * math.sin(a)) * s
    else: hx, hy = cx - 24 * s, cy - (146 + 62 * abs(math.sin(T * 6))) * s
    membro(d, [(cx - 128 * s, cy + 200 * s), (cx - 258 * s, cy + 40 * s), (hx - 34 * s, hy)], 56 * s, PELE)
    membro(d, [(cx - 126 * s, cy + 196 * s), (cx - 186 * s, cy + 130 * s)], 74 * s, CAM)
    el(d, hx, hy, 50 * s, 32 * s, PELE, w)
    for k in (-1, 0, 1): d.line([(hx + 14 * s, hy + k * 10 * s), (hx + 44 * s, hy + k * 9 * s)], fill=O, width=max(3, w - 3))
    return (hx, hy), (cx + 10 * s, cy + 350 * s)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    h, b = pessoa(d, 540, 790, .96, T)
    giro(d, b[0], b[1], 122, T * 5, AMARELO, 13)
    y = 560 + 22 * math.sin(T * 12)
    if label:
        for x in (700,):
            d.polygon([(x - 22, y + 50), (x + 22, y + 50), (x, y + 92)], fill=AMARELO, outline=O); d.rectangle([x - 9, y, x + 9, y + 52], fill=AMARELO, outline=O)
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 860, 625, "BATE!", int(70 * k) + 1); rotulo(d, 890, 1170, "GIRA!", int(70 * k) + 1)


def c_travou(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    h, b = pessoa(d, 540, 770, .95, T, erra=True)
    giro(d, b[0], b[1], 120, T * 5, AMARELO, 13)
    giro(d, 520, 625, 112, T * 5, RS, 13)
    k = pop(min(1, max(0, t - 2.2) / .4))
    if k > .05: rotulo(d, 540, 1240, "AS DUAS GIRANDO!", int(62 * k) + 1, AMARELO)


def c_cerebro(d, img, t, T):
    selo(d)
    cx, cy = 540, 780
    for sx, cor, esc in ((-1, AZ, (40, 120, 190)), (1, RS, (180, 50, 110))):  # dois lados do cérebro, vistos de cima
        pts = []
        for k in range(41):
            a = -math.pi / 2 + math.pi * k / 40; r = 1 + .05 * math.sin(k * 1.5)
            pts.append((cx + sx * (14 + 205 * math.cos(a) * r), cy + 205 * math.sin(a) * r))
        d.polygon(pts, fill=cor); d.line(pts + pts[:2], fill=O, width=10, joint="curve")
        for j in range(4):
            y = cy - 130 + j * 82
            q = [(cx + sx * (46 + k * 12.5), y + 17 * math.sin(k * 1.25 + j)) for k in range(int(13 - abs(j - 1.5) * 2))]
            d.line(q, fill=esc, width=10, joint="curve")
    d.rounded_rectangle([cx - 60, cy - 32, cx + 60, cy + 32], radius=24, fill=(255, 240, 170), outline=O, width=8)
    if t > .9:
        for i in range(6):  # recados indo e vindo
            u = (T * 1.1 + i / 6) % 1; s = 1 if i % 2 else -1
            x = cx + s * (u * 2 - 1) * 150; y = cy + (14 if i % 2 else -14); el(d, x, y, 13, 13, AZ if s > 0 else RS, 4)
    # mãos e comandos
    for sx, cor in ((-1, AZ), (1, RS)):
        mx, my = cx + sx * 330, 1060
        pts = [(cx + sx * (150 + 180 * u), 945 + 60 * u ** 2) for u in [k / 8 for k in range(9)]]
        d.line(pts, fill=O, width=26, joint="curve"); d.line(pts, fill=cor, width=13, joint="curve")
        u = (T * 1.2) % 1; p = pts[int(u * 8)]; el(d, p[0], p[1], 15, 15, (255, 255, 255), 4)
        membro(d, [(mx, my + 20), (mx, my + 90)], 62, PELE); el(d, mx, my + 14, 60, 46, PELE, 8)
        for k in (-36, -12, 12, 36): membro(d, [(mx + k, my - 12), (mx + k * 1.15, my - 44)], 19, PELE)
    if t > 2.0:
        giro(d, cx + 330, 1060, 98, T * 5, AMARELO, 11); giro(d, cx - 330, 1060, 98, T * 5, AMARELO, 11)
    k = pop(min(1, max(0, t - 2.3) / .4))
    if k > .05: rotulo(d, 540, 1050, "UMA MÃO", int(50 * k) + 1); rotulo(d, 540, 1110, "PUXA A OUTRA", int(50 * k) + 1)
    k = pop(min(1, max(0, t - 4.3) / .4))
    if k > .05: rotulo(d, 540, 1238, "FOFOCA CEREBRAL!", int(60 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="BATE E GIRA", titulo_y=400, desenho=g_teste, fundo=(T1, T2),
         fala="Bate na cabeça com uma mão e gira a outra na barriga! Agora!"),
    dict(tipo="fato", titulo="TRAVOU?", desenho=c_travou, fundo=((90, 200, 170), (20, 80, 110)),
         fala="Três, dois, um... aposto que a mão da cabeça começou a girar também!"),
    dict(tipo="fato", titulo="O MOTIVO", desenho=c_cerebro, fundo=((90, 80, 190), (26, 18, 80)),
         fala="Os dois lados do cérebro vivem conversando, e o comando de uma mão puxa a outra! Fofoca cerebral!"),
    dict(tipo="cta", titulo="BATE E GIRA", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(T1, T2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Conseguiu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "cabeca_barriga.mp4"))
