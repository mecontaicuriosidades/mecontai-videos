"""VÍDEO LONGO (16:9): 10 coisas que seu corpo NÃO consegue fazer (Ciência Bizarra — "Faz o teste").
Parte dos Shorts "Faz o teste" de 14–18/12 (o "engole e respira" foi o recordista do canal), com roteiro NOVO e
1 fato novo por item (desenho novo "n_*" para cada um). Nenhum teste repete o vídeo longo de 13/12.
Voz: Kokoro pf_dora (MAIA_VOZ="kokoro:pf_dora@pt-br").
Fatos novos (fontes):
 - mamãe/lábios: Blasi et al., Science 2019 (AIP Inside Science) — línguas de caçadores-coletores têm ~27% dos sons F/V das de
   povos agricultores; comida mole manteve os dentes de cima à frente dos de baixo.
 - pulso: tenodese (Wikipedia "Tenodesis grasp") — pulso pra trás fecha os dedos sozinho; usado por pessoas com tetraplegia
   nível C6. Pulso mais forte a ~35° pra trás: O'Driscoll et al., J Hand Surg 1992.
 - nota: World Athletics — reação abaixo de 0,1 s = largada queimada (Wikipedia "False start").
 - um olho: Universidade de Newcastle, 2016 — louva-a-deus com óculos 3D colados com cera de abelha.
 - dois toques: braile, 2,5 mm entre pontos da mesma letra (Typotheque / BANA 2,3–2,5 mm).
 - dedo do pé: UCL, Cell Reports 2019 — 2 artistas que pintam com os pés têm mapa dos dedos do pé no cérebro. 26 ossos por pé.
 - bolinhas: Geier et al. (M. Bach, "Hermann Grid, curved") — com ruas onduladas a ilusão some. Grade de Hermann: 1870.
 - espelho: atraso da câmera frontal deixa ver o olho mexendo (S. Carr, 2013); ~3 sacadas/s (Frontiers for Young Minds
   2018), mais de 100 mil por dia (NPR 2011).
 - cadeira: um dedo na testa (Cobb & Darling, "Bet You Can"; Univ. of Iowa demos); 60 levantadas/dia (Dall & Kerr 2010).
 - engolir: Darwin, Origem das Espécies (1859); engolir não depende da gravidade e usa 30+ músculos (Binghamton Univ.).
Uso: python3 video_longo_corpo_nao_consegue.py saida.mp4 | folha: ... --folha f.jpg [inicio]
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from motor_longo import render_longo, folha
from motor import fnt, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_braco_sobe import membro
import video_fala_mamae as fm, video_pulso_dobrado as pd, video_nota_cai as nc, video_um_olho as uo
import video_dois_toques as dt, video_dedo_pe as dp, video_grade_cintilante as gc, video_espelho_olhos as eo
import video_cadeira as cd, video_engolir as en

R = (455, 1290)  # corta a etiqueta da série e o selo "SEGUE A MAIA +" dos Shorts
BRANCO = (255, 255, 255)
VERDE = (150, 255, 170)
ROSA = (255, 150, 150)
PELE = (240, 195, 160)
PELE2 = (205, 150, 115)


def k_(t, ini=0.3):
    return pop(min(1, max(0, t - ini) / 0.5))


def rot(d, x, y, s, tam, cor, t, ini=0.3, **kw):
    k = k_(t, ini)
    if k > 0.05: rotulo(d, x, y, s, int(tam * k) + 1, cor, **kw)


def sem_label(f, **kw):
    return lambda d, img, t, T: f(d, img, t, T, label=False, **kw)


# ---------------- desenhos novos (verticais, área útil y 470–1280) ----------------
def n_mordida(d, img, t, T):
    """Dentes de perfil: mordida antiga (ponta com ponta) x mordida de hoje (cima na frente) = F e V."""
    for cx, hoje in ((285, False), (795, True)):
        d.rounded_rectangle([cx - 225, 590, cx + 225, 1130], 40, fill=(250, 190, 180) if hoje else (200, 170, 190), outline=O, width=8)
        ab = 10 + 10 * math.sin(T * 4)
        # gengivas e dentes: cima e baixo
        dx = 62 if hoje else 0
        d.rounded_rectangle([cx - 160, 620, cx + 60 + dx, 740], 40, fill=(225, 90, 110), outline=O, width=7)
        d.rounded_rectangle([cx - 160, 980, cx + 60, 1100], 40, fill=(225, 90, 110), outline=O, width=7)
        base_cima = 875 if hoje else 850 - ab
        d.rounded_rectangle([cx - 30 + dx, 715, cx + 50 + dx, base_cima], 18, fill=BRANCO, outline=O, width=7)
        d.rounded_rectangle([cx - 30, 862 + ab * (0 if hoje else 1), cx + 48, 1005], 18, fill=BRANCO, outline=O, width=7)
    for i in range(3):  # sopro do F
        u = (T * 0.9 + i / 3) % 1
        d.line([(915 + u * 60, 880 + i * 26), (950 + u * 60, 880 + i * 26)], fill=CIANO, width=10)
    rotulo(d, 285, 545, "ANTES", 56, BRANCO)
    rotulo(d, 795, 545, "HOJE", 56, AMARELO)
    rot(d, 285, 1185, "PONTA COM PONTA", 42, ROSA, t, 0.6)
    rot(d, 795, 1185, "SAI O F E O V", 48, VERDE, t, 1.2)


def n_tenodese(d, img, t, T):
    """Dobrou o pulso pra trás, os dedos fecham sozinhos; pra baixo, abrem."""
    u = .5 - .5 * math.cos(T * 1.8)
    pd.mao(d, -30, 470, 900, 1.25, 62 - 112 * u, .04 + .80 * u)
    if u > .5:
        rotulo(d, 720, 1130, "FECHA SOZINHA", 56, VERDE)
    else:
        rotulo(d, 270, 1130, "ABRE SOZINHA", 56, AMARELO)
    rot(d, 540, 540, "PULSO PRA TRÁS = MÃO FECHA", 50, BRANCO, t)


def n_largada(d, img, t, T):
    """Velocista no bloco de largada e o cronômetro de 0,1 s."""
    d.rectangle([0, 1120, 1080, 1290], fill=(200, 90, 60))
    for y in (1150, 1235):
        d.line([(0, y), (1080, y)], fill=BRANCO, width=7)
    v = 5 * math.sin(T * 20)
    # blocos
    d.polygon([(95, 1120), (175, 1120), (175, 1030)], fill=(90, 90, 110), outline=O)
    d.polygon([(255, 1120), (335, 1120), (335, 1040)], fill=(90, 90, 110), outline=O)
    q = (350, 850 + v)
    membro(d, [q, (300, 985), (165, 1060)], 58, PELE2)
    membro(d, [q, (455, 975), (325, 1065)], 62, PELE)
    membro(d, [(350, 850 + v), (560, 880 + v)], 100, (60, 130, 230))
    membro(d, [(570, 890 + v), (600, 1000), (610, 1095)], 40, PELE)
    membro(d, [(570, 885 + v), (645, 860 + v)], 44, PELE)
    d.ellipse([610, 780 + v, 740, 920 + v], fill=PELE, outline=O, width=7)
    d.chord([606, 772 + v, 738, 900 + v], 170, 340, fill=(50, 35, 35), outline=O, width=6)
    d.ellipse([705, 838 + v, 722, 862 + v], fill=O)
    # cronômetro
    cx, cy = 865, 720
    d.rectangle([cx - 22, cy - 178, cx + 22, cy - 130], fill=(180, 185, 200), outline=O, width=6)
    d.ellipse([cx - 145, cy - 145, cx + 145, cy + 145], fill=BRANCO, outline=O, width=12)
    a = T * 5
    d.line([(cx, cy), (cx + math.sin(a) * 105, cy - math.cos(a) * 105)], fill=(230, 50, 60), width=10)
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=O)
    rot(d, 400, 545, "RÁPIDO DEMAIS?", 58, AMARELO, t)
    rot(d, 400, 620, "QUEIMOU A LARGADA!", 46, ROSA, t, 1.0)


def n_louva(d, img, t, T):
    """Louva-a-deus de óculos 3D atacando um inseto que 'sai' da tela."""
    V1, V2 = (120, 205, 90), (80, 160, 60)
    bote = max(0, math.sin(T * 2.2)) ** 4
    # tela com o bichinho virtual
    d.rounded_rectangle([700, 600, 1030, 960], 24, fill=(200, 230, 250), outline=O, width=12)
    bx, by = 800 - 60 * math.sin(T * 1.1), 780 + 40 * math.sin(T * 3)
    for sx in (-1, 1):
        d.ellipse([bx + sx * 34 - 30, by - 62, bx + sx * 34 + 30, by - 8], fill=(230, 240, 255), outline=O, width=4)
    d.ellipse([bx - 42, by - 28, bx + 42, by + 28], fill=(60, 60, 80), outline=O, width=5)
    # corpo
    membro(d, [(110, 1110), (270, 1010), (400, 830)], 84, V2)
    for x0, x1 in ((190, 120), (260, 300), (310, 420)):
        membro(d, [(x0, 1060), ((x0 + x1) / 2, 1100), (x1, 1200)], 20, V2)
    # pernas da frente (bote)
    ex = 560 + 150 * bote
    membro(d, [(400, 860), (500, 960 - 60 * bote), (ex, 850 - 20 * bote)], 34, V1)
    membro(d, [(410, 840), (520, 910 - 60 * bote), (ex + 25, 800 - 10 * bote)], 34, V1)
    # cabeça triangular
    d.polygon([(330, 660), (540, 660), (440, 820)], fill=V1, outline=O)
    d.line([(330, 660), (540, 660), (440, 820), (330, 660)], fill=O, width=8)
    for sx in (-1, 1):
        d.line([(435 + sx * 25, 660), (435 + sx * 95, 560 + 10 * math.sin(T * 4 + sx))], fill=O, width=7)
    # óculos 3D
    d.ellipse([290, 620, 420, 740], fill=(70, 120, 250), outline=O, width=10)
    d.ellipse([450, 620, 580, 740], fill=(70, 210, 120), outline=O, width=10)
    d.line([(415, 675), (455, 675)], fill=O, width=12)
    rot(d, 540, 520, "LOUVA-A-DEUS DE ÓCULOS 3D", 50, AMARELO, t)
    rot(d, 640, 1240, "E ELE ATACA A TELA!", 54, VERDE, t, 1.4)


def n_braile(d, img, t, T):
    """Dedo lendo braile: pontos a 2,5 mm."""
    d.rounded_rectangle([60, 600, 1020, 1120], 30, fill=(250, 244, 228), outline=O, width=8)
    letras = [[0, 2, 3], [0], [1, 3], [0]]
    for li, ps in enumerate(letras):
        x0 = 150 + li * 225
        for j in range(6):
            x, y = x0 + (j // 3) * 85, 690 + (j % 3) * 85
            if j in ps:
                d.ellipse([x - 27, y - 22, x + 27, y + 32], fill=(190, 175, 150))
                d.ellipse([x - 26, y - 28, x + 26, y + 24], fill=(255, 190, 70), outline=O, width=6)
            else:
                d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(220, 210, 190))
    # dedo passando por cima, vindo de baixo
    fx = 190 + (0.5 - 0.5 * math.cos(T * 0.9)) * 680
    membro(d, [(fx + 90, 1330), (fx + 10, 985)], 108, PELE)
    d.ellipse([fx - 26, 950, fx + 40, 1030], fill=(255, 225, 210), outline=O, width=5)
    # medida
    d.line([(150, 655), (235, 655)], fill=O, width=8)
    for x in (150, 235): d.line([(x, 640), (x, 672)], fill=O, width=8)
    rot(d, 270, 560, "2,5 MILÍMETROS", 48, AMARELO, t)
    rot(d, 800, 560, "BRAILE", 60, CIANO, t, 0.8)


def n_pinta(d, img, t, T):
    """Pé segurando pincel entre os dedos, pintando um quadro."""
    d.rounded_rectangle([90, 590, 700, 960], 14, fill=(252, 250, 240), outline=(150, 95, 50), width=18)
    d.rectangle([110, 830, 680, 942], fill=(110, 190, 110))
    d.ellipse([160, 640, 260, 740], fill=(255, 200, 60), outline=O, width=5)
    u = .5 - .5 * math.cos(T * 1.6)
    # flor sendo pintada
    d.line([(440, 900), (440, 770)], fill=(50, 130, 70), width=12)
    for i in range(6):
        a = i * math.pi / 3
        d.ellipse([440 + math.cos(a) * 42 - 26, 740 + math.sin(a) * 42 - 26, 440 + math.cos(a) * 42 + 26, 740 + math.sin(a) * 42 + 26], fill=(240, 90, 140), outline=O, width=4)
    d.ellipse([418, 718, 462, 762], fill=(255, 220, 80), outline=O, width=4)
    ox, oy = 30 * u, 24 * math.sin(T * 3)
    tip = (520 + ox, 800 + oy)
    # pincel
    fim = (850 + ox, 1010 + oy)
    d.line([tip, fim], fill=O, width=28); d.line([tip, fim], fill=(210, 150, 80), width=17)
    d.ellipse([tip[0] - 26, tip[1] - 22, tip[0] + 22, tip[1] + 18], fill=(240, 90, 140), outline=O, width=5)
    dp.pe(d, 830 + ox, 1130 + oy, 0.72, T=T)
    rot(d, 540, 525, "PINTURA COM OS PÉS", 58, AMARELO, t)
    rot(d, 330, 1060, "O CÉREBRO CRIOU", 46, BRANCO, t, 1.0)
    rot(d, 330, 1120, "O MAPA DOS DEDOS!", 46, VERDE, t, 1.3)


def n_curva(d, img, t, T):
    """Mesma grade, com ruas onduladas: a ilusão some."""
    x0, y0, tam, n = 230, 560, 620, 5
    passo = tam / n; larg = passo * .16; amp = 15
    d.rectangle([x0 - 8, y0 - 8, x0 + tam + 8, y0 + tam + 8], fill=(0, 0, 0), outline=O, width=6)
    f = lambda s: amp * math.sin(2 * math.pi * s / passo)
    for i in range(1, n):
        p = i * passo
        for hor in (0, 1):
            pts = []
            for k in range(125):
                s = tam * k / 124
                pts.append((x0 + s, y0 + p + f(s)) if hor else (x0 + p + f(s), y0 + s))
            for a, b in pts: d.ellipse([a - larg / 2, b - larg / 2, a + larg / 2, b + larg / 2], fill=gc.CINZA)
    r = larg * .72
    for i in range(1, n):
        for j in range(1, n):
            x, y = x0 + i * passo, y0 + j * passo
            d.ellipse([x - r, y - r, x + r, y + r], fill=BRANCO)
    rot(d, 540, 510, "RUAS TORTAS", 54, AMARELO, t)
    rot(d, 540, 1240, "CADÊ AS BOLINHAS PRETAS?", 48, VERDE, t, 1.2)


def n_celular(d, img, t, T):
    """Câmera de selfie: o atraso deixa ver o olho pulando."""
    d.rounded_rectangle([330, 480, 750, 1190], 60, fill=(35, 35, 48), outline=O, width=10)
    d.rounded_rectangle([355, 540, 725, 1130], 24, fill=(190, 225, 245), outline=O, width=5)
    d.ellipse([528, 500, 552, 524], fill=(90, 150, 230), outline=BRANCO, width=3)
    eo.rosto(d, 540, 830, 0.78, olhar=math.sin(T * 2.6))
    seta(d, 470, 1060, 610, 1060, (230, 50, 60), 10)
    rot(d, 165, 640, "CÂMERA", 46, AMARELO, t); rot(d, 165, 695, "DA FRENTE", 42, AMARELO, t)
    rot(d, 905, 800, "ATRASO", 52, CIANO, t, 1.0); rot(d, 905, 860, "MINÚSCULO", 42, CIANO, t, 1.0)
    rot(d, 540, 1240, "AGORA VOCÊ VÊ!", 56, VERDE, t, 1.8)


def n_testa(d, img, t, T):
    """Um dedo na testa segura a pessoa na cadeira."""
    cd.piso(d, 1170, (70, 50, 100))
    cd.pessoa(d, 400, 950, 0.95, T, forca=1.0)
    # testa da pessoa: perto de (470, 655); mão que segura vem da direita
    yy = 651
    membro(d, [(1120, yy + 30), (800, yy + 12)], 92, (90, 170, 240))
    membro(d, [(790, yy + 10), (700, yy + 10)], 96, PELE2)
    membro(d, [(690, yy - 6), (486, yy - 6)], 34, PELE2)
    for j in range(3):
        d.arc([650, yy + 4 + j * 18, 720, yy + 32 + j * 18], 60, 260, fill=O, width=5)
    for a in (-50, -20, 20):
        r = math.radians(a - 90)
        d.line([(500 + math.cos(r) * 50, yy - 30 + math.sin(r) * 50), (500 + math.cos(r) * 88, yy - 30 + math.sin(r) * 88)], fill=AMARELO, width=10)
    rot(d, 740, 535, "UM DEDO SÓ!", 62, AMARELO, t)
    rot(d, 790, 900, "A CABEÇA", 46, BRANCO, t, 1.0); rot(d, 790, 955, "NÃO VEM", 46, BRANCO, t, 1.0); rot(d, 790, 1010, "PRA FRENTE", 46, BRANCO, t, 1.0)


def n_astro(d, img, t, T):
    """Astronauta de cabeça pra baixo tomando bolinhas de água."""
    for i in range(26):
        x, y = (i * 173) % 1080, 470 + (i * 97) % 810
        q = 3 + i % 3; d.ellipse([x - q, y - q, x + q, y + q], fill=BRANCO)
    d.ellipse([760, 1010, 1260, 1510], fill=(70, 140, 230), outline=O, width=8)
    d.ellipse([830, 1080, 1000, 1180], fill=(90, 190, 110)); d.ellipse([960, 1170, 1100, 1290], fill=(90, 190, 110))
    f = 16 * math.sin(T * 1.6)
    cx, cy = 420, 940 + f
    B = (240, 240, 248)
    # pernas pra cima, braços, corpo, cabeça embaixo
    membro(d, [(cx - 55, cy - 190), (cx - 110, cy - 300), (cx - 70, cy - 385)], 78, B)
    membro(d, [(cx + 55, cy - 190), (cx + 130, cy - 290), (cx + 200, cy - 350)], 78, B)
    membro(d, [(cx - 100, cy - 60), (cx - 215, cy - 20), (cx - 270, cy + 60)], 62, B)
    membro(d, [(cx + 100, cy - 60), (cx + 210, cy + 10), (cx + 260, cy + 90)], 62, B)
    d.rounded_rectangle([cx - 125, cy - 230, cx + 125, cy + 40], 60, fill=B, outline=O, width=8)
    d.rounded_rectangle([cx - 60, cy - 140, cx + 60, cy - 60], 14, fill=(230, 90, 70), outline=O, width=6)
    d.ellipse([cx - 130, cy + 10, cx + 130, cy + 260], fill=PELE, outline=O, width=8)
    d.chord([cx - 130, cy + 50, cx + 130, cy + 262], 10, 170, fill=(90, 55, 40), outline=O, width=6)
    for sx in (-1, 1):
        d.ellipse([cx + sx * 48 - 14, cy + 128, cx + sx * 48 + 14, cy + 162], fill=O)
    d.ellipse([cx - 24, cy + 62, cx + 24, cy + 100], fill=(130, 30, 45), outline=O, width=6)  # boca aberta
    for i in range(4):  # bolinhas de água indo pra boca
        u = (T * 0.35 + i / 4) % 1
        x = 900 + (cx + 20 - 900) * u; y = 760 + (cy + 80 - 760) * u + 24 * math.sin(T * 3 + i)
        r = 34 * (1 - .55 * u)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(120, 205, 255), outline=O, width=5)
        d.ellipse([x - r * .5, y - r * .6, x - r * .1, y - r * .2], fill=BRANCO)
    rot(d, 780, 530, "DE CABEÇA", 54, AMARELO, t); rot(d, 780, 595, "PRA BAIXO", 54, AMARELO, t)
    rot(d, 560, 1245, "E ENGOLE NORMAL!", 56, VERDE, t, 1.4)


def n_darwin(d, img, t, T):
    """Naturalista barbudo (genérico) e o livro de 1859."""
    cx, cy = 320, 820
    d.rounded_rectangle([cx - 190, cy + 170, cx + 190, 1330], 70, fill=(60, 50, 60), outline=O, width=8)
    d.ellipse([cx - 140, cy - 190, cx + 140, cy + 150], fill=PELE, outline=O, width=8)
    for a in range(0, 181, 20):  # barba
        q = 52; x = cx + math.cos(math.radians(a)) * 110; y = cy + 70 + math.sin(math.radians(a)) * 130
        d.ellipse([x - q - 7, y - q - 7, x + q + 7, y + q + 7], fill=O)
    d.ellipse([cx - 115, cy + 40, cx + 115, cy + 215], fill=(235, 235, 240))
    for a in range(0, 181, 20):
        q = 52; x = cx + math.cos(math.radians(a)) * 110; y = cy + 70 + math.sin(math.radians(a)) * 130
        d.ellipse([x - q, y - q, x + q, y + q], fill=(235, 235, 240))
    d.ellipse([cx - 34, cy + 62, cx + 34, cy + 92], fill=(150, 70, 70), outline=O, width=5)
    sobe = 8 * max(0, math.sin(T * 2))
    for sx in (-1, 1):
        d.ellipse([cx + sx * 55 - 13, cy - 42, cx + sx * 55 + 13, cy - 8], fill=O)
        d.line([(cx + sx * 25, cy - 72 - (sobe if sx > 0 else 0)), (cx + sx * 92, cy - 84 - (sobe if sx > 0 else 0))], fill=(235, 235, 240), width=17)
    d.ellipse([cx - 22, cy - 10, cx + 22, cy + 44], fill=PELE2, outline=O, width=5)
    b = 8 * math.sin(T * 1.7)
    d.rounded_rectangle([630, 640 + b, 990, 1120 + b], 18, fill=(250, 245, 230), outline=O, width=8)
    d.rounded_rectangle([610, 625 + b, 970, 1105 + b], 18, fill=(40, 110, 80), outline=O, width=9)
    d.rectangle([640, 655 + b, 940, 1075 + b], outline=AMARELO, width=6)
    for i, w in enumerate(("A ORIGEM", "DAS", "ESPÉCIES")):
        rotulo(d, 790, 750 + i * 72 + b, w, 52, BRANCO)
    rotulo(d, 790, 1010 + b, "1859", 60, AMARELO, traduzir=False)
    rot(d, 540, 535, "QUE DESENHO ESQUISITO!", 54, AMARELO, t)


TROCAS = []  # (início, função) — preenchido com os tempos da fala da abertura


def g_montagem(d, img, t, T):
    """Abertura: o desenho troca junto com o que a MAIA está citando."""
    f, ini = cd.g_teste, 0
    for a, g in TROCAS:
        if t >= a: f, ini = g, a
    f(d, img, t - ini + 2, T, label=False)


# ---------------- montagem ----------------
def _v(x):
    return (x, R) if callable(x) else x


def item(n, nome, sub, fundo, abre, fatos, ficha, cap):
    vert_abre, fala_abre = abre
    va, ra = _v(vert_abre)
    cenas = [dict(tipo="abre", item=n, nome=nome, subtitulo=sub, vert=sem_label(va), recorte=ra, fundo=fundo, fala=fala_abre, capitulo=cap)]
    for titulo, vert, f, fala in fatos:
        v, r = _v(vert)
        cenas.append(dict(tipo="fato", item=n, titulo=titulo, vert=v, recorte=r, fundo=f or fundo, fala=fala))
    num, titulo, vert, fala, extra = ficha
    v, r = _v(vert)
    cenas.append(dict(tipo="ficha", item=n, numero=num, titulo=titulo, vert=v, recorte=r, fundo=fundo, fala=fala, **extra))
    return cenas


BOCA = ((170, 60, 100), (50, 12, 35))
PULSO = ((40, 110, 90), (10, 34, 28))
NOTA = ((70, 110, 50), (20, 35, 14))
OLHO = ((30, 110, 120), (8, 32, 38))
BRACO = ((110, 80, 140), (32, 20, 46))
PE = ((150, 70, 110), (46, 16, 34))
GRADE = ((50, 70, 150), (12, 18, 50))
ESP = ((150, 70, 80), (44, 16, 22))
CAD = ((150, 90, 40), (44, 24, 8))
GOLE = ((40, 120, 70), (10, 36, 20))
NOITE = ((25, 20, 70), (5, 5, 25))

CENAS = [
    dict(tipo="abre", item=None, nome="10 COISAS QUE SEU CORPO NÃO CONSEGUE FAZER", subtitulo="pode tentar agora",
         vert=g_montagem, recorte=R, fundo=NOITE, capitulo="Abertura",
         fala="Seu corpo tem limites escondidos, e hoje você vai bater de frente com dez deles. Tem uma cadeira que não te deixa levantar. "
              "Tem um movimento dos seus olhos que você nunca viu. E o número um é uma coisa proibida que você chega perto de fazer centenas de vezes por dia."),
]

CENAS += item(10, "FALAR MAMÃE SEM FECHAR A BOCA", "os lábios não podem se tocar", BOCA,
    (fm.g_teste, "Número dez, pra aquecer: fala mamãe, mas sem encostar um lábio no outro. Vai, em voz alta."),
    [("SAIU OUTRA COISA", fm.c_saiu, None,
      "Três, dois, um... saiu nanãe, né? Não é falta de treino. As letras eme, pê e bê só existem quando os dois lábios se tocam. Sem esse toque, o som simplesmente não nasce."),
     ("A PRIMEIRA PALAVRA", fm.c_bebe, ((90, 120, 50), (26, 36, 14)),
      "E esses sons estão entre os mais fáceis que existem. É por isso que, em tantas línguas do mundo, o bebê começa com alguma coisa parecida com mamá e papá."),
     ("O F E O V SÃO NOVATOS", n_mordida, ((60, 60, 110), (16, 16, 36)),
      "Já o éfe e o vê são quase novidade. Um estudo de dois mil e dezenove, na revista Science, concluiu que eles se espalharam depois da agricultura. Com comida mais mole, os dentes de cima continuaram na frente dos de baixo, e ficou fácil fazer éfe."),
     ],
    (27, "DOS SONS F E V QUE OS AGRICULTORES TÊM", sem_label(fm.g_teste),
     "As línguas de povos caçadores têm só uns vinte e sete por cento da quantidade de éfes e vês das línguas de povos agricultores. O almoço mudou a fala! Agora, uma força que some da sua mão.",
     dict(sufixo="%")),
    "#10 Falar mamãe sem fechar a boca",
)

CENAS += item(9, "APERTAR COM O PULSO DOBRADO", "cadê a sua força?", PULSO,
    (pd.g_teste, "Número nove: dobra o pulso pra baixo, o máximo que for confortável. Agora tenta fechar a mão com força."),
    [("A FORÇA SUMIU", pd.c_forca, None,
      "Três, dois, um... parece a mão de outra pessoa, né? Agora deixa o pulso reto e aperta de novo. A força volta na mesma hora."),
     ("MÃO DE MARIONETE", pd.c_fio, ((50, 60, 120), (14, 16, 40)),
      "É que os músculos mais fortes dos seus dedos nem ficam na mão. Eles moram no antebraço, e puxam os dedos por cordinhas, os tendões. Com o pulso dobrado, a cordinha fica frouxa, e o puxão não chega."),
     ("O TRUQUE AO CONTRÁRIO", n_tenodese, ((110, 70, 40), (34, 20, 10)),
      "Agora faz o contrário: deixa a mão mole e vira o pulso pra trás. Os dedos fecham sozinhos! Muita gente que perdeu o movimento dos dedos, por uma lesão na coluna, usa exatamente esse truque pra segurar um copo ou um garfo."),
     ],
    (35, "GRAUS PRA TRÁS: O PONTO FORTE", sem_label(pd.g_teste),
     "Pesquisadores mediram: a mão aperta mais forte com o pulso uns trinta e cinco graus pra trás. Repara, é a posição que você já usa sem pensar. Mas, no próximo, nem força resolve. Você vai chegar atrasado.",
     dict(sufixo="°")),
    "#9 Apertar com o pulso dobrado",
)

CENAS += item(8, "PEGAR A NOTA QUE CAI", "parece fácil, até alguém soltar", NOTA,
    (nc.g_teste, "Número oito, e pra esse você precisa de mais alguém. A pessoa segura uma nota, e você deixa os dedos abertos no meio dela, sem encostar. Ela solta sem avisar."),
    [("PASSOU DIRETO", nc.c_caiu, None,
      "Três, dois, um... caiu! Quase ninguém consegue. E quem consegue, muitas vezes, adivinhou a hora. Se a pessoa não der nenhuma pista, a nota passa."),
     ("CORRIDA PERDIDA", nc.c_corrida, ((40, 80, 120), (10, 22, 38)),
      "A conta é cruel. A nota atravessa os seus dedos em menos de dois décimos de segundo. Só que o olho precisa avisar o cérebro, e o cérebro precisa avisar a mão. Isso leva uns dois décimos, ou mais. A nota já foi."),
     ("RÁPIDO DEMAIS É PROIBIDO", n_largada, ((60, 90, 140), (18, 28, 48)),
      "Esse limite é tão conhecido que virou regra no atletismo. Se um corredor sai menos de um décimo de segundo depois do tiro, a largada é queimada. Mesmo que ele tenha saído depois do som! A regra entende que ele não reagiu: ele chutou."),
     ],
    (0.1, "ANTES DISSO, É CHUTE", sem_label(nc.g_teste),
     "Um décimo de segundo. Nem os mais rápidos do mundo têm direito de reagir antes disso. E o próximo você faz sozinho, só com dois dedos e um olho fechado.",
     dict(sufixo=" s")),
    "#8 Pegar a nota que cai",
)

CENAS += item(7, "JUNTAR OS DEDOS COM UM OLHO SÓ", "e de primeira", OLHO,
    (uo.g_teste, "Número sete: abre os braços, aponta os dois indicadores um pro outro, e fecha um olho. Agora junta as pontas dos dedos, de primeira, sem corrigir."),
    [("PASSOU DO LADO", uo.c_errou, None,
      "Errou? Quase todo mundo erra, ou freia no fim pra não errar. Agora tenta com os dois olhos abertos. Fica tão fácil que nem parece o mesmo teste."),
     ("3D DE FÁBRICA", uo.c_motivo, ((70, 70, 140), (18, 16, 44)),
      "Cada olho vê o mundo de um ângulo um pouquinho diferente. O cérebro compara as duas imagens e calcula a distância. Com um olho fechado, essa conta some, e a profundidade vira palpite."),
     ("CINEMA 3D PRA INSETO", n_louva, ((130, 90, 50), (40, 26, 12)),
      "E não é só gente que faz essa conta. Cientistas na Inglaterra colaram, com cera de abelha, oclinhos três dê em louva-a-deus. Na tela comum, eles ignoravam o inseto do filme. Em três dê, partiam pra cima! Foi assim que se confirmou que eles enxergam profundidade."),
     ],
    (6, "É O QUE SEPARA SEUS OLHOS", sem_label(uo.g_teste),
     "E todo esse poder vem de uns seis centímetros, a distância entre os seus olhos. É só isso que separa você de errar o próprio dedo. Agora, fecha os dois olhos, porque a sua pele também vai mentir.",
     dict(prefixo="~", sufixo=" cm")),
    "#7 Juntar os dedos com um olho só",
)

CENAS += item(6, "SENTIR DOIS TOQUES NO BRAÇO", "um ou dois?", BRACO,
    (dt.g_teste, "Número seis: pega duas tampas de caneta, deixa uns dois centímetros entre elas, e encosta as duas juntas no seu braço. Sem olhar. Quantas você sente?"),
    [("PARECE UMA SÓ", dt.c_uma, None,
      "Três, dois, um... no braço, parece uma só. Agora faz igual na ponta do dedo, e as duas aparecem, bem separadas. As tampas são as mesmas. O que mudou foi a pele."),
     ("A PELE TEM RESOLUÇÃO", dt.c_mapa, ((40, 90, 110), (10, 26, 34)),
      "Pensa numa foto. A ponta do dedo é alta resolução: separa toques com dois ou três milímetros de distância. O braço é uma foto borrada: só separa a partir de quase quatro centímetros."),
     ("LER COM A PELE", n_braile, ((90, 60, 40), (28, 18, 10)),
      "E alguém aproveitou isso de um jeito genial: o braile. Os pontinhos de uma letra ficam a dois milímetros e meio um do outro, bem no limite do que a ponta do dedo separa. Essa palavra na tela é Maia. No braço, ela seria um borrão."),
     ],
    (2.5, "ENTRE OS PONTOS DO BRAILE", sem_label(dt.g_teste),
     "Dois milímetros e meio, e dá pra ler um livro inteiro sem olhar. Seu dedo é um olho. Só que tem um lugar do seu corpo onde nem o cérebro sabe direito o que está acontecendo.",
     dict(sufixo=" mm")),
    "#6 Sentir dois toques no braço",
)

CENAS += [dict(tipo="cta", titulo="QUANTOS VOCÊ JÁ FALHOU?", subtitulo="se inscreve: tem curiosidade todo dia",
               fala="Se o seu corpo já te deixou na mão em algum, se inscreve no canal, que a Maia posta curiosidade todo dia. Agora vêm os cinco mais estranhos.")]

CENAS += item(5, "SABER QUAL DEDO DO PÉ TOCARAM", "nem o dono do pé sabe", PE,
    (dp.g_teste, "Número cinco: fecha os olhos e pede pra alguém tocar, de leve, um dedo do seu pé. Você tem que dizer qual foi."),
    [("QUAL FOI?", dp.c_errou, None,
      "Três, dois, um... no dedão e no mindinho, é fácil. Mas, no meio, vira loteria. Num teste da Universidade de Oxford, o segundo dedo só foi acertado em cinquenta e sete por cento das vezes."),
     ("SUMIU UM DEDO", dp.c_sumiu, ((130, 80, 40), (40, 22, 10)),
      "E ficou mais esquisito. Quase metade das pessoas sentiu que tinha um dedo faltando! Os cinco estavam lá. É o cérebro que trata os dedos do meio quase como uma peça só."),
     ("MAPA NOVO NO CÉREBRO", n_pinta, ((50, 80, 130), (14, 24, 42)),
      "Mas esse limite tem conserto. Cientistas de Londres examinaram dois artistas que nasceram sem os braços e pintam com os pés. No cérebro deles, cada dedo do pé tinha o seu próprio lugar no mapa, como os dedos da mão. Isso nunca tinha sido visto em gente."),
     ],
    (26, "OSSOS EM CADA PÉ", sem_label(dp.g_teste),
     "E olha a ironia: cada pé tem vinte e seis ossos. Os dois juntos têm um quarto de todos os ossos do seu corpo, e o cérebro mal sabe quem é quem. No próximo, você vai contar uma coisa que não existe.",
     dict()),
    "#5 Saber qual dedo do pé tocaram",
)

CENAS += item(4, "CONTAR AS BOLINHAS PRETAS", "olha bem pra grade", GRADE,
    (gc.g_grade, "Número quatro, e é aqui na tela: conta quantas bolinhas pretas tem nessa grade. Passeia o olho com calma. Conta mesmo."),
    [("SÃO TODAS BRANCAS", gc.c_brancas, ((130, 90, 30), (40, 26, 6)),
      "Não dá, né? Elas piscam, e somem quando você olha direto. O motivo é simples: elas não existem. São dezesseis bolinhas, e as dezesseis são brancas."),
     ("GRADE CINTILANTE", gc.c_nome, ((120, 50, 100), (36, 12, 30)),
      "Ela foi descoberta em mil novecentos e noventa e quatro, por uma cientista alemã, e se chama grade cintilante. E o melhor: até hoje os cientistas discutem por que ela funciona."),
     ("ENTORTA E ACABA", n_curva, ((50, 90, 90), (14, 28, 28)),
      "E aqui vai um truque pra quebrar a ilusão: é só entortar as ruas. Olha de novo. As cores são as mesmas, as bolinhas são as mesmas, mas com as linhas onduladas as bolinhas pretas somem. Essa descoberta derrubou a explicação que estava nos livros."),
     ],
    (150, "ANOS TENTANDO EXPLICAR", sem_label(gc.g_grade),
     "A prima mais velha dessa grade é de mil oitocentos e setenta. São mais de cento e cinquenta anos, e o seu olho continua inventando bolinha. E, já que o assunto é olho, vai pra frente de um espelho.",
     dict(prefixo="+")),
    "#4 Contar as bolinhas pretas",
)

CENAS += item(3, "VER SEUS OLHOS SE MEXENDO", "só precisa de um espelho", ESP,
    (eo.g_teste, "Número três: na frente do espelho, olha pro seu olho esquerdo. Agora pro direito. Fica trocando, e tenta ver os seus olhos se mexendo."),
    [("PARECEM PARADOS", eo.c_mexeu, None,
      "Três, dois, um... você nunca vê o movimento. Parece que os olhos já estavam lá. Só que quem está do seu lado vê eles pulando, sem nenhum problema."),
     ("CENSURA AO VIVO", eo.c_apagao, ((80, 80, 100), (20, 20, 30)),
      "É que, se o cérebro mostrasse o pulo, o mundo viraria um borrão toda hora. Então ele corta a cena. No instante em que o olho salta, a visão é abafada, e você nem percebe o corte."),
     ("O TRUQUE DO CELULAR", n_celular, ((60, 100, 70), (16, 30, 20)),
      "Mas dá pra pegar o cérebro no flagra. Abre a câmera da frente do celular e faz o mesmo teste. Ele mostra a imagem com um atrasinho. Quando o pulo aparece na tela, o seu olho já parou, e a visão já voltou. Aí, sim, você vê."),
     ],
    (3, "PULOS DO OLHO POR SEGUNDO", sem_label(eo.g_teste),
     "Seus olhos dão uns três pulos por segundo. São mais de cem mil por dia, e o cérebro esconde todos eles de você. Agora, segura na cadeira. Ou melhor: não segura.",
     dict()),
    "#3 Ver seus olhos se mexendo",
)

CENAS += item(2, "LEVANTAR SEM SE INCLINAR", "a cadeira ganha de você", CAD,
    (cd.g_teste, "Número dois: senta com as costas bem retas e os pés no chão, na frente da cadeira. Sem usar as mãos e sem inclinar o corpo pra frente, levanta."),
    [("PARECE COLA", cd.c_colou, ((60, 80, 130), (16, 22, 42)),
      "Três, dois, um... nada. Você faz força, a perna é forte, e o corpo não sai do lugar. Não importa se você treina todo dia: sem inclinar, não vai."),
     ("O PESO ESTÁ ATRÁS", cd.c_peso, ((40, 100, 100), (10, 30, 32)),
      "O culpado é o lugar do seu peso. Sentado, ele fica em cima da cadeira, atrás dos pés. Pra levantar, o peso precisa passar pra cima dos pés, e só inclinando o corpo é que ele vai até lá."),
     ("UM DEDO TE SEGURA", n_testa, ((100, 60, 130), (30, 18, 42)),
      "E isso vira um truque ótimo pra festa. Com a pessoa sentada, encosta um dedo na testa dela, sem empurrar, e pede pra ela levantar. Não levanta! O seu dedo não é forte. Ele só não deixa a cabeça ir pra frente, e sem isso o peso não sai da cadeira."),
     ],
    (60, "LEVANTADAS POR DIA", sem_label(cd.g_teste),
     "Um estudo contou: um adulto levanta da cadeira umas sessenta vezes por dia. Sessenta inclinadinhas que você nunca tinha reparado. E agora, o número um. Esse está na sua garganta, neste momento.",
     dict(prefixo="~")),
    "#2 Levantar sem se inclinar",
)

CENAS += item(1, "ENGOLIR E RESPIRAR JUNTO", "o corpo proíbe", GOLE,
    (en.g_teste, "Número um. Só com a saliva, nada de comida ou bebida na boca: engole, e tenta puxar o ar no mesmo instante."),
    [("TRAVOU", en.c_trava, ((140, 50, 50), (42, 12, 14)),
      "Três, dois, um... não dá. No meio do gole, o ar para. Você não decidiu parar de respirar. O seu corpo decidiu por você, e não aceita discussão."),
     ("A PORTEIRA DA GARGANTA", en.c_tampa, ((40, 100, 110), (8, 30, 36)),
      "É que a comida e o ar passam pelo mesmo cruzamento. A cada gole, a respiração para, e uma tampinha chamada epiglote dobra por cima do caminho do ar. A comida desce por trás, a porteira abre, e você volta a respirar."),
     ("ATÉ DARWIN ESTRANHOU", n_darwin, ((90, 70, 50), (28, 20, 14)),
      "O naturalista Darwin achava esse desenho esquisito. No livro A Origem das Espécies, ele comentou que cada pedacinho de comida que a gente engole precisa passar por cima da entrada do ar, com o risco de cair lá dentro. É por isso que a tampinha não pode falhar."),
     ("SEM GRAVIDADE", n_astro, ((40, 40, 90), (8, 8, 28)),
      "E a comida não cai: ela é empurrada. O tubo que leva ao estômago vai apertando, em onda, de cima pra baixo. Por isso os astronautas comem e bebem em órbita, flutuando em qualquer posição."),
     ],
    (30, "MÚSCULOS EM CADA GOLE", sem_label(en.g_teste),
     "Mais de trinta músculos trabalham juntos em cada gole, na ordem certa, em um segundo. E você faz isso centenas de vezes por dia. Aposto que você engoliu agora, só de ouvir.",
     dict(prefixo="+")),
    "#1 Engolir e respirar ao mesmo tempo",
)

CENAS += [
    dict(tipo="cta", titulo="QUAL TE VENCEU?", subtitulo="Comenta o seu top 1", capitulo="Fechamento",
         fala="No fim, quase tudo que o seu corpo não consegue fazer é ele cuidando de você. Qual dos dez te venceu? Comenta o seu top um. E, se conseguiu fazer algum, conta qual! Domingo que vem tem outro vídeo longo da Maia."),
]

def _trocas():
    """Sincroniza a montagem da abertura com as palavras faladas."""
    from motor import tts, escolher_voz
    _, pal = tts(CENAS[0]["fala"], escolher_voz(CENAS))
    ach = lambda w: next(a for p, a, b in pal if p.strip(".,").lower() == w) - 0.3
    m = ach("cadeira")
    for i, g in enumerate((fm.g_teste, uo.g_teste, pd.g_teste, nc.g_teste)):
        TROCAS.append((i * (m - 0.2) / 4, g))
    TROCAS.extend([(m, cd.g_teste), (ach("movimento"), eo.g_teste), (ach("número"), en.g_teste)])


if __name__ == "__main__":
    _trocas()
    if len(sys.argv) > 1 and sys.argv[1] == "--folha":
        ini = int(sys.argv[3]) if len(sys.argv) > 3 else 0
        tot, durs = folha(CENAS, sys.argv[2], inicio=ini, n=12)
        print("total", round(tot, 1), "s", durs)
    else:
        tot, caps = render_longo(CENAS, sys.argv[1] if len(sys.argv) > 1 else "longo.mp4")
        print("duração:", round(tot, 1))
        for s, txt in caps:
            print(f"{int(s // 60):02d}:{int(s % 60):02d} {txt}")
