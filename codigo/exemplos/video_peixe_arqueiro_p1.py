"""Peixe-arqueiro, Parte 1 (BICHOS INSANOS #21). Formato v3 + ESTRATÉGIA DA SEMANA 30/11
(15–20 s, 1 fato + 1 virada, selo visual sem fala, 1 frase de opinião da MAIA). Convite sem a palavra proibida.
Fatos (Toxotes spp.; Notre Dame "Biomechanics in the wild" 2019; Psychology Today 2021; JSTOR Daily; Vailati et al.,
PLoS ONE 2012; Dill 1977): o peixe-arqueiro derruba insetos de folhas e galhos com um jato de água que chega a
cerca de 2 metros (alguns relatos falam em até 3 m); ele aperta a língua contra um sulco no céu da boca, formando
um tubo, e fecha as guelras de repente (como uma pistola d'água); mira de dentro d'água e compensa o desvio da luz
na superfície (refração). Os desenhos peixe/galho/inseto/selo/SERIE e as cores são importados pela P2."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "BICHOS INSANOS #21"
MANGUE1 = (40, 120, 110); MANGUE2 = (8, 30, 30)
AGUA = (40, 110, 160); AGUA2 = (20, 70, 120)
PRATA = (215, 225, 230); PRATA2 = (150, 165, 175); FAIXA = (35, 35, 45)
GALHO = (110, 75, 45); FOLHA = (80, 170, 80); JATO = (170, 230, 255)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def agua(d, y, T, x0=0, x1=1080, ate=1250):
    d.rectangle([x0, y, x1, ate], fill=AGUA2)
    pts = [(x, y + 8 * math.sin(x / 60 + T * 3)) for x in range(x0, x1 + 20, 20)]
    d.line(pts, fill=(200, 240, 255), width=6)


def galho(d, x0, x1, y):
    d.line([(x0, y), (x1, y + 30)], fill=GALHO, width=26)
    for i in range(4):
        x = x0 + (x1 - x0) * (0.15 + i * 0.25)
        yy = y + 30 * (x - x0) / max(1, x1 - x0)
        d.ellipse([x - 45, yy - 10, x + 45, yy + 40], fill=FOLHA, outline=O, width=3)


def inseto(d, x, y, s=1.0, T=0.0, caindo=False):
    if not caindo:
        a = math.sin(T * 25) * 8
        for k in (-1, 1):
            d.ellipse([x + k * 14 * s - 26 * s, y - 42 * s - a, x + k * 14 * s + 26 * s, y - 8 * s],
                      outline=(230, 245, 255), width=3)
    d.ellipse([x - 26 * s, y - 14 * s, x + 26 * s, y + 14 * s], fill=(60, 50, 35), outline=O, width=4)
    d.ellipse([x + 16 * s, y - 11 * s, x + 36 * s, y + 9 * s], fill=(60, 50, 35), outline=O, width=3)
    for k in (-1, 0, 1):
        d.line([(x + k * 12 * s, y + 10 * s), (x + k * 18 * s, y + 28 * s)], fill=O, width=3)


def peixe(d, cx, cy, s, T, ang=-0.35, boca_aberta=False, lado=1, olho_dir=None):
    """Peixe-arqueiro prateado com faixas pretas, inclinado (ang em rad, negativo = nariz pra cima).
    Devolve a posição da boca."""
    L = lado
    ca, sa = math.cos(ang), math.sin(ang)

    def P(x, y):
        x = x * L
        return (cx + (x * ca - y * sa) * s, cy + (x * sa + y * ca) * s)

    # rabo
    d.polygon([P(-150, 0), P(-230, -70), P(-215, 0), P(-230, 70)], fill=PRATA2, outline=O)
    # nadadeiras
    d.polygon([P(-30, -70), P(-110, -120), P(-120, -55)], fill=PRATA2, outline=O)
    d.polygon([P(-20, 70), P(-100, 115), P(-115, 50)], fill=PRATA2, outline=O)
    # corpo
    corpo = [P(150 * math.cos(a), 78 * math.sin(a)) for a in [i * math.pi / 18 for i in range(36)]]
    d.polygon(corpo, fill=PRATA, outline=O)
    d.line(corpo + [corpo[0]], fill=O, width=max(3, int(6 * s)))
    # faixas pretas
    for fx in (-90, -30, 30):
        d.line([P(fx, -70), P(fx + 8, -30)], fill=FAIXA, width=max(4, int(22 * s)))
    # olho grande
    ex, ey = P(95, -20)
    r = 24 * s
    d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(255, 255, 255), outline=O, width=4)
    od = olho_dir if olho_dir is not None else (ang * L, )
    px = ex + 9 * s * L * ca
    py = ey - 9 * s
    d.ellipse([px - 11 * s, py - 11 * s, px + 11 * s, py + 11 * s], fill=O)
    # boca
    bx, by = P(150, -8)
    if boca_aberta:
        d.ellipse([bx - 12 * s, by - 10 * s, bx + 12 * s, by + 10 * s], fill=(60, 20, 30), outline=O, width=3)
    else:
        d.line([P(120, -2), P(150, -8)], fill=O, width=max(2, int(5 * s)))
    return bx, by


def jato(d, x0, y0, x1, y1, f, larg=12):
    """Jato de água da boca (x0,y0) até (x1,y1); f 0..1 = quanto já percorreu. Termina numa gota maior."""
    n = 14
    pts = []
    for i in range(n + 1):
        u = f * i / n
        x = x0 + (x1 - x0) * u
        y = y0 + (y1 - y0) * u - 60 * math.sin(math.pi * u)
        pts.append((x, y))
    if len(pts) > 1:
        d.line(pts, fill=JATO, width=larg)
        gx, gy = pts[-1]
        d.ellipse([gx - larg * 1.8, gy - larg * 1.8, gx + larg * 1.8, gy + larg * 1.8], fill=JATO, outline=O, width=3)
    return pts[-1]


def ciclo(T, vel=0.6):
    """0..1 dentro do ciclo do tiro: 0–0.45 mira, 0.45–0.6 jato, 0.6–1 inseto cai."""
    return (T * vel) % 1


def cena_tiro(d, T, label_t=None, s_peixe=1.15):
    galho(d, 520, 1060, 640)
    agua(d, 960, T)
    f = ciclo(T)
    bx, by = peixe(d, 270, 1070, s_peixe, T, ang=-0.55, boca_aberta=0.4 < f < 0.65)
    alvo = (800, 640)
    if f < 0.45:
        inseto(d, alvo[0], alvo[1] - 20, 1.2, T)
    elif f < 0.6:
        jato(d, bx, by, alvo[0], alvo[1], (f - 0.45) / 0.15)
        inseto(d, alvo[0], alvo[1] - 20, 1.2, T)
    else:
        g = (f - 0.6) / 0.4
        jato(d, bx, by, alvo[0], alvo[1], 1.0, larg=max(2, int(12 * (1 - g))))
        iy = alvo[1] - 20 + ease(g) * 330
        inseto(d, alvo[0] + g * 40, iy, 1.2, T, caindo=True)
        if g < 0.4:
            brilhos(d, alvo[0], alvo[1] - 20, 70, T, n=8, cor=JATO)
            rotulo(d, alvo[0] + 120, alvo[1] - 110, "SPLASH!", 52, (255, 255, 255))


def g_tiro(d, img, t, T, label=True):
    etiqueta(d)
    cena_tiro(d, T)
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            # régua de altura
            d.line([(1000, 680), (1000, 950)], fill=AMARELO, width=6)
            for y in (680, 950):
                d.line([(980, y), (1020, y)], fill=AMARELO, width=6)
            rotulo(d, 600, 1205, "TIRO A ATÉ 2 METROS", int(56 * k) + 1, AMARELO)


def c_pistola(d, img, t, T):
    selo(d)
    # close da boca: língua contra o sulco do céu da boca = cano de pistola
    cx, cy = 470, 860
    d.ellipse([cx - 330, cy - 230, cx + 250, cy + 230], fill=PRATA, outline=O, width=8)
    d.line([(cx - 120, cy - 220), (cx - 100, cy + 220)], fill=FAIXA, width=40)
    d.arc([cx - 60, cy - 170, cx + 60, cy + 170], 120, 240, fill=O, width=6)  # guelra
    d.ellipse([cx + 40, cy - 190, cx + 150, cy - 80], fill=(255, 255, 255), outline=O, width=6)
    d.ellipse([cx + 95 - 26, cy - 150, cx + 95 + 26, cy - 98], fill=O)
    # céu da boca e língua
    d.polygon([(cx + 40, cy - 70), (cx + 330, cy - 40), (cx + 330, cy + 40), (cx + 40, cy + 70)],
              fill=(120, 40, 50), outline=O)
    d.line([(cx + 60, cy - 10), (cx + 330, cy - 10)], fill=(90, 200, 255), width=18)  # o "cano"
    d.rounded_rectangle([cx + 40, cy + 10, cx + 300, cy + 60], radius=25, fill=(235, 120, 140), outline=O, width=4)
    f = (T * 0.9) % 1
    if f > 0.4:
        g = (f - 0.4) / 0.6
        for i in range(5):
            x = cx + 340 + (g * 300 + i * 45) % 300
            d.ellipse([x - 14, cy - 24, x + 14, cy + 4], fill=JATO, outline=O, width=3)
    k = pop(min(1, max(0, t - 0.2) / 0.5))
    if k > 0.05:
        rotulo(d, cx + 200, cy + 150, "LÍNGUA", int(44 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1185, "PISTOLA D'ÁGUA NA BOCA", int(50 * k) + 1, AMARELO)


def c_refracao(d, img, t, T):
    agua(d, 900, T)
    galho(d, 560, 1060, 600)
    inseto(d, 800, 580, 1.1, T)
    bx, by = peixe(d, 330, 1080, 0.85, T, ang=-0.5)
    # onde o inseto "parece" estar visto de baixo (imagem deslocada) x onde está
    a = 0.5 + 0.5 * math.sin(T * 2)
    d.line([(bx, by), (860, 900), (900, 700)], fill=(255, 255, 255), width=4)
    inseto(d, 900, 690, 1.1, T, caindo=True)
    d.line([(bx, by), (800, 580)], fill=AMARELO, width=6)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 880, 760, "PARECE AQUI", int(36 * k) + 1, (255, 255, 255))
        rotulo(d, 760, 500, "ESTÁ AQUI", int(40 * k) + 1, AMARELO)
        rotulo(d, 540, 1185, "ELE CORRIGE O DESVIO DA LUZ", int(46 * k) + 1, (190, 255, 220))


def c_cta(d, img, t, T):
    g_tiro(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ATIRADOR!", titulo_y=400, desenho=g_tiro, fundo=(MANGUE1, MANGUE2),
         fala="Esse peixe derruba inseto com um tiro de água, a até dois metros!"),
    dict(tipo="fato", titulo="PEIXE-ARQUEIRO", desenho=c_pistola, fundo=((60, 90, 140), (12, 18, 34)),
         fala="É o peixe-arqueiro: a língua vira um cano e ele dispara feito pistola d'água."),
    dict(tipo="fato", titulo="A MIRA", desenho=c_refracao, fundo=((40, 100, 90), (8, 24, 22)),
         fala="E mira de dentro d'água, corrigindo o desvio da luz. Mira de sniper!"),
    dict(tipo="cta", titulo="ATIRADOR!", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520,
         desenho=c_cta, fundo=(MANGUE1, MANGUE2),
         fala="Segue a Maia: parte dois às seis, ainda mais louca! Porque esse peixe..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "peixe_arqueiro_p1.mp4"))
