"""VÍDEO LONGO (16:9): 10 bichos com SUPERPODERES — adivinha antes da Maia (série Bichos Insanos, formato "ADIVINHA").
Parte dos Shorts "Adivinha" (A ou B) de 17–26/12 com roteiro NOVO: cada item abre com a pergunta A ou B, aprofunda os
2 fatos do Short e traz 1 fato NOVO com desenho novo ("n_*") + ficha com número. Não repete o longo de 22/11.
Voz: Kokoro pf_dora (MAIA_VOZ="kokoro:pf_dora@pt-br").
Fatos novos (fontes):
 - castor: maior represa, ~800 m, Parque Nacional Wood Buffalo, Canadá, vista em imagens de satélite (Parks Canada; NBC 2010).
 - urso-polar: ursa nadou 687 km em 9 dias sem parar e perdeu 22% do peso (Durner et al., USGS, Polar Biology 2011).
 - lontra-marinha: 850 mil a 1 milhão de pelos por polegada² (pelo mais denso dos mamíferos); come 25–30% do peso por
   dia; usa a mesma pedra por vários mergulhos (National Park Service, "Sea Otter").
 - monarca: mais de 3.000 milhas (~4.800 km) até o México; "super geração" vive até 8 meses, as outras 5–7 semanas
   (National Geographic, "Monarch butterflies migrate 3,000 miles").
 - rena: tendões dos pés estalam sobre ossos sesamoides ao andar, ajuda a manada em neblina (Ohio State Univ.; The Nature
   Conservancy 2019); nariz esfria o ar expirado em ~70 °F (~39 °C) (The Nature Conservancy 2019).
 - golfinho: Bailey reconheceu o assobio de Allie mais de 20 anos depois; memória social mais longa fora dos humanos
   (Bruck, Proc. R. Soc. B 2013; NPR; UChicago News).
 - cachalote: clique de 236 dB, o som animal mais alto; ouvido a dezenas de km (Guinness World Records).
 - tartaruga-do-rio-Fitzroy: duas bolsas cloacais com papilas muito vascularizadas; até 3 semanas submersa
   (Wikipedia "Fitzroy River turtle", com base em Gordos et al.).
 - cavalo-marinho: casais começam cada manhã com dança de saudação, mudam de cor e enrolam os rabos
   (University of British Columbia / Project Seahorse, Amanda Vincent, 2025).
 - lapa: dentes de proteína + nanofibras de goethita (mineral de ferro), até 6,5 GPa x Kevlar 3–3,5 (National Geographic
   2015); fio do tamanho de um espaguete aguentaria ~1.500 kg (Live Science 2015, Asa Barber).
Uso: python3 video_longo_bichos_superpoderes.py saida.mp4 | folha: ... --folha f.jpg [inicio]
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from motor_longo import render_longo, folha
from motor import pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_braco_sobe import membro
import video_castor as ca, video_urso_polar as ur, video_lontra as lo, video_borboleta as bo, video_rena as re_
import video_golfinho as go, video_cachalote as cc, video_tartaruga as ta, video_cavalo_marinho_p1 as cm, video_lapa as la

R = (455, 1290)  # corta a etiqueta da série e o selo "SEGUE A MAIA +" dos Shorts
BRANCO = (255, 255, 255)
VERDE = (150, 255, 170)
ROSA = (255, 150, 170)


def k_(t, ini=0.3):
    return pop(min(1, max(0, t - ini) / 0.5))


def rot(d, x, y, s, tam, cor, t, ini=0.3, **kw):
    k = k_(t, ini)
    if k > 0.05: rotulo(d, x, y, s, int(tam * k) + 1, cor, **kw)


def sem_label(f, **kw):
    return lambda d, img, t, T: f(d, img, t, T, label=False, **kw)


def el(d, cx, cy, rx, ry, cor, w=7):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=O if w else None, width=w)


def ondas(d, y, T, cor, cor2=(190, 235, 255)):
    d.rectangle([0, y, 1080, 1300], fill=cor)
    pts = [(x, y + 10 * math.sin(x / 70 + T * 2)) for x in range(0, 1081, 20)]
    d.line(pts, fill=cor2, width=8)


# ---------------- desenhos novos (verticais, área útil y 470–1280) ----------------
def n_represa(d, img, t, T):
    """Vista de satélite: lago, a represa comprida em curva e um castorzinho pra escala."""
    d.rectangle([0, 455, 1080, 1300], fill=(70, 120, 60))
    for i in range(14):  # copas de árvores vistas de cima
        x, y = (i * 173) % 1080, 500 + (i * 97) % 760
        el(d, x, y, 46, 40, (45, 95, 45), 0)
    d.polygon([(0, 560), (300, 520), (640, 560), (960, 520), (1080, 560), (1080, 860), (0, 860)], fill=(40, 110, 170))
    prog = ease(min(1, t / 2.2))
    pts = [(60 + 960 * v / 20, 870 + 60 * math.sin(v / 20 * math.pi)) for v in range(21)]
    n = max(2, int(prog * 21))
    d.line(pts[:n], fill=O, width=46, joint="curve"); d.line(pts[:n], fill=(150, 105, 60), width=30, joint="curve")
    d.rectangle([0, 905, 1080, 1300], fill=(85, 135, 70))
    pts2 = [(p[0], p[1] + 34) for p in pts]
    d.line(pts2, fill=(60, 100, 50), width=10)
    ca.castor(d, 870, 1130, .38, T, lado=-1)
    rot(d, 540, 520, "CANADÁ", 56, BRANCO, t, .2)
    rot(d, 540, 1000, "QUASE 800 METROS", 60, AMARELO, t, 1.6)
    rot(d, 400, 1235, "VISTA DO ESPAÇO!", 54, CIANO, t, 2.8)
    # mira de satélite piscando
    if int(T * 2) % 2:
        d.rectangle([40, 470, 140, 500], outline=CIANO, width=5)


def n_nado(d, img, t, T):
    """Ursa nadando no mar aberto, com o rastro de GPS e o contador de dias."""
    d.rectangle([0, 455, 1080, 1300], fill=(30, 100, 160))
    for i in range(8):
        x = (i * 160 + T * 50) % 1200 - 60
        d.arc([x, 700 + (i % 3) * 140, x + 110, 740 + (i % 3) * 140], 200, 340, fill=(150, 210, 240), width=7)
    # rastro de GPS
    pts = [(60 + 700 * v / 30, 1180 - 260 * v / 30 + 30 * math.sin(v / 3)) for v in range(31)]
    n = max(2, int(ease(min(1, t / 3)) * 31))
    for p in pts[:n:2]:
        d.ellipse([p[0] - 9, p[1] - 9, p[0] + 9, p[1] + 9], fill=AMARELO, outline=O, width=3)
    hx, hy = pts[n - 1]
    # urso nadando: só a cabeça e o dorso fora d'água
    bx, by = hx + 120, hy - 70 + 6 * math.sin(T * 3)
    el(d, bx - 90, by + 40, 150, 50, ur.PELO, 8)
    ur.cara_urso(d, bx + 40, by - 10, .55, T)
    d.line([(bx - 240, by + 80), (bx + 140, by + 80)], fill=(150, 210, 240), width=10)
    dias = min(9, int(1 + 8 * ease(min(1, max(0, t - .5) / 3.5))))
    rot(d, 540, 540, f"DIA {dias}", 70, BRANCO, t, .2)
    rot(d, 540, 625, "SEM PARAR!", 56, AMARELO, t, 2.4)
    rot(d, 760, 1235, "GPS NA COLEIRA", 46, CIANO, t, 1.0)


def n_pelo(d, img, t, T):
    """Um selo gigante na pele da lontra, cheio de pelinhos, e um contador até 1 milhão."""
    d.rectangle([0, 455, 1080, 1300], fill=(40, 120, 170))
    cx, cy, L = 540, 890, 300
    # serrilhado do selo
    d.rectangle([cx - L, cy - L + 20, cx + L, cy + L - 20], fill=(250, 245, 230), outline=O, width=8)
    for k in range(13):
        for x, y in ((cx - L + k * 50, cy - L + 20), (cx - L + k * 50, cy + L - 20)):
            d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=(40, 120, 170))
    d.rectangle([cx - L + 40, cy - L + 60, cx + L - 40, cy + L - 60], fill=lo.PELO2, outline=O, width=6)
    prog = ease(min(1, t / 2.5))
    nn = int(260 * prog)
    for i in range(nn):
        x = cx - L + 50 + (i * 37) % (2 * L - 100)
        y = cy - L + 80 + (i * 53) % (2 * L - 150)
        dx = 10 * math.sin(T * 2 + i)
        d.line([(x, y + 30), (x + dx, y)], fill=lo.PELO if i % 2 else (160, 115, 75), width=5)
    v = int(1_000_000 * prog)
    rot(d, 540, 520, "TAMANHO DE UM SELO", 54, BRANCO, t, .2)
    rotulo(d, 540, 1235, f"{v:,}".replace(",", ".") + " PELOS", 58, AMARELO, traduzir=False)


def mapa_america(d):
    d.rectangle([0, 455, 1080, 1300], fill=(40, 110, 180))
    terra = [(80, 470), (1000, 470), (980, 700), (860, 820), (780, 900), (700, 1000), (650, 1120), (560, 1210),
             (470, 1260), (430, 1180), (380, 1080), (300, 960), (200, 820), (120, 650)]
    d.polygon(terra, fill=(120, 175, 90), outline=O, width=8)
    d.line([(160, 700), (960, 700)], fill=(90, 140, 70), width=6)  # fronteira Canadá/EUA
    d.line([(330, 1000), (720, 990)], fill=(90, 140, 70), width=6)  # fronteira EUA/México


def n_monarca(d, img, t, T):
    """Mapa: borboletas monarcas voando do Canadá até as montanhas do México."""
    mapa_america(d)
    rotulo(d, 600, 590, "CANADÁ", 50, BRANCO)
    rotulo(d, 300, 1150, "MÉXICO", 50, BRANCO)
    pts = [(760, 640), (720, 760), (640, 880), (560, 990), (500, 1080)]
    d.line(pts, fill=AMARELO, width=10, joint="curve")
    prog = ease(min(1, t / 3.2))
    for j in range(3):
        u = (prog - j * .12)
        if u <= 0: continue
        u = min(1, u)
        i = min(3, int(u * 4)); f = u * 4 - i
        x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f + j * 40
        y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
        bo.borboleta(d, x, y, .32, T + j, voa=True)
    el(d, 500, 1090, 26, 26, (255, 120, 40), 6)
    rot(d, 760, 1230, "+ DE 4.800 KM", 60, AMARELO, t, 2.2)


def n_estalo(d, img, t, T):
    """Manada de renas na neblina; os pés fazem CLIC."""
    d.rectangle([0, 455, 1080, 1300], fill=(170, 185, 205))
    d.rectangle([0, 1080, 1080, 1300], fill=re_.NEVE)
    for i, (x, s) in enumerate(((290, .55), (760, .55))):
        re_.rena(d, x, 900 + i * 20, s, T + i, olho=re_.AZUL, lado=1)
    for k in range(4):  # neblina por cima
        y = 620 + k * 140; x = (T * 40 + k * 260) % 1400 - 300
        d.ellipse([x, y, x + 520, y + 110], fill=(225, 232, 242, 150))
    for j, (x, y) in enumerate(((210, 1070), (360, 1080), (680, 1090), (830, 1100))):
        if int(T * 3 + j) % 2:
            rotulo(d, x, y - 40, "CLIC!", 40, AMARELO, traduzir=False)
    rot(d, 540, 520, "NEBLINA", 56, (60, 70, 100), t, .2)
    rot(d, 540, 1235, "TENDÕES DOS PÉS", 56, AMARELO, t, 1.8)


def n_memoria(d, img, t, T):
    """Alto-falante debaixo d'água toca o assobio da amiga; a golfinha nada até ele."""
    d.rectangle([0, 455, 1080, 1300], fill=go.MAR1)
    d.rectangle([0, 1180, 1080, 1300], fill=(200, 180, 120))
    # alto-falante
    d.rounded_rectangle([830, 820, 980, 1000], 20, fill=(60, 60, 80), outline=O, width=8)
    el(d, 905, 910, 50, 50, (150, 150, 170), 7)
    d.line([(905, 1000), (905, 1180)], fill=O, width=10)
    for i in range(3):
        u = (T * .8 + i / 3) % 1; r = 60 + 160 * u
        d.arc([905 - r, 910 - r, 905 + r, 910 + r], 140, 220, fill=(255, 255, 255), width=6)
    k = ease(min(1, t / 3))
    go.golfinho(d, 260 + 260 * k, 900, .9, T, lado=1, boca=t > 2.6)
    rot(d, 700, 620, "ALLIE?", 64, AMARELO, t, .5)
    rot(d, 540, 1235, "LEMBROU DEPOIS DE 20 ANOS!", 48, BRANCO, t, 2.6)


def n_clique(d, img, t, T):
    """Cachalote soltando cliques: ondas de som saindo da cabeça."""
    d.rectangle([0, 455, 1080, 1300], fill=cc.MAR2)
    cc.cachalote(d, 360, 900, .75, T)
    for i in range(4):
        u = (T * .7 + i / 4) % 1; r = 60 + 380 * u
        cor = (255, 240, 120) if i % 2 else (255, 255, 255)
        d.arc([600 - r, 880 - r, 600 + r, 880 + r], -45, 45, fill=cor, width=max(6, int(16 * (1 - u))))
    if int(T * 4) % 2: rotulo(d, 860, 640, "CLIC!", 80, AMARELO, traduzir=False)
    rot(d, 540, 1235, "O SOM MAIS ALTO DE UM BICHO", 46, BRANCO, t, 1.2)


def n_bolsas(d, img, t, T):
    """Corte do bumbum da tartaruga: duas bolsas com franjinhas, água entrando e saindo."""
    d.rectangle([0, 455, 1080, 1300], fill=(20, 80, 100))
    d.ellipse([140, 560, 940, 1180], fill=ta.CASCO, outline=O, width=10)
    d.ellipse([200, 620, 880, 1120], fill=(240, 200, 180), outline=O, width=7)
    for cx in (390, 690):
        el(d, cx, 860, 130, 170, (230, 120, 130), 8)
        for k in range(10):  # papilas
            a = k / 10 * 2 * math.pi + T * .5
            x0, y0 = cx + math.cos(a) * 110, 860 + math.sin(a) * 150
            x1, y1 = cx + math.cos(a) * 60, 860 + math.sin(a) * 85
            d.line([(x0, y0), (x1, y1)], fill=(200, 40, 70), width=9)
    # canal e bolhas de água
    d.line([(540, 1180), (540, 1000)], fill=(80, 180, 220), width=24)
    for i in range(4):
        u = (T * .8 + i / 4) % 1
        y = 1260 - u * 280
        d.ellipse([530 - 12, y - 12, 530 + 12, y + 12], outline=(220, 245, 255), width=5)
    rot(d, 540, 520, "2 BOLSAS", 60, BRANCO, t, .2)
    rot(d, 540, 1235, "QUASE UMA GUELRA!", 56, AMARELO, t, 2.0)


def n_danca(d, img, t, T):
    """Casal de cavalos-marinhos dançando de manhã, mudando de cor, rabinhos enrolados."""
    d.rectangle([0, 455, 1080, 1300], fill=cm.MAR1)
    sol = 560 + 30 * math.sin(T)
    el(d, 900, sol, 70, 70, (255, 230, 120), 0)
    cm.algas(d, T)
    u = .5 + .5 * math.sin(T * 1.5)
    c1 = tuple(int(cm.LAR[i] + ((250, 220, 90)[i] - cm.LAR[i]) * u) for i in range(3))
    c2 = tuple(int((200, 120, 200)[i] + ((255, 170, 220)[i] - (200, 120, 200)[i]) * u) for i in range(3))
    dy = 20 * math.sin(T * 1.5)
    cm.cavalo_marinho(d, 380, 850 + dy, .8, T, lado=1, cor=c1)
    cm.cavalo_marinho(d, 700, 850 + dy, .8, T, lado=-1, cor=c2, cor2=(170, 90, 170))
    rot(d, 540, 540, "BOM DIA!", 64, AMARELO, t, .3)
    rot(d, 540, 1235, "TODA MANHÃ", 56, BRANCO, t, 2.0)


def n_goethita(d, img, t, T):
    """Zoom no dentinho da lapa: fibras de ferro dentro de proteína."""
    d.rectangle([0, 455, 1080, 1300], fill=(30, 30, 50))
    # lupa
    el(d, 540, 880, 330, 330, (60, 50, 60), 14)
    d.ellipse([230, 570, 850, 1190], fill=(250, 220, 200))
    for i in range(16):
        y = 620 + i * 36
        w = math.sqrt(max(0, 300 ** 2 - (y - 880) ** 2))
        d.line([(540 - w + 10, y), (540 + w - 10, y + 8 * math.sin(T + i))], fill=(170, 80, 40), width=12)
    brilhos(d, 540, 880, 250, T, n=8)
    rot(d, 540, 520, "MINERAL DE FERRO", 56, AMARELO, t, .3)
    rot(d, 540, 1240, "QUASE 2 VEZES O KEVLAR", 50, BRANCO, t, 2.4)


def n_espaguete(d, img, t, T):
    """Um carro pendurado num fio de espaguete."""
    d.rectangle([0, 455, 1080, 1300], fill=(240, 220, 170))
    d.rectangle([0, 470, 1080, 520], fill=(110, 90, 70))
    d.line([(540, 520), (540, 860)], fill=O, width=16); d.line([(540, 520), (540, 860)], fill=(250, 210, 110), width=9)
    bal = 10 * math.sin(T * 1.6)
    cx, cy = 540 + bal, 990
    d.rounded_rectangle([cx - 300, cy - 60, cx + 300, cy + 100], 40, fill=(230, 60, 60), outline=O, width=9)
    d.polygon([(cx - 170, cy - 60), (cx - 100, cy - 150), (cx + 120, cy - 150), (cx + 190, cy - 60)], fill=(230, 60, 60), outline=O)
    d.polygon([(cx - 140, cy - 65), (cx - 90, cy - 130), (cx + 10, cy - 130), (cx + 10, cy - 65)], fill=(180, 220, 250))
    for x in (-170, 170):
        el(d, cx + x, cy + 110, 60, 60, (40, 40, 50), 8); el(d, cx + x, cy + 110, 24, 24, (180, 180, 190), 0)
    d.line([(540, 860), (cx, cy - 150)], fill=(250, 210, 110), width=9)
    rotulo(d, 820, 680, "ESPAGUETE", 46, (200, 120, 30))
    rot(d, 540, 1235, "1.500 KG!", 70, (200, 40, 40), t, 1.0)


def abertura(d, img, t, T):
    """Abertura: troca de pergunta "A ou B" a cada ~2,2 s."""
    gs = [ta.g_adivinha, cm.g_adivinha, la.g_adivinha, go.g_adivinha, ur.g_adivinha, lo.g_adivinha]
    gs[int(t / 2.2) % len(gs)](d, img, t % 2.2, T, label=False)


# ---------------- roteiro ----------------
def item(n, nome, fundo, abre, fatos, ficha, cap):
    vert_abre, fala_abre = abre
    cenas = [dict(tipo="abre", item=n, nome=nome, subtitulo="adivinha: A ou B?", vert=vert_abre, fundo=fundo,
                  recorte=R, fala=fala_abre, capitulo=cap)]
    for titulo, vert, f, fala in fatos:
        cenas.append(dict(tipo="fato", item=n, titulo=titulo, vert=vert, fundo=f or fundo, recorte=R, fala=fala))
    num, titulo, vert, fala, extra = ficha
    cenas.append(dict(tipo="ficha", item=n, numero=num, titulo=titulo, vert=vert, fundo=fundo, recorte=R, fala=fala, **extra))
    return cenas


NOITE = ((30, 40, 100), (8, 10, 35))

CENAS = [
    dict(tipo="abre", item=None, nome="10 BICHOS COM SUPERPODERES", subtitulo="adivinha antes da Maia!",
         vert=abertura, fundo=NOITE, recorte=R, capitulo="Abertura",
         fala="Um bicho que respira pelo bumbum. Um pai que fica grávido. E um dente mais forte que teia de aranha. "
              "Hoje são dez bichos com superpoderes, do menos ao mais absurdo. Em cada um, eu te dou duas opções: tenta acertar antes de mim. "
              "E o número um aguenta o peso de um carro."),
]

CENAS += item(10, "DENTE COR DE LARANJA", (ca.F1, ca.F2),
    (ca.g_adivinha,
     "Número dez, pra esquentar. Qual desses dois roedores tem os dentes da frente cor de laranja? A, ou B? Pensa rápido."),
    [("É O A: O CASTOR!", ca.c_resposta, None,
      "É o A, o castor! E não é sujeira. O esmalte da frente dos dentes dele tem ferro, e o ferro deixa o dente laranja e mais duro. "
      "É assim que ele derruba árvore só roendo. E os dentes nunca param de crescer."),
     ("BOCA DE ZÍPER", ca.c_mergulho, None,
      "Agora repara no truque. Debaixo d'água, o castor fecha os lábios por trás dos dentes da frente. Os dentões ficam pra fora, roendo o galho, "
      "e a boca fica fechada. Assim ele trabalha no fundo do rio sem engolir água."),
     ("A MAIOR REPRESA", n_represa, ((70, 120, 60), (20, 45, 20)),
      "E com esses dentes, as famílias de castores constroem represas. A maior que se conhece fica num parque nacional do Canadá, "
      "e foi encontrada em imagens de satélite. Ela é tão grande que dá pra ver do espaço."),
     ],
    (800, "DE GALHO E LAMA", n_represa,
     "São quase oitocentos metros de ponta a ponta, uns sete campos de futebol enfileirados, feitos de galho e lama. "
     "Mas o próximo bicho esconde um segredo debaixo do pelo.",
     dict(prefixo="~", sufixo=" m")),
    "#10 Dente cor de laranja",
)

CENAS += item(9, "PRETO POR BAIXO DO BRANCO", (ur.G1, ur.G2),
    (ur.g_adivinha, "Número nove. Qual desses bichos branquinhos é preto por baixo do pelo? A, ou B?"),
    [("É O B: O URSO-POLAR!", ur.c_pele, None,
      "É o B, o urso-polar! Debaixo do pelo, a pele dele é pretinha. Os filhotes nascem com a pele rosada, e ela escurece nos primeiros meses. "
      "E dá pra ver esse preto sem raspar nada: olha o focinho dele."),
     ("PELO DE CANUDINHO", ur.c_pelo, ((120, 60, 80), (40, 15, 30)),
      "E o pelo nem é branco. Cada fio é transparente e oco por dentro, feito um canudinho. A luz entra, bate pra lá e pra cá, e se espalha. "
      "É isso que faz o urso parecer branco, igual à neve, que também é feita de gelo transparente."),
     ("NADADOR DE MARATONA", n_nado, ((30, 100, 160), (8, 30, 60)),
      "Mas tem um superpoder que pouca gente conhece: a natação. Cientistas puseram uma coleira com GPS numa ursa, no mar ao norte do Alasca. "
      "E ela nadou nove dias seguidos, sem parar."),
     ],
    (687, "NADANDO SEM PARAR", n_nado,
     "Foram seiscentos e oitenta e sete quilômetros, mais do que de São Paulo ao Rio de Janeiro e ainda metade da volta. "
     "Ela perdeu mais de um quinto do peso. Mas o próximo bicho é o mais fofo da lista, e tem um bolso.",
     dict(sufixo=" km")),
    "#9 Preto por baixo do branco",
)

CENAS += item(8, "BOLSO DEBAIXO DO BRAÇO", (lo.G1, lo.G2),
    (lo.g_adivinha, "Número oito. Qual desses bichos tem um bolso debaixo do braço? A, ou B? Cuidado com a pegadinha."),
    [("É O B: A LONTRA-MARINHA!", lo.c_bolso, None,
      "É o B, a lontra-marinha! O canguru tem bolsa, mas é na barriga, e é pro filhote. A lontra tem uma dobra de pele solta debaixo do braço. "
      "Ali ela guarda a comida e uma pedra favorita. Boiando de barriga pra cima, ela bate a concha na pedra até quebrar. Toc, toc!"),
     ("COBERTOR DE MAR", lo.c_alga, ((30, 90, 140), (10, 30, 60)),
      "Pra dormir sem sair boiando pelo mar, as lontras se enrolam nas algas, que ficam presas no fundo. A alga vira uma âncora. "
      "Às vezes várias dormem juntinhas, como uma jangada."),
     ("O PELO MAIS DENSO", n_pelo, ((40, 120, 170), (10, 40, 70)),
      "E o segredo pra aguentar a água gelada é o pelo. A lontra-marinha tem o pelo mais denso de todos os mamíferos: "
      "num pedacinho de pele do tamanho de um selo, cabem até um milhão de fios."),
     ],
    (25, "DO PESO EM COMIDA, POR DIA", sem_label(lo.g_adivinha),
     "Manter esse corpo quentinho gasta muita energia: um adulto pode comer um quarto do próprio peso num dia só. "
     "Seria como você comer uns quinze quilos de comida. Mas o próximo bicho prova a comida com o pé.",
     dict(sufixo="%")),
    "#8 Bolso debaixo do braço",
)

CENAS += item(7, "SENTE O GOSTO COM OS PÉS", (bo.G1, bo.G2),
    (bo.g_adivinha, "Número sete. Qual desses bichos sente o gosto das coisas com os pés? A, ou B?"),
    [("É O A: A BORBOLETA!", bo.c_pes, None,
      "É o A, a borboleta! Ela tem sensores de gosto nas patinhas. Quando pousa numa folha, já sabe se aquela planta serve pra pôr os ovos, "
      "e se as lagartas vão ter o que comer quando nascerem. Pisou, provou."),
     ("LANCHE DE LÁGRIMA", bo.c_lagrima, ((40, 130, 160), (10, 40, 60)),
      "E na Amazônia peruana, borboletas foram filmadas bebendo lágrima de tartaruga. Tem motivo: o néctar das flores quase não tem sal, e a lágrima tem. "
      "E a tartaruga nem liga."),
     ("VIAGEM GIGANTE", n_monarca, ((40, 110, 180), (10, 35, 70)),
      "E tem uma borboleta campeã de viagem: a monarca. No outono, ela sai do Canadá e dos Estados Unidos e voa até as montanhas do México. "
      "São mais de quatro mil e oitocentos quilômetros, com asas de papel."),
     ],
    (8, "MESES DE VIDA", n_monarca,
     "E o mais louco: as monarcas comuns vivem umas cinco a sete semanas. Mas a geração que faz essa viagem vive até oito meses. "
     "É uma super geração. Mas o próximo bicho tem um olho que muda de cor.",
     dict(prefixo="até ")),
    "#7 Sente o gosto com os pés",
)

CENAS += item(6, "OLHO QUE MUDA DE COR", (re_.F1, re_.F2),
    (re_.g_adivinha, "Número seis. Qual desses bichos do frio tem o olho que muda de cor no inverno? A, ou B?"),
    [("É O A: A RENA!", re_.c_resposta, None,
      "É o A, a rena! No fundo do olho ela tem uma camada que reflete a luz, tipo um espelho. No verão, essa camada é dourada. "
      "No inverno do Ártico, quando quase não tem sol, ela fica azul, e esse azul ajuda a enxergar na penumbra."),
     ("VISÃO ULTRAVIOLETA", re_.c_uv, None,
      "E ela vê ultravioleta, uma luz que a gente não enxerga. A neve reflete o ultravioleta, mas o líquen, que é a comida dela, absorve. "
      "Então, pra rena, o líquen aparece como manchas escuras na neve. Fica fácil achar o almoço."),
     ("PÉS QUE FAZEM CLIQUE", n_estalo, ((170, 185, 205), (60, 70, 100)),
      "E uma manada de renas andando faz um barulho estranho: clique, clique, clique. São os tendões dos pés estalando por cima de uns ossinhos, a cada passo. "
      "Os cientistas acham que esse som ajuda o grupo a ficar junto quando a neblina não deixa ver nada."),
     ],
    (39, "MAIS FRIO: O AR QUE SAI DO NARIZ", sem_label(re_.g_adivinha),
     "E o nariz da rena é um ar-condicionado: ele esfria o ar que sai do corpo em quase quarenta graus, e assim ela perde menos calor e menos água. "
     "Agora, uma pausa rapidinha. Depois vem um bicho que dorme pela metade.",
     dict(prefixo="~", sufixo="°")),
    "#6 Olho que muda de cor",
)

CENAS += [
    dict(tipo="cta", titulo="SE INSCREVE!", subtitulo="a Maia posta curiosidade todo dia",
         fala="Se inscreve no canal, que a Maia posta curiosidade todo dia. E conta aí nos comentários: quantas você acertou até agora? "
              "Bora pro número cinco."),
]

CENAS += item(5, "DORME COM MEIO CÉREBRO", (go.G1, go.G2),
    (go.g_adivinha, "Número cinco. Qual desses bichos dorme com metade do cérebro acordada? A, ou B?"),
    [("É O A: O GOLFINHO!", go.c_metade, None,
      "É o A, o golfinho! Ele precisa subir pra respirar, então não pode apagar de vez. A solução: desliga um lado do cérebro de cada vez. "
      "Enquanto uma metade descansa, a outra fica de guarda, e um dos olhos continua aberto, vigiando."),
     ("UM ASSOBIO QUE É NOME", go.c_nome, None,
      "E cada golfinho inventa um assobio só dele, que funciona como um nome. Quando cientistas tocaram debaixo d'água a cópia do assobio de um golfinho selvagem, "
      "ele respondeu. Chamou, ele atende."),
     ("MEMÓRIA DE AMIGO", n_memoria, ((40, 140, 200), (10, 50, 100)),
      "E eles não esquecem esses nomes. Numa pesquisa nos Estados Unidos, uma golfinha chamada Bailey ouviu o assobio da Allie, "
      "uma companheira de quando ela era filhote. E reconheceu, mais de vinte anos depois."),
     ],
    (20, "SEM ESQUECER UMA AMIGA", sem_label(go.g_adivinha),
     "É a memória social mais longa já medida num bicho que não é gente. "
     "Mas o próximo tem o cérebro mais pesado do planeta, e dorme em pé.",
     dict(prefixo="+", sufixo=" anos")),
    "#5 Dorme com metade do cérebro",
)

CENAS += item(4, "DORME EM PÉ NO MEIO DO MAR", (cc.F1, cc.F2),
    (cc.g_adivinha, "Número quatro. Qual desses bichos dorme parado, em pé, no meio do oceano? A, ou B?"),
    [("É O B: O CACHALOTE!", cc.c_resposta, None,
      "É o B, o cachalote, a maior baleia com dentes. Cientistas encontraram grupos de cachalotes boiando na vertical, parados perto da superfície, cochilando. "
      "E é cochilo curto: no estudo, esse descanso ocupou só uns sete por cento do tempo."),
     ("O CÉREBRO MAIS PESADO", cc.c_cerebro, None,
      "E dentro daquela cabeçona fica o cérebro mais pesado do reino animal: uns nove quilos. O seu tem um quilo e pouco. "
      "É mais ou menos seis vezes mais cérebro."),
     ("O SOM MAIS ALTO", n_clique, ((20, 60, 130), (5, 15, 40)),
      "E essa cabeça também é um alto-falante. O cachalote faz cliques pra conversar e pra achar comida no escuro do fundo do mar. "
      "É o som mais alto já registrado num bicho, e outros cachalotes ouvem a dezenas de quilômetros."),
     ],
    (236, "DECIBÉIS", n_clique,
     "Duzentos e trinta e seis decibéis, segundo o Guinness. Debaixo d'água o decibel é medido de outro jeito, então não dá pra comparar direto com um show. "
     "Mas é recorde. E o próximo bicho respira por um lugar que você não imagina.",
     dict()),
    "#4 Dorme em pé no meio do mar",
)

CENAS += item(3, "RESPIRA PELO BUMBUM", (ta.A1, ta.A2),
    (ta.g_adivinha, "Número três. Qual desses bichos respira pelo bumbum? A, ou B? Sim, é sério."),
    [("É O B: A TARTARUGA!", ta.c_bumbum, None,
      "É o B, uma tartaruga de um rio da Austrália. Ela tem pulmões, como toda tartaruga. Mas também puxa a água do rio pela abertura do bumbum, "
      "e tira dali até setenta por cento do oxigênio de que precisa."),
     ("SNORKEL DE BUMBUM", ta.c_dias, None,
      "Com isso, ela passa dias seguidos sem subir. Fica quietinha no fundo do rio, escondida dos predadores, e economiza energia na correnteza."),
     ("GUELRA ESCONDIDA", n_bolsas, ((20, 80, 100), (5, 25, 35)),
      "Mas como? Lá dentro ela tem duas bolsas cheias de franjinhas, com muitos vasos de sangue. A água entra, o oxigênio passa pro sangue, e a água sai. "
      "Funciona quase como as guelras de um peixe."),
     ],
    (3, "SEMANAS SEM SUBIR", n_bolsas,
     "Resultado: ela pode ficar até três semanas debaixo d'água. Mas o próximo é ainda mais estranho: nele, quem fica grávido é o pai.",
     dict(prefixo="até ")),
    "#3 Respira pelo bumbum",
)

CENAS += item(2, "O PAI FICA GRÁVIDO", (cm.MAR1, cm.MAR2),
    (cm.g_adivinha, "Número dois. Em qual desses bichos quem fica grávido é o pai? A, ou B?"),
    [("É O B: O CAVALO-MARINHO!", cm.c_bolsa, None,
      "É o B, o cavalo-marinho! A fêmea coloca os ovos numa bolsa na barriga do macho. Ele fertiliza, carrega e cuida dos ovos lá dentro, "
      "até eles virarem filhotinhos."),
     ("O PARTO DO PAI", cm.c_parto, None,
      "E aí vem o parto: o pai se contorce e solta os filhotes pela bolsa. Dependendo da espécie, saem de poucas dezenas até uns dois mil bebês de uma vez."),
     ("DANÇA DE BOM DIA", n_danca, ((50, 175, 205), (6, 40, 76)),
      "E tem romance: muitos casais de cavalo-marinho começam cada manhã com uma dança. Eles se encontram no mesmo lugar, mudam de cor, "
      "imitam os movimentos um do outro e enrolam os rabinhos. E continuam dançando até durante a gravidez."),
     ],
    (2000, "FILHOTES NUM PARTO", n_danca,
     "Até dois mil filhotes de uma vez, e quem carregou a barriga foi o pai. Agora, o número um. "
     "Ele parece uma pedrinha, e esconde o material mais forte da natureza.",
     dict(prefixo="até ")),
    "#2 O pai que fica grávido",
)

CENAS += item(1, "O DENTE MAIS FORTE", (la.F1, la.F2),
    (la.g_adivinha, "Número um. Qual desses bichos tem o dente mais forte da natureza? A, ou B? Pensa bem, porque quase todo mundo erra."),
    [("É O B: A LAPA!", la.c_resposta, None,
      "É o B! Não é o tubarão: é a lapa, um caramujo do mar que vive grudado nas pedras. Em dois mil e quinze, cientistas da Inglaterra testaram os dentes dela, "
      "e eles venceram a teia de aranha, que era a campeã."),
     ("DENTES NA LÍNGUA", la.c_lingua, None,
      "E os dentes ficam na língua: uma fita comprida, cheia de dentinhos de um milímetro. A lapa passa essa língua na rocha pra raspar as algas, "
      "e acaba raspando a própria pedra junto."),
     ("FIBRAS DE FERRO", n_goethita, ((60, 50, 70), (15, 10, 25)),
      "O segredo está dentro do dente: fibras finíssimas de um mineral de ferro, presas numa massa de proteína. Lembra do castor, lá no número dez? "
      "O dente dele também tem ferro. E o da lapa aguenta quase o dobro do Kevlar, o material dos coletes à prova de balas."),
     ],
    (1500, "NUM FIO DE ESPAGUETE", n_espaguete,
     "Os cientistas fizeram a conta: um fio desse material, da grossura de um espaguete, aguentaria mil e quinhentos quilos. "
     "É o peso de um carro, pendurado num macarrão.",
     dict(sufixo=" kg")),
    "#1 O dente mais forte da natureza",
)

CENAS += [
    dict(tipo="cta", titulo="QUAL É O SEU TOP 1?", subtitulo="e quantas você acertou?", capitulo="Fechamento",
         fala="Dez bichos, e cada superpoder resolve um problema de verdade: comer, se esconder, respirar, não se perder. "
              "Quantas você acertou? Comenta o seu placar e o seu top um. Domingo que vem tem outro vídeo longo da Maia."),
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
