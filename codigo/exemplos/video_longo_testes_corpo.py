"""VÍDEO LONGO (16:9): 10 testes pra fazer no seu corpo AGORA (Ciência Bizarra — "Faz o teste").
Parte dos Shorts "Faz o teste" da semana 08–12/12 (os que mais renderam), com roteiro NOVO, mais contexto
e 1 fato novo por item (desenho novo "n_*" para cada fato novo); desenhos dos Shorts ampliados.
Voz: Kokoro pf_dora (MAIA_VOZ="kokoro:pf_dora@pt-br").
Fatos novos (fontes):
 - cantarolar: Weitzberg & Lundberg, Am J Respir Crit Care Med 2002 — humming aumenta ~15x o óxido nítrico nasal (seios da face).
 - tendão do pulso: palmar longo usado como enxerto na reconstrução do ligamento colateral ulnar ("Tommy John"); pode faltar só de um lado.
 - voz: condução óssea; relato clássico de Beethoven mordendo uma haste presa ao piano (Wikipedia "Bone conduction"); fones de condução óssea.
 - olho dominante: arqueiros/atiradores/fotógrafos testam a dominância; ~2/3 dominância direita, ~90% destros (não coincidem sempre).
 - anelar: Häger-Ross & Schieber, J Neurosci 2000 — anelar e médio são os menos independentes; extensor dos dedos move os 4 dedos.
 - Stroop: J. R. Stroop, 1935; depois foi professor de Bíblia (David Lipscomb College, Tennessee); efeito surge quando a leitura fica automática.
 - pé e mão: Baldissera et al., Neuroscience Letters 1982 (Itália) — acoplamento preferencial entre membros do MESMO lado.
 - ponto cego: Edme Mariotte, década de 1660; ~15° do centro; olhos de cefalópodes (polvo) não têm ponto cego.
 - dois narizes: ilusão de Aristóteles (há mais de 2.300 anos).
 - dedo salsicha: visão binocular; o nariz aparece em cada olho e o cérebro o ignora.
Uso: python3 video_longo_testes_corpo.py saida.mp4 | folha: python3 video_longo_testes_corpo.py --folha f.jpg [inicio]
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from motor_longo import render_longo, folha
from motor import fnt, pop, ease, AMARELO, CIANO
from desenhos import rotulo, O
import video_cantarolar as ct, video_tendao_pulso as tp, video_voz_ossos as vo, video_olho_dominante as od
import video_dedo_anelar as da, video_stroop as st, video_pe_seis as ps, video_ponto_cego as pc
import video_dois_narizes as dn, video_dedo_salsicha as ds

R = (455, 1290)  # corta a etiqueta da série e o selo "SEGUE A MAIA +" dos Shorts
BRANCO = (255, 255, 255)
VERDE = (150, 255, 170)
ROSA = (255, 150, 150)
PELE = (240, 195, 160)
PELE2 = (205, 150, 115)


def k_(t, ini=0.3):
    return pop(min(1, max(0, t - ini) / 0.5))


def sem_label(f, **kw):
    return lambda d, img, t, T: f(d, img, t, T, label=False, **kw)


def cabeca(d, cx, cy, s=1.0, cor=PELE):
    """Cabeça de perfil olhando para a direita."""
    d.ellipse([cx - 170 * s, cy - 200 * s, cx + 170 * s, cy + 200 * s], fill=cor, outline=O, width=7)
    d.polygon([(cx + 160 * s, cy - 30 * s), (cx + 225 * s, cy + 40 * s), (cx + 155 * s, cy + 60 * s)], fill=cor, outline=O)
    d.ellipse([cx + 60 * s, cy - 70 * s, cx + 100 * s, cy - 30 * s], fill=O)
    d.chord([cx - 175 * s, cy - 215 * s, cx + 175 * s, cy - 40 * s], 180, 360, fill=(70, 45, 35), outline=O, width=6)


# ---------------- desenhos novos (verticais, área útil y 470–1280) ----------------
def n_seios(d, img, t, T):
    """Cantarolar com o nariz livre: o ar balança dentro dos seios da face."""
    cx, cy = 480, 860
    cabeca(d, cx, cy, 1.25)
    # cavidades (seios da face)
    for (x, y, w, h) in ((cx + 70, cy - 150, 90, 60), (cx + 90, cy - 10, 110, 80)):
        d.ellipse([x - w, y - h, x + w, y + h], fill=(255, 235, 200), outline=O, width=6)
        for i in range(4):
            a = T * 4 + i * 1.6
            px, py = x + math.cos(a) * w * 0.55, y + math.sin(a * 1.3) * h * 0.5
            d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=(120, 200, 255))
    # boca fechada cantarolando e notas
    d.line([(cx + 120, cy + 120), (cx + 190, cy + 115)], fill=O, width=8)
    for i in range(3):
        f = (T * 0.6 + i / 3) % 1
        nx, ny = cx + 300 + f * 160, cy + 30 - f * 220
        d.ellipse([nx - 22, ny - 16, nx + 22, ny + 16], fill=BRANCO, outline=O, width=4)
        d.line([(nx + 18, ny), (nx + 18, ny - 70)], fill=BRANCO, width=7)
    k = k_(t)
    if k > 0.05:
        rotulo(d, 540, 560, "SEIOS DA FACE", int(60 * k) + 1, AMARELO)
        rotulo(d, 540, 1200, "O AR BALANÇA", int(54 * k) + 1, CIANO)


def n_beisebol(d, img, t, T):
    """O tendão do pulso vira ligamento novo no cotovelo do arremessador."""
    # braço dobrado em L
    d.line([(250, 1150), (470, 940)], fill=O, width=104)
    d.line([(250, 1150), (470, 940)], fill=PELE, width=90)
    d.line([(470, 940), (470, 700)], fill=O, width=94)
    d.line([(470, 940), (470, 700)], fill=PELE, width=80)
    d.ellipse([415, 630, 525, 740], fill=PELE, outline=O, width=6)
    # bola
    by = 640 + math.sin(T * 3) * 12
    d.ellipse([530, by - 70, 670, by + 70], fill=BRANCO, outline=O, width=7)
    d.arc([540, by - 60, 610, by + 60], -70, 70, fill=(220, 40, 50), width=6)
    d.arc([590, by - 60, 660, by + 60], 110, 250, fill=(220, 40, 50), width=6)
    # cotovelo brilhando (ligamento novo)
    br = 0.5 + 0.5 * math.sin(T * 5)
    d.ellipse([425, 895, 515, 985], outline=(255, int(180 + 70 * br), 60), width=10)
    # tendão viajando do pulso (canto) até o cotovelo
    f = (T * 0.5) % 1
    sx, sy = 850, 1080
    px, py = sx + (470 - sx) * ease(f), sy + (940 - sy) * ease(f)
    d.line([(px - 50, py), (px + 50, py)], fill=O, width=24)
    d.line([(px - 46, py), (px + 46, py)], fill=(250, 240, 200), width=14)
    rotulo(d, 850, 1150, "PULSO", 40, BRANCO)
    k = k_(t)
    if k > 0.05:
        rotulo(d, 540, 540, "ARREMESSADOR", int(46 * k) + 1, AMARELO)
        rotulo(d, 540, 1240, "TENDÃO DO PULSO VAI PRO COTOVELO", int(38 * k) + 1, VERDE)


def n_beethoven(d, img, t, T):
    """Beethoven mordendo uma haste presa ao piano: som pelos dentes."""
    # piano
    d.rounded_rectangle([90, 760, 560, 1060], 30, fill=(40, 30, 30), outline=O, width=8)
    d.rectangle([110, 900, 540, 960], fill=BRANCO, outline=O, width=4)
    for i in range(12):
        x = 120 + i * 35
        d.line([(x, 900), (x, 960)], fill=O, width=3)
        if i % 7 not in (2, 6):
            d.rectangle([x + 22, 900, x + 40, 935], fill=O)
    # cabeça
    cx, cy = 820, 760
    cabeca(d, cx, cy, 0.9)
    d.chord([cx - 160, cy - 200, cx + 160, cy - 30], 180, 360, fill=(200, 200, 205), outline=O, width=6)  # cabelo grisalho
    # haste do piano até a boca
    d.line([(520, 790), (cx + 150, cy + 70)], fill=(200, 170, 80), width=14)
    # ondas de vibração na haste
    for i in range(3):
        f = (T * 1.2 + i / 3) % 1
        x = 520 + (cx + 150 - 520) * f
        y = 790 + (cy + 70 - 790) * f
        d.arc([x - 30, y - 30, x + 30, y + 30], 200, 340, fill=AMARELO, width=6)
    k = k_(t)
    if k > 0.05:
        rotulo(d, 540, 560, "BEETHOVEN", int(66 * k) + 1, AMARELO, traduzir=False)
        rotulo(d, 540, 1200, "SOM PELOS DENTES", int(56 * k) + 1, CIANO)


def n_mira(d, img, t, T):
    """Arqueiro e fotógrafo: miram com o olho chefe."""
    # alvo
    cx, cy = 790, 760
    for i, cor in enumerate(((255, 255, 255), (60, 120, 230), (230, 50, 60), (255, 220, 60))):
        r = 170 - i * 42
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=cor, outline=O, width=5)
    # flecha voando
    f = (T * 0.6) % 1
    ax = 150 + (cx - 150) * min(1, f * 1.3)
    d.line([(ax - 220, cy + 10), (ax, cy)], fill=(150, 100, 60), width=10)
    d.polygon([(ax + 30, cy), (ax - 5, cy - 18), (ax - 5, cy + 18)], fill=(200, 200, 210), outline=O)
    # câmera
    x0, y0 = 170, 980
    d.rounded_rectangle([x0, y0, x0 + 300, y0 + 180], 24, fill=(60, 60, 70), outline=O, width=7)
    d.ellipse([x0 + 90, y0 + 30, x0 + 210, y0 + 150], fill=(30, 30, 40), outline=O, width=6)
    d.ellipse([x0 + 125, y0 + 65, x0 + 175, y0 + 115], fill=(90, 150, 230))
    d.rectangle([x0 + 200, y0 - 30, x0 + 270, y0], fill=(60, 60, 70), outline=O, width=5)
    k = k_(t)
    if k > 0.05:
        rotulo(d, 540, 540, "ARQUEIROS E FOTÓGRAFOS", int(46 * k) + 1, AMARELO)
        rotulo(d, 760, 1100, "MIRA COM O CHEFE", int(46 * k) + 1, VERDE)


def n_piano(d, img, t, T):
    """O anelar arrasta os vizinhos: o dedo mais preso."""
    # teclado
    d.rectangle([60, 1000, 1020, 1200], fill=BRANCO, outline=O, width=6)
    for i in range(1, 12):
        x = 60 + i * 80
        d.line([(x, 1000), (x, 1200)], fill=O, width=4)
        if i % 7 not in (3, 0):
            d.rectangle([x - 22, 1000, x + 22, 1110], fill=O)
    # 4 dedos vistos de frente; o anelar sobe e arrasta médio e mindinho
    sobe = (math.sin(T * 3) + 1) / 2
    for i, (x, comp) in enumerate(((330, 300), (460, 340), (590, 320), (710, 250))):
        dy = 0
        if i == 2: dy = 120 * sobe
        elif i in (1, 3): dy = 55 * sobe
        top = 990 - comp - dy
        cor = (255, 215, 120) if i == 2 else PELE
        d.rounded_rectangle([x - 50, top, x + 50, 990 - dy], 50, fill=cor, outline=O, width=6)
        d.rounded_rectangle([x - 26, 990 - dy - 60, x + 26, 990 - dy - 18], 14, fill=(250, 222, 212), outline=O, width=3)
    rotulo(d, 860, 640, "ANELAR", 44, AMARELO)
    d.line([(800, 670), (650, 760)], fill=AMARELO, width=8)
    k = k_(t)
    if k > 0.05:
        rotulo(d, 400, 530, "O MAIS PRESO", int(56 * k) + 1, ROSA)
        rotulo(d, 540, 1250, "PIANISTAS TREINAM ANOS", int(48 * k) + 1, VERDE)


def n_crianca(d, img, t, T):
    """Criança que ainda não lê: fala a cor sem travar."""
    cx, cy = 330, 820
    d.ellipse([cx - 120, cy - 130, cx + 120, cy + 110], fill=PELE, outline=O, width=7)
    d.chord([cx - 125, cy - 140, cx + 125, cy - 10], 180, 360, fill=(240, 190, 60), outline=O, width=6)
    for ex in (-45, 45):
        d.ellipse([cx + ex - 14, cy - 10, cx + ex + 14, cy + 18], fill=O)
    d.arc([cx - 50, cy + 20, cx + 50, cy + 80], 20, 160, fill=O, width=7)
    d.rounded_rectangle([cx - 110, cy + 120, cx + 110, cy + 380], 60, fill=(90, 170, 240), outline=O, width=7)
    # cartão com palavra
    d.rounded_rectangle([560, 640, 1000, 900], 30, fill=(250, 245, 230), outline=O, width=7)
    d.text((780, 770), "AZUL", font=fnt(110), fill=(220, 40, 50), anchor="mm", stroke_width=6, stroke_fill=O)
    # balão de fala com bolinha vermelha
    d.ellipse([600, 960, 960, 1130], fill=BRANCO, outline=O, width=6)
    d.polygon([(640, 1080), (470, 1060), (660, 1030)], fill=BRANCO, outline=O)
    d.ellipse([740, 1005, 820, 1085], fill=(220, 40, 50), outline=O, width=5)
    k = k_(t)
    if k > 0.05:
        rotulo(d, 330, 560, "AINDA NÃO LÊ", int(52 * k) + 1, CIANO)
        rotulo(d, 540, 1230, "NÃO TRAVA!", int(64 * k) + 1, AMARELO)


def n_esquerda(d, img, t, T):
    """Com a mão ESQUERDA desenhando o 6, o pé direito continua girando certinho."""
    px, py = ps.seis_desenhando(d, 300, 840, T, esc=1.3, cor=(140, 230, 255))
    ps.mao(d, px, py, 0.8)
    ps.pe(d, 760, 1020, 1.0, T, sentido=1)
    ps.seta_circulo(d, 820, 1100, 150, T, sentido=1, cor=(140, 240, 140))
    k = k_(t)
    rotulo(d, 300, 560, "MÃO ESQUERDA", 44, (140, 230, 255))
    rotulo(d, 760, 600, "PÉ DIREITO", 44, (140, 240, 140))
    if k > 0.05:
        rotulo(d, 540, 1235, "AGORA FUNCIONA!", int(60 * k) + 1, AMARELO)


def n_polvo(d, img, t, T):
    """Polvo: o nervo sai por trás da retina, sem ponto cego."""
    cx, cy = 400, 760
    bal = math.sin(T * 2) * 10
    for i in range(6):
        a = math.radians(200 + i * 28)
        pts = []
        for s in range(8):
            r = 120 + s * 38
            aa = a + 0.25 * math.sin(T * 2 + s * 0.8 + i)
            pts.append((cx + math.cos(aa) * r * 0.8, cy + 120 + abs(math.sin(aa)) * r * 0.9))
        d.line(pts, fill=O, width=40)
        d.line(pts, fill=(230, 110, 150), width=30)
    d.ellipse([cx - 170, cy - 230 + bal, cx + 170, cy + 160 + bal], fill=(230, 110, 150), outline=O, width=8)
    d.ellipse([cx + 30, cy - 40 + bal, cx + 120, cy + 50 + bal], fill=BRANCO, outline=O, width=6)
    d.rectangle([cx + 55, cy - 5 + bal, cx + 100, cy + 15 + bal], fill=O)
    # olho em corte: retina inteira, sem buraco
    ox, oy = 820, 820
    d.ellipse([ox - 150, oy - 150, ox + 150, oy + 150], fill=(250, 250, 250), outline=O, width=7)
    d.arc([ox - 130, oy - 130, ox + 130, oy + 130], 300, 60, fill=(255, 120, 120), width=16)  # retina
    for i in range(6):
        a = math.radians(-50 + i * 20)
        x1, y1 = ox + math.cos(a) * 140, oy + math.sin(a) * 140
        d.line([(x1, y1), (x1 + 60, y1 + (i - 2.5) * 6)], fill=AMARELO, width=6)  # fios saindo por trás
    d.ellipse([ox - 165, oy - 45, ox - 120, oy + 45], fill=(90, 150, 230), outline=O, width=5)  # lente/frente
    k = k_(t)
    if k > 0.05:
        rotulo(d, 400, 520, "POLVO", int(60 * k) + 1, AMARELO)
        rotulo(d, 820, 1020, "NERVO POR TRÁS", int(40 * k) + 1, BRANCO)
        rotulo(d, 540, 1220, "SEM PONTO CEGO", int(60 * k) + 1, VERDE)


def n_aristoteles(d, img, t, T):
    """Busto de Aristóteles e dedos cruzados: tato x visão."""
    cx, cy = 360, 790
    d.rectangle([cx - 150, cy + 200, cx + 150, cy + 420], fill=(225, 220, 205), outline=O, width=7)
    d.rectangle([cx - 190, cy + 400, cx + 190, cy + 450], fill=(225, 220, 205), outline=O, width=7)
    d.ellipse([cx - 130, cy - 170, cx + 130, cy + 130], fill=(235, 230, 215), outline=O, width=7)
    d.chord([cx - 125, cy - 10, cx + 125, cy + 230], 0, 180, fill=(210, 205, 190), outline=O, width=6)  # barba
    for ex in (-45, 45):
        d.arc([cx + ex - 22, cy - 40, cx + ex + 22, cy - 10], 200, 340, fill=O, width=6)
    # mão com dedos cruzados e bolinha
    mx, my = 780, 820
    d.rounded_rectangle([mx - 90, my, mx + 90, my + 220], 60, fill=PELE, outline=O, width=7)
    d.line([(mx - 40, my + 20), (mx + 30, my - 190)], fill=O, width=62)
    d.line([(mx - 40, my + 20), (mx + 30, my - 190)], fill=PELE, width=50)
    d.line([(mx + 30, my + 20), (mx - 40, my - 180)], fill=O, width=62)
    d.line([(mx + 30, my + 20), (mx - 40, my - 180)], fill=PELE2, width=50)
    bb = 1 + 0.06 * math.sin(T * 4)
    d.ellipse([mx - 32 * bb, my - 270 * 1, mx + 32 * bb, my - 206], fill=(120, 200, 255), outline=O, width=5)
    k = k_(t)
    if k > 0.05:
        rotulo(d, 360, 540, "ARISTÓTELES", int(56 * k) + 1, AMARELO)
        rotulo(d, 780, 1110, "TATO X VISÃO", int(48 * k) + 1, CIANO)


def n_nariz(d, img, t, T):
    """Você vê seu nariz o tempo todo: o cérebro apaga."""
    # visão de um olho: paisagem com nariz borrado na lateral
    d.rounded_rectangle([110, 560, 970, 1120], 60, fill=(120, 190, 240), outline=O, width=8)
    d.rectangle([118, 900, 962, 1112], fill=(90, 170, 90))
    d.ellipse([700, 620, 820, 740], fill=(255, 220, 80), outline=O, width=5)
    for i, x in enumerate((260, 420)):
        d.polygon([(x, 900), (x + 80, 760), (x + 160, 900)], fill=(60, 120, 60), outline=O)
    alfa = int(120 + 120 * (0.5 + 0.5 * math.sin(T * 2)))
    d.polygon([(118, 1112), (118, 700), (300, 1112)], fill=PELE + (alfa,), outline=O + (alfa,))
    k = k_(t)
    if k > 0.05:
        rotulo(d, 540, 520, "SEU NARIZ ESTÁ AÍ", int(54 * k) + 1, AMARELO)
        rotulo(d, 540, 1210, "O CÉREBRO APAGA", int(56 * k) + 1, VERDE)


# ---------------- montagem ----------------
def _v(x):
    return (x, R) if callable(x) else x


def item(n, nome, sub, fundo, abre, fatos, ficha, cap):
    vert_abre, fala_abre = abre
    va, ra = _v(vert_abre)
    va = sem_label(va)  # sem a instrução de baixo: a MAIA cobre a base do painel na cena "abre"
    cenas = [dict(tipo="abre", item=n, nome=nome, subtitulo=sub, vert=va, recorte=ra, fundo=fundo, fala=fala_abre, capitulo=cap)]
    for titulo, vert, f, fala in fatos:
        v, r = _v(vert)
        cenas.append(dict(tipo="fato", item=n, titulo=titulo, vert=v, recorte=r, fundo=f or fundo, fala=fala))
    num, titulo, vert, fala, extra = ficha
    v, r = _v(vert)
    cenas.append(dict(tipo="ficha", item=n, numero=num, titulo=titulo, vert=v, recorte=r, fundo=fundo, fala=fala, **extra))
    return cenas


HUM = ((60, 70, 140), (14, 16, 40))
PULSO = ((120, 70, 40), (38, 20, 10))
VOZ = ((40, 90, 120), (10, 25, 38))
MIRA = ((110, 50, 50), (35, 12, 12))
DEDO = ((60, 100, 60), (15, 30, 15))
COR = ((100, 60, 120), (28, 15, 35))
PE = ((40, 100, 100), (10, 30, 30))
CEGO = ((30, 50, 110), (8, 12, 38))
NARIZ = ((120, 60, 30), (40, 18, 8))
SALS = ((130, 40, 70), (35, 10, 20))
NOITE = ((25, 20, 70), (5, 5, 25))
AZUL2 = ((40, 60, 90), (10, 18, 35))

CENAS = [
    dict(tipo="abre", item=None, nome="10 TESTES PRA FAZER NO SEU CORPO AGORA", subtitulo="e o número 1 parece mágica",
         vert=sem_label(ds.g_teste, salsicha=True), recorte=R, fundo=NOITE, capitulo="Abertura",
         fala="Hoje você vai participar do vídeo. São dez testes pra fazer no seu próprio corpo, agora, sentado. "
              "Um deles te dá um nariz a mais. Outro faz uma bolinha sumir da tela. E o número um faz aparecer uma coisa flutuando na frente dos seus olhos."),
]

CENAS += item(10, "TAPA O NARIZ E CANTAROLA", "o som morre em segundos", HUM,
    (ct.g_teste, "Número dez, pra aquecer: tapa o nariz, fecha a boca e tenta cantarolar uma musiquinha. Vai, tenta."),
    [("O SOM MORRE EM SEGUNDOS", ct.c_travou, None,
      "Durou um ou dois segundos e o som morreu, né? É que esse hummm não sai pela boca. Ele sai pelo nariz. E com tudo fechado, o ar que vem dos pulmões não tem pra onde ir."),
     ("BECO SEM SAÍDA", ct.c_motivo, AZUL2,
      "As cordas vocais só vibram com ar passando por elas. Com o nariz tapado e a boca fechada, a pressão lá dentro sobe, o ar para, e sem ar andando não tem som. É um beco sem saída."),
     ("SEIOS DA FACE", n_seios, ((70, 50, 100), (20, 14, 32)),
      "Agora, o lado curioso de cantarolar com o nariz livre. O som faz o ar balançar dentro de umas cavidades ocas que você tem no rosto, os seios da face. E esse ar sai trocado pelo nariz."),
     ],
    (15, "VEZES MAIS ÓXIDO NÍTRICO", sem_label(ct.g_teste),
     "Um estudo na Suécia, em dois mil e dois, mediu: cantarolando, sai do nariz umas quinze vezes mais óxido nítrico, um gás que o próprio corpo produz ali dentro. Mas o próximo teste mostra uma peça que falta em muita gente. Talvez em você.",
     dict(sufixo="x")),
    "#10 Tapa o nariz e cantarola",
)

CENAS += item(9, "UM MÚSCULO QUE MUITA GENTE NÃO TEM", "olha o seu pulso", PULSO,
    (tp.g_teste, "Número nove: junta a ponta do polegar com a ponta do mindinho e dobra o pulso um pouquinho. Agora olha bem pro meio do seu pulso."),
    [("COM OU SEM TENDÃO", tp.c_compara, None,
      "Apareceu um tendão fininho, saltado bem no meio? Ele é de um músculo chamado palmar longo. Se não apareceu nada, calma: você só faz parte do grupo que nasceu sem ele."),
     ("1 EM CADA 7", tp.c_estepe, AZUL2,
      "Mais ou menos uma em cada sete pessoas não tem esse músculo. E ele não faz falta: a força da mão fica igualzinha. Por isso os cirurgiões usam esse tendão como peça de reposição. Um músculo estepe."),
     ("VAI PARAR NO COTOVELO", n_beisebol, ((40, 80, 60), (10, 25, 18)),
      "E o fato novo: arremessadores de beisebol que rompem um ligamento do cotovelo passam por uma cirurgia famosa. Muitas vezes, o médico tira esse tendão do pulso e usa ele pra montar um ligamento novo no cotovelo."),
     ],
    (2, "BRAÇOS PRA CONFERIR", sem_label(tp.g_teste),
     "E confere os dois braços: tem gente que tem o tendão de um lado e não tem do outro. Mas o próximo teste é com a sua voz, e ela vai mudar.",
     dict()),
    "#9 Um músculo que muita gente não tem",
)

CENAS += item(8, "TAPA OS OUVIDOS E FALA", "sua voz vai mudar", VOZ,
    (vo.g_tapa, "Número oito: tapa os dois ouvidos com os dedos e fala alguma coisa. Qualquer coisa. Fala oi."),
    [("VIBRA NO OSSO", vo.c_ossos, None,
      "Sua voz ficou mais alta e mais grossa, né? É que, quando você fala, o som não chega só pelo ar. Ele vibra pelos ossos da cabeça até o ouvido. Com os ouvidos tapados, essa vibração fica presa e parece maior."),
     ("A VOZ QUE OS OUTROS OUVEM", vo.c_gravacao, AZUL2,
      "E isso explica aquele susto de ouvir a própria voz gravada. O gravador só pega o som que vai pelo ar, sem a parte grave que chega pelos seus ossos. A gravação é a voz que os outros ouvem. A que você ouve, só você conhece."),
     ("SOM PELOS DENTES", n_beethoven, ((70, 50, 30), (22, 15, 8)),
      "E o fato novo: conta-se que Beethoven, quando foi ficando surdo, prendia uma haste de metal no piano e mordia a outra ponta. A vibração passava pelos dentes e pelos ossos até o ouvido, e ele conseguia sentir a música."),
     ],
    (200, "ANOS DEPOIS, VIROU FONE", sem_label(vo.g_tapa),
     "Uns duzentos anos depois, a mesma ideia virou fone de ouvido: tem fone que encosta no osso do rosto e deixa a orelha livre. Mas o próximo teste descobre qual dos seus olhos manda mais.",
     dict(prefixo="~")),
    "#8 Tapa os ouvidos e fala",
)

CENAS += item(7, "UM OLHO SEU É O CHEFE", "descubra qual", MIRA,
    (od.g_teste, "Número sete: estica o braço e mira o polegar em alguma coisa longe, tipo um relógio na parede. Agora fecha um olho, e depois o outro."),
    [("UM OLHO MANDA MAIS", od.c_pulou, None,
      "Com um olho, o polegar pula pro lado. Com o outro, ele fica parado em cima do alvo. O que fica parado é o seu olho dominante. Com os dois abertos, é ele que o cérebro escuta mais."),
     ("OLHO MANDÃO", od.c_chefe, AZUL2,
      "Em uns dois terços das pessoas, o chefe é o olho direito. O outro não fica à toa: ele ajuda a calcular a distância das coisas. Mas a mira, quem faz, é o dominante."),
     ("MIRA COM O CHEFE", n_mira, ((70, 40, 30), (22, 12, 8)),
      "E pra que serve saber isso? Arqueiros, atiradores esportivos e fotógrafos fazem exatamente esse teste, porque mirar com o olho dominante deixa a pontaria mais certa."),
     ],
    (9, "EM CADA 10 PESSOAS SÃO DESTRAS", sem_label(od.g_teste),
     "E aqui vem o curioso: umas nove em cada dez pessoas são destras, mas o olho direito manda em só uns dois terços. A conta não fecha, porque tem muito destro com o olho esquerdo no comando. Mas o próximo teste mostra um dedo seu que não tem independência.",
     dict()),
    "#7 Um olho seu é o chefe",
)

CENAS += item(6, "SEU ANELAR NÃO OBEDECE", "teste com a mão na mesa", DEDO,
    (da.g_teste, "Número seis: coloca a mão na mesa, dobra o dedo do meio embaixo da palma, e agora tenta levantar só o anelar."),
    [("AMARRADOS", da.c_tendao, None,
      "Não sobe, né? Os outros dedos levantam, mas o anelar fica grudado. É que, nas costas da mão, o tendão do anelar é preso ao tendão do dedo do meio por uma pontezinha de tecido. Com o do meio dobrado, ele segura o anelar."),
     ("MÚSCULO EXTRA", da.c_extra, AZUL2,
      "E o indicador e o mindinho têm vantagem: cada um tem um músculo extra só pra ele, que deixa levantar sozinho. O anelar não tem esse ajudante. Ele divide o trabalho com os vizinhos."),
     ("O MAIS PRESO", n_piano, ((60, 60, 80), (18, 18, 25)),
      "E o fato novo: quando cientistas mediram o quanto cada dedo consegue se mexer sem arrastar os outros, o anelar ficou entre os mais presos. Mexe o anelar, e os vizinhos vão junto. É por isso que pianistas passam anos treinando esse dedo."),
     ],
    (4, "DEDOS PUXADOS PELO MESMO MÚSCULO", sem_label(da.g_teste),
     "Um músculo só, lá no antebraço, puxa os quatro dedos ao mesmo tempo. Quem tem ajudante extra escapa. O anelar, coitado, fica preso na turma. Mas o próximo teste vai fazer o seu cérebro travar na frente de umas palavras.",
     dict()),
    "#6 Seu anelar não obedece",
)

CENAS += [dict(tipo="cta", titulo="SE INSCREVE NO CANAL!", subtitulo="a Maia posta curiosidade todo dia",
               fala="Se você está fazendo os testes junto, se inscreve no canal, que a Maia posta curiosidade todo dia. Agora vêm os cinco mais estranhos.")]

CENAS += item(5, "FALA A COR, NÃO A PALAVRA", "seu cérebro vai travar", COR,
    (st.g_cores, "Número cinco: olha as palavras na tela e fala em voz alta a cor de cada uma. Não o que está escrito. A cor. Vai, rápido."),
    [("LER É AUTOMÁTICO", st.c_trava, None,
      "Travou, né? Você queria dizer a cor, mas a boca quase falou a palavra. É que, pra quem sabe ler, ler é automático. O cérebro lê antes de você mandar, e essa leitura atropela a cor."),
     ("EFEITO STROOP", st.c_stroop, AZUL2,
      "Isso tem nome: efeito Stroop, por causa do psicólogo americano John Ridley Stroop, que publicou o teste em mil novecentos e trinta e cinco. Quando a cor e a palavra brigam, todo mundo fica mais lento e erra mais."),
     ("QUEM NÃO LÊ, NÃO TRAVA", n_crianca, ((40, 70, 90), (10, 20, 28)),
      "E o fato novo: uma criança que ainda não aprendeu a ler faz esse teste sem travar. O efeito aparece justamente quando a leitura vira automática, nos primeiros anos de escola. Ou seja: quanto melhor você lê, mais esse teste te pega."),
     ],
    (90, "ANOS E O CÉREBRO AINDA TRAVA", sem_label(st.g_cores),
     "São mais de noventa anos, e o teste virou um dos mais famosos da psicologia. E o próprio Stroop mal aproveitou a fama: pouco depois, largou a pesquisa e passou a vida dando aula de Bíblia numa faculdade no Tennessee. Mas o próximo teste é com o seu pé, e ele vai te desobedecer.",
     dict(prefixo="+")),
    "#5 Fala a cor, não a palavra",
)

CENAS += item(4, "SEU PÉ VAI TE DESOBEDECER", "gira o pé e desenha um 6", PE,
    (ps.g_teste, "Número quatro, e pra esse você precisa estar sentado: gira o pé direito em círculo, no sentido do relógio. E, ao mesmo tempo, desenha um seis no ar com a mão direita."),
    [("O PÉ VIROU SOZINHO", ps.c_virou, None,
      "E aí? O pé trocou de sentido sozinho, né? Na hora em que a mão faz a curva do seis, o pé começa a girar pro outro lado, seguindo a mão."),
     ("MESMO LADO, MESMO SENTIDO", ps.c_motivo, AZUL2,
      "Isso acontece porque o sistema nervoso gosta de mexer a mão e o pé do mesmo lado juntos, no mesmo sentido. O seis é desenhado girando ao contrário do relógio. Então o pé é puxado pra acompanhar a mão."),
     ("COM A OUTRA MÃO, FUNCIONA", n_esquerda, ((30, 70, 90), (8, 20, 28)),
      "E o fato novo, pra você testar de novo: desenha o seis com a mão esquerda, girando o pé direito. Fica bem mais fácil. Pesquisadores italianos mostraram, em mil novecentos e oitenta e dois, que essa amarração é muito mais forte entre mão e pé do mesmo lado do corpo."),
     ],
    (2, "LADOS DO CÉREBRO, UM PRA CADA LADO DO CORPO", sem_label(ps.g_teste),
     "E tem um detalhe: a mão direita e o pé direito recebem ordens do mesmo lado do cérebro, o esquerdo. Talvez por isso seja tão difícil separar os dois. Mas o próximo teste vai fazer uma coisa sumir bem na frente dos seus olhos.",
     dict()),
    "#4 Seu pé vai te desobedecer",
)

CENAS += item(3, "UMA BOLINHA VAI SUMIR", "existe um buraco no seu olho", CEGO,
    (pc.g_teste, "Número três: fecha o olho esquerdo, olha fixo pro X com o olho direito, e vai chegando o rosto devagar perto da tela."),
    [("A BOLINHA SOME", pc.c_some, None,
      "Em algum ponto, a bolinha simplesmente some! E volta quando você chega mais perto ou se afasta. Se não deu, tenta de novo, bem devagar, sem tirar o olho do X."),
     ("O CÉREBRO TAPA O BURACO", pc.c_buraco, AZUL2,
      "Nesse momento, a imagem da bolinha caiu no ponto do fundo do olho onde sai o nervo óptico. Ali não tem nenhum sensor de luz. É um buraco de verdade na sua visão, e o cérebro tapa ele com o que tem em volta."),
     ("O POLVO NÃO TEM", n_polvo, ((80, 40, 70), (25, 12, 22)),
      "E o fato novo: o polvo não tem ponto cego. No olho dele, os fios do nervo saem por trás da retina, e não pela frente como no nosso. Então não precisa abrir buraco nenhum. Nesse quesito, o olho do polvo ganha do seu."),
     ],
    (15, "GRAUS PRO LADO DO CENTRO", sem_label(pc.g_teste),
     "O ponto cego fica uns quinze graus pro lado do centro da visão. Quem descobriu foi um francês, Edme Mariotte, nos anos de mil seiscentos e sessenta, e ele mostrava o truque pra nobreza da época. Mas o próximo teste faz você ganhar um nariz a mais.",
     dict(sufixo="°")),
    "#3 Uma bolinha vai sumir",
)

CENAS += item(2, "VOCÊ VAI GANHAR UM NARIZ", "cruza os dedos", NARIZ,
    (dn.g_teste, "Número dois: cruza o dedo do meio por cima do indicador, e esfrega de leve a ponta do nariz, bem no meio, entre as duas pontas dos dedos."),
    [("DOIS NARIZES", dn.c_dois, None,
      "Parece que você tem dois narizes, né? Uma sensação estranhíssima. E funciona com uma bolinha também: de olhos fechados, você jura que está segurando duas."),
     ("CÉREBRO TEIMOSO", dn.c_motivo, AZUL2,
      "Com os dedos cruzados, o nariz encosta em dois lados dos dedos que normalmente nunca tocam juntos uma coisa só. O cérebro aprendeu que, se esses dois lados sentem algo, são dois objetos. É a ilusão de Aristóteles, e o cérebro não muda de ideia."),
     ("TATO X VISÃO", n_aristoteles, ((70, 60, 40), (22, 18, 10)),
      "E o fato novo: o filósofo grego Aristóteles já escrevia sobre isso há mais de dois mil e trezentos anos. Ele notou que, de dedos cruzados, uma coisa só parece duas, mas que os olhos desmentem o tato."),
     ],
    (2300, "ANOS E O CÉREBRO AINDA CAI", sem_label(dn.g_teste),
     "Mais de dois mil e trezentos anos, e o cérebro humano continua caindo no mesmo truque. E agora, o número um. Ele faz um pedaço de dedo aparecer flutuando no ar.",
     dict(prefixo="+")),
    "#2 Você vai ganhar um nariz",
)

CENAS += item(1, "UMA SALSICHA DE DEDO FLUTUANDO", "o número 1 parece mágica", SALS,
    (ds.g_teste, "Número um: encosta as pontas dos dois indicadores, na altura dos olhos, um palmo na frente do rosto. Agora olha pra longe, passando pelos dedos."),
    [("DEDO FLUTUANDO", ds.c_salsicha, None,
      "Apareceu? Uma salsicha de dedo, flutuando no meio do ar, entre as duas pontas! Agora afasta os dedos um pouquinho. A salsicha continua lá, voando sozinha."),
     ("2 IMAGENS", ds.c_olhos, AZUL2,
      "O segredo é que cada olho vê os seus dedos de um ângulo diferente. Quando você olha pra longe, o cérebro recebe duas imagens dos dedos e sobrepõe as pontas. O pedaço que sobra no meio vira a salsicha."),
     ("VOCÊ VÊ SEU NARIZ", n_nariz, ((40, 80, 110), (10, 24, 35)),
      "E o bônus: você está vendo o seu nariz agora mesmo. Fecha um olho e repara no canto: lá está ele. Ele aparece pros dois olhos o tempo todo, mas o cérebro apaga ele da imagem, porque não é novidade."),
     ],
    (2, "OLHOS, UMA IMAGEM SÓ", sem_label(ds.g_teste, salsicha=True),
     "Dois olhos, duas imagens diferentes, e o cérebro monta uma só, o dia inteiro, sem você perceber. A salsicha de dedo é só o dia em que a montagem aparece.",
     dict()),
    "#1 Uma salsicha de dedo flutuando",
)

CENAS += [
    dict(tipo="cta", titulo="QUAL TE PEGOU?", subtitulo="Comenta o seu top 1", capitulo="Fechamento",
         fala="E aí, qual desses dez testes te pegou mais? Comenta o seu top um. E se algum não funcionou com você, conta também. Se inscreve no canal, que a Maia posta curiosidade todo dia, e domingo que vem tem outro vídeo longo!"),
]

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--folha":
        ini = int(sys.argv[3]) if len(sys.argv) > 3 else 0
        tot, durs = folha(CENAS, sys.argv[2], inicio=ini, n=12)
        print("total", round(tot, 1), "s", durs)
    else:
        tot, caps = render_longo(CENAS, sys.argv[1] if len(sys.argv) > 1 else "longo.mp4")
        print("duração:", round(tot, 1))
        for s, txt in caps:
            print(f"{int(s // 60):02d}:{int(s % 60):02d} {txt}")
