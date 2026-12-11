"""Flamingo, Parte 1 (BICHOS INSANOS #26). Formato v3 + ESTRATÉGIA DA SEMANA 07/12 (15–20 s, 1º quadro legível com
objeto concreto — o flamingo rosa numa perna só ao lado do filhote cinza —, selo visual sem fala, opinião da MAIA).
Convite sem a palavra proibida.
Fatos (Smithsonian's National Zoo "Why Are Flamingos Pink? And Other Flamingo Facts"; San Diego Zoo Wildlife Alliance
"Flamingo"; Discover Wildlife "Why are flamingos pink?"; Los Angeles Zoo "Flamingos"): o filhote nasce cinza/esbranquiçado;
o rosa vem de pigmentos (carotenoides) das algas e dos camarõezinhos/crustáceos que o flamingo come; sem esses pigmentos
na dieta a cor desbota, por isso nos zoológicos a ração recebe pigmento (carotenoide) para manter o rosa.
Os desenhos flamingo/filhote/lago/selo/SERIE e as cores são importados pela P2."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, sol, O
import idioma

SERIE = "BICHOS INSANOS #26"
ROSA = (245, 120, 160); ROSA2 = (220, 80, 125); PERNA = (235, 110, 140)
CINZA = (175, 175, 180); CINZA2 = (135, 135, 142)
AGUA = (70, 160, 200); AGUA2 = (40, 120, 170)
TURQ1 = (80, 190, 200); TURQ2 = (10, 50, 60)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def lago(d, y=1110):
    d.rectangle([0, y, 1080, 1300], fill=AGUA, outline=O, width=6)
    for i in range(6):
        x = 60 + i * 180
        d.arc([x, y + 30 + (i % 2) * 40, x + 110, y + 60 + (i % 2) * 40], 200, 340, fill=(200, 235, 250), width=5)


def flamingo(d, cx, cy, s, T, lado=1, cor=ROSA, cor2=ROSA2, perna_up=True, cabeca_baixo=False, boca=0.0):
    """Flamingo de perfil. (cx, cy) = centro do corpo; lado 1 = cabeça à direita. Retorna (x, y) da ponta do bico."""
    w = max(3, int(7 * s))
    L = lado
    pc = PERNA if cor == ROSA else (cor[0] - 10, cor[1] - 10, cor[2] - 10)
    # pernas
    hip = (cx, cy + 60 * s)
    pe = cy + 430 * s
    d.line([hip, (cx + 8 * s * L, pe)], fill=O, width=int(22 * s))
    d.line([hip, (cx + 8 * s * L, pe)], fill=pc, width=int(12 * s))
    d.line([(cx + 8 * s * L, pe), (cx + 60 * s * L, pe + 4 * s)], fill=O, width=int(16 * s))
    if perna_up:
        knee = (cx - 40 * s * L, cy + 230 * s)
        d.line([hip, knee, (cx + 20 * s * L, cy + 170 * s)], fill=O, width=int(22 * s), joint="curve")
        d.line([hip, knee, (cx + 20 * s * L, cy + 170 * s)], fill=pc, width=int(12 * s), joint="curve")
    else:
        d.line([hip, (cx - 30 * s * L, pe)], fill=O, width=int(22 * s))
        d.line([hip, (cx - 30 * s * L, pe)], fill=pc, width=int(12 * s))
    # cauda + corpo
    d.polygon([(cx - 120 * s * L, cy - 20 * s), (cx - 200 * s * L, cy + 10 * s), (cx - 110 * s * L, cy + 50 * s)], fill=cor2, outline=O)
    d.ellipse([cx - 150 * s, cy - 80 * s, cx + 150 * s, cy + 85 * s], fill=cor, outline=O, width=w)
    d.chord([cx - 110 * s, cy - 60 * s, cx + 90 * s, cy + 60 * s], 200, 330, fill=cor2)
    # pescoço em S
    b = cx + 110 * s * L, cy - 30 * s
    if cabeca_baixo:
        pts = [b, (cx + 190 * s * L, cy - 100 * s), (cx + 240 * s * L, cy - 20 * s), (cx + 250 * s * L, cy + 140 * s)]
        hx, hy = cx + 250 * s * L, cy + 170 * s
    else:
        pts = [b, (cx + 190 * s * L, cy - 120 * s), (cx + 120 * s * L, cy - 230 * s), (cx + 150 * s * L, cy - 330 * s)]
        hx, hy = cx + 175 * s * L, cy - 350 * s
    d.line(pts, fill=O, width=int(46 * s), joint="curve")
    d.line(pts, fill=cor, width=int(32 * s), joint="curve")
    # cabeça
    r = 42 * s
    d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=cor, outline=O, width=w)
    # olho
    ex, ey = hx + 8 * s * L, hy - 10 * s
    d.ellipse([ex - 9 * s, ey - 9 * s, ex + 9 * s, ey + 9 * s], fill=(255, 230, 80), outline=O, width=max(2, int(3 * s)))
    d.ellipse([ex - 4 * s, ey - 4 * s, ex + 4 * s, ey + 4 * s], fill=O)
    # bico dobrado (claro com ponta preta)
    if cabeca_baixo:
        p1 = (hx + 30 * s * L, hy + 30 * s); p2 = (hx + 20 * s * L, hy + 95 * s); p3 = (hx - 15 * s * L, hy + 120 * s)
    else:
        p1 = (hx + 45 * s * L, hy + 5 * s); p2 = (hx + 95 * s * L, hy + 25 * s); p3 = (hx + 100 * s * L, hy + 75 * s)
    d.line([p1, p2], fill=O, width=int(34 * s))
    d.line([p1, p2], fill=(250, 240, 225), width=int(22 * s))
    d.line([p2, p3], fill=O, width=int(26 * s))
    d.line([p2, p3], fill=(30, 25, 25), width=int(16 * s))
    if boca > 0.05:
        bx, by = p3
        for i in range(3):
            yy = by + 20 * s + i * 34 * s - (T * 60 % 34) * s
            d.ellipse([bx - 12 * s, yy - 12 * s, bx + 12 * s, yy + 12 * s], fill=(230, 40, 50), outline=O, width=2)
    return p3


def filhote(d, cx, cy, s, T, lado=1):
    """Filhote cinza e fofo, bico reto; lado 1 = olhando para a direita."""
    L = lado
    w = max(3, int(6 * s))
    for k in (-1, 1):
        d.line([(cx + k * 25 * s, cy + 60 * s), (cx + k * 30 * s, cy + 150 * s)], fill=O, width=int(16 * s))
        d.line([(cx + k * 25 * s, cy + 60 * s), (cx + k * 30 * s, cy + 150 * s)], fill=(110, 110, 115), width=int(8 * s))
    bob = 4 * s * math.sin(T * 5)
    d.ellipse([cx - 80 * s, cy - 60 * s + bob, cx + 80 * s, cy + 80 * s + bob], fill=CINZA, outline=O, width=w)
    for i in range(5):
        a = i * 1.2
        d.arc([cx - 60 * s + i * 20 * s, cy - 20 * s + bob, cx - 20 * s + i * 20 * s, cy + 20 * s + bob], 200, 340, fill=CINZA2, width=4)
    hx, hy = cx + 60 * s * L, cy - 80 * s + bob
    d.ellipse([hx - 45 * s, hy - 45 * s, hx + 45 * s, hy + 45 * s], fill=CINZA, outline=O, width=w)
    ex = hx + 13 * s * L
    d.ellipse([ex - 8 * s, hy - 15 * s, ex + 8 * s, hy + 1 * s], fill=O)
    d.polygon([(hx + 38 * s * L, hy - 5 * s), (hx + 85 * s * L, hy + 8 * s), (hx + 38 * s * L, hy + 18 * s)], fill=(60, 55, 55), outline=O)


def g_cinza(d, img, t, T, label=True):
    etiqueta(d)
    sol(d, 920, 620, 55, T, rosto=False)
    lago(d)
    flamingo(d, 360, 885, 0.75, T)
    filhote(d, 780, 990, 0.95, T)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 780, 790, "NASCE CINZA", int(48 * k) + 1, (230, 230, 235))
            rotulo(d, 540, 1235, "O ROSA VEM DEPOIS", int(54 * k) + 1, AMARELO)


def camarao(d, x, y, s, T):
    d.arc([x - 40 * s, y - 30 * s, x + 40 * s, y + 40 * s], 180, 360, fill=O, width=int(26 * s))
    d.arc([x - 40 * s, y - 30 * s, x + 40 * s, y + 40 * s], 180, 360, fill=(250, 120, 80), width=int(16 * s))
    d.ellipse([x + 30 * s, y - 2 * s, x + 44 * s, y + 12 * s], fill=O)
    d.line([(x + 36 * s, y), (x + 70 * s, y - 30 * s)], fill=O, width=3)


def c_comida(d, img, t, T):
    selo(d)
    # tigela de alga + camarõezinhos → flamingo
    g = ease(min(1, max(0, t - 0.2) / 0.8))
    d.ellipse([90, 820, 470, 900], fill=(60, 140, 70), outline=O, width=6)
    d.chord([90, 760, 470, 1000], 0, 180, fill=(150, 100, 70), outline=O, width=6)
    for i in range(5):
        camarao(d, 150 + i * 70, 840 - (i % 2) * 20, 0.9, T)
    for i in range(4):
        x = 140 + i * 90
        d.line([(x, 830), (x + 10, 780 - (i % 2) * 20)], fill=(60, 170, 80), width=10)
    rotulo(d, 290, 1060, "ALGAS + CAMARÕEZINHOS", 34, (170, 240, 140))
    seta(d, 480, 760, 560 + 40 * g, 700)
    flamingo(d, 800, 800, 0.7, T, lado=-1, cor=ROSA if g > 0.5 else CINZA, cor2=ROSA2 if g > 0.5 else CINZA2, perna_up=False)
    k = pop(min(1, max(0, t - 1.4) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1150, "PIGMENTO DA COMIDA", int(60 * k) + 1, (255, 170, 200))
        rotulo(d, 540, 1235, "VIRA PENA ROSA", int(48 * k) + 1, AMARELO)


def c_desbota(d, img, t, T):
    selo(d)
    g = ease(min(1, max(0, t - 0.3) / 1.0))
    # dois flamingos: com pigmento (rosa) x sem (desbotado)
    pal = tuple(int(ROSA[i] + (235 - ROSA[i]) * g) for i in range(3))
    pal2 = tuple(int(ROSA2[i] + (215 - ROSA2[i]) * g) for i in range(3))
    flamingo(d, 300, 790, 0.62, T, cor=ROSA, cor2=ROSA2, perna_up=False)
    flamingo(d, 750, 790, 0.62, T, lado=-1, cor=pal, cor2=pal2, perna_up=False)
    rotulo(d, 300, 1095, "COM PIGMENTO", 40, (255, 170, 200))
    rotulo(d, 750, 1095, "SEM PIGMENTO", 40, (235, 235, 235))
    k = pop(min(1, max(0, t - 1.5) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1170, "NO ZOO: RAÇÃO COM PIGMENTO", int(46 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1240, "VOCÊ É O QUE COME!", int(50 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_cinza(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ERA CINZA!", titulo_y=400, desenho=g_cinza, fundo=(TURQ1, TURQ2),
         fala="Esse pássaro nasce cinza, e só fica rosa por causa da comida!"),
    dict(tipo="fato", titulo="FLAMINGO", desenho=c_comida, fundo=((120, 90, 170), (26, 14, 50)),
         fala="É o flamingo! O rosa vem das algas e camarõezinhos que ele come."),
    dict(tipo="fato", titulo="DESBOTA!", desenho=c_desbota, fundo=((225, 150, 60), (60, 26, 6)),
         fala="Sem esse pigmento, ele desbota! No zoológico, a ração vem com pigmento. Você é o que come!"),
    dict(tipo="cta", titulo="ERA CINZA!", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520,
         desenho=c_cta, fundo=(TURQ1, TURQ2),
         fala="Segue a Maia: parte dois às seis, ainda mais louca! Porque esse pássaro..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "flamingo_p1.mp4"))
