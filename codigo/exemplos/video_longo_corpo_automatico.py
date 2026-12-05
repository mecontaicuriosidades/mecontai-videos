"""VÍDEO LONGO (16:9): 10 coisas que seu corpo faz SEM você perceber (Ciência Bizarra — corpo humano).
Roteiro novo e mais profundo, com pelo menos 1 fato novo por item (desenho novo "n_*" para cada fato novo);
desenhos dos Shorts ampliados. Voz: Kokoro pf_dora (MAIA_VOZ="kokoro:pf_dora@pt-br").
Fatos novos (fontes):
 - dedos enrugados: Kareklas et al., Biology Letters 2013 (Newcastle) — bolinhas molhadas movidas mais rápido; ~5 min na água.
 - estômago: William Beaumont e Alexis St. Martin, ferida de 1822 que nunca fechou (Wikipedia; Becker Library/WUSTL).
 - córnea: tecido mais inervado do corpo (centenas de vezes a pele; PMC7758484); ~0,5 mm no centro.
 - cócegas: ratos "riem" em ultrassom (~50 kHz) quando recebem cócegas (Panksepp; Ishiyama & Brecht, Science 2016).
 - pulmões: direito com 3 lobos, esquerdo com 2 e a "chanfradura" do coração; >20 mil respirações/dia.
 - piscada: Nakano et al. 2009 — pessoas piscam juntas nas pausas de um vídeo (Mr. Bean).
 - barriga: ~90% da serotonina do corpo é feita no intestino (bionumbers; Snopes).
 - bactérias: Sender, Fuchs & Milo 2016 — ~38 tri bactérias x ~30 tri células; ~0,2 kg de bactérias.
 - DNA: genoma de ~3 bilhões de letras (1 letra/s ≈ 95 anos); ~98,8% igual ao do chimpanzé.
 - nariz: ciclo nasal (PMC5053491); Sobel et al., Nature 1999 — cada narina sente cheiros de um jeito.
Uso: python3 video_longo_corpo_automatico.py saida.mp4 | folha: python3 video_longo_corpo_automatico.py --folha f.jpg [inicio]
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from motor_longo import render_longo, folha
from motor import fnt, pop, ease, AMARELO, CIANO
from desenhos import rotulo, O
import video_dedos_enrugados as de, video_estomago_acido as ea, video_cornea_ar as ca, video_cocegas as cg
import video_pulmao_apartamento as pa, video_piscada as pi, video_segundo_cerebro as sc, video_bacterias as ba
import video_dna_2metros as dn, video_ciclo_nasal as cn

R = (455, 1290)  # corta a etiqueta da série e o selo "SEGUE A MAIA +" dos Shorts
BRANCO = (255, 255, 255)
VERDE = (150, 255, 170)
ROSA = (255, 150, 150)
PELE = (240, 190, 150)


def k_(t, ini=0.3):
    return pop(min(1, max(0, t - ini) / 0.5))


def sem_label(f):
    return lambda d, img, t, T: f(d, img, t, T, label=False)


# ---------------- desenhos novos (verticais, área útil y 470–1280) ----------------
def n_bolinhas(d, img, t, T):
    """Teste de Newcastle: passar bolinhas molhadas de um pote a outro."""
    for x, cor in ((270, (60, 140, 220)), (810, (60, 140, 220))):
        d.rounded_rectangle([x - 170, 760, x + 170, 960], 30, fill=cor, outline=O, width=7)
        d.rectangle([x - 160, 770, x + 160, 800], fill=(140, 200, 255))
    rotulo(d, 270, 1000, "ÁGUA", 40, BRANCO)
    rotulo(d, 810, 1000, "OUTRO POTE", 40, BRANCO)
    f = (T * 0.8) % 1.0
    x = 270 + (810 - 270) * ease(f)
    y = 720 - math.sin(f * math.pi) * 180
    d.ellipse([x - 34, y - 34, x + 34, y + 34], fill=(120, 220, 160), outline=O, width=6)
    for i in range(3):
        d.ellipse([x - 60 + i * 30, y - 80, x - 44 + i * 30, y - 58], fill=(255, 220, 180), outline=O, width=4)
    for i in range(4):
        bx = 230 + i * 30; d.ellipse([bx - 22, 830, bx + 22, 874], fill=(120, 220, 160), outline=O, width=4)
    k = k_(t)
    if k > 0.05:
        rotulo(d, 540, 560, "BOLINHAS MOLHADAS", int(52 * k) + 1, AMARELO)
        rotulo(d, 540, 1120, "DEDO ENRUGADO", int(52 * k) + 1, VERDE)
        rotulo(d, 540, 1195, "= MAIS RÁPIDO", int(52 * k) + 1, VERDE)


def n_beaumont(d, img, t, T):
    """1822: o homem com um buraco no estômago e a comida no barbante."""
    d.rounded_rectangle([330, 560, 750, 1010], 120, fill=PELE, outline=O, width=8)  # tronco
    d.ellipse([480, 820, 600, 940], fill=(150, 40, 60), outline=O, width=7)  # buraco
    d.ellipse([505, 845, 575, 915], fill=(60, 10, 20))
    bal = math.sin(T * 2) * 20
    d.line([(860, 520), (560 + bal, 880)], fill=BRANCO, width=5)  # barbante
    d.ellipse([540 + bal, 860, 580 + bal, 900], fill=(200, 120, 60), outline=O, width=4)
    d.rectangle([840, 480, 900, 530], fill=(120, 80, 40), outline=O, width=5)
    k = k_(t)
    rotulo(d, 220, 520, "1822", 70, AMARELO, traduzir=False)
    if k > 0.05:
        rotulo(d, 540, 1100, "COMIDA NO BARBANTE", int(50 * k) + 1, BRANCO)
        rotulo(d, 540, 1190, "UM BURACO QUE NUNCA FECHOU", int(46 * k) + 1, ROSA)


def n_nervos(d, img, t, T):
    """Córnea: campeã de terminações nervosas."""
    cx, cy = 540, 820
    d.ellipse([cx - 300, cy - 300, cx + 300, cy + 300], fill=(250, 250, 250), outline=O, width=8)
    d.ellipse([cx - 150, cy - 150, cx + 150, cy + 150], fill=(70, 130, 200), outline=O, width=6)
    d.ellipse([cx - 65, cy - 65, cx + 65, cy + 65], fill=O)
    n = int(10 + 30 * ease(min(1, t / 1.5)))
    for i in range(n):
        a = i * 2 * math.pi / 40
        r0, r1 = 280, 160
        pts = []
        for s in range(6):
            r = r0 + (r1 - r0) * s / 5
            aa = a + 0.12 * math.sin(s * 1.7 + i)
            pts.append((cx + math.cos(aa) * r, cy + math.sin(aa) * r))
        d.line(pts, fill=(255, 210, 60), width=4)
        brilho = 0.5 + 0.5 * math.sin(T * 5 + i)
        x, y = pts[-1]
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(255, int(200 + 55 * brilho), 80))
    k = k_(t)
    if k > 0.05:
        rotulo(d, 540, 1160, "CAMPEÃ DE NERVOS", int(56 * k) + 1, AMARELO)
        rotulo(d, 540, 1240, "CENTENAS DE VEZES A PELE", int(42 * k) + 1, BRANCO)


def n_rato(d, img, t, T):
    """Rato recebendo cócegas e 'rindo' em ultrassom."""
    cx, cy = 480, 880
    pul = abs(math.sin(T * 6)) * 12
    d.ellipse([cx - 230, cy - 120 - pul, cx + 150, cy + 110 - pul], fill=(200, 200, 210), outline=O, width=7)
    d.ellipse([cx + 90, cy - 150 - pul, cx + 280, cy + 30 - pul], fill=(200, 200, 210), outline=O, width=7)
    d.ellipse([cx + 110, cy - 220 - pul, cx + 190, cy - 130 - pul], fill=(255, 180, 190), outline=O, width=6)
    d.ellipse([cx + 260, cy - 70 - pul, cx + 290, cy - 40 - pul], fill=(255, 120, 150), outline=O, width=4)
    d.arc([cx + 170, cy - 110 - pul, cx + 230, cy - 60 - pul], 200, 340, fill=O, width=6)  # olho rindo
    d.line([(cx - 230, cy), (cx - 380, cy + 80), (cx - 420, cy + 20)], fill=(255, 180, 190), width=12)
    # mão fazendo cócegas
    mx = cx - 60 + math.sin(T * 8) * 25
    d.rounded_rectangle([mx - 70, cy + 120, mx + 70, cy + 230], 40, fill=PELE, outline=O, width=6)
    # ondas de som
    for i in range(3):
        r = 60 + ((T * 120 + i * 60) % 180)
        d.arc([cx + 300 - r, cy - 60 - r, cx + 300 + r, cy - 60 + r], -40, 40, fill=CIANO, width=6)
    k = k_(t)
    if k > 0.05:
        rotulo(d, 540, 560, "RATO RI!", int(66 * k) + 1, AMARELO)
        rotulo(d, 540, 1170, "RISADA EM ULTRASSOM", int(50 * k) + 1, CIANO)
        rotulo(d, 540, 1245, "A GENTE NÃO OUVE", int(42 * k) + 1, BRANCO)


def n_lados(d, img, t, T):
    """Pulmão direito com 3 partes, esquerdo com 2 e o espaço do coração."""
    respira = 1 + 0.04 * math.sin(T * 1.6)
    s = respira
    # direito (lado esquerdo da tela)
    x0, y0 = 300, 840
    d.ellipse([x0 - 190 * s, y0 - 300 * s, x0 + 150 * s, y0 + 300 * s], fill=(245, 150, 170), outline=O, width=7)
    d.line([(x0 - 170, y0 - 80), (x0 + 140, y0 - 140)], fill=O, width=6)
    d.line([(x0 - 150, y0 + 120), (x0 + 140, y0 + 20)], fill=O, width=6)
    # esquerdo (lado direito da tela)
    x1 = 780
    d.ellipse([x1 - 150 * s, y0 - 280 * s, x1 + 170 * s, y0 + 290 * s], fill=(245, 150, 170), outline=O, width=7)
    d.line([(x1 - 140, y0 - 40), (x1 + 160, y0 + 60)], fill=O, width=6)
    # coração encaixado
    hb = 1 + 0.08 * abs(math.sin(T * 4))
    hx, hy = 610, 980
    d.ellipse([hx - 90 * hb, hy - 80 * hb, hx + 90 * hb, hy + 90 * hb], fill=(220, 40, 70), outline=O, width=7)
    d.line([(540, 480), (540, 560)], fill=(200, 200, 220), width=30)
    d.line([(540, 560), (360, 620)], fill=(200, 200, 220), width=18)
    d.line([(540, 560), (720, 620)], fill=(200, 200, 220), width=18)
    k = k_(t)
    if k > 0.05:
        rotulo(d, 280, 1170, "DIREITO: 3", int(50 * k) + 1, AMARELO)
        rotulo(d, 800, 1170, "ESQUERDO: 2", int(50 * k) + 1, AMARELO)
        rotulo(d, 540, 1250, "ESPAÇO DO CORAÇÃO", int(46 * k) + 1, ROSA)


def n_sincronia(d, img, t, T):
    """Plateia piscando junta na pausa do vídeo."""
    d.rounded_rectangle([190, 490, 890, 780], 24, fill=(30, 30, 50), outline=O, width=8)
    ciclo = T % 3.0
    pausa = ciclo > 2.3
    if pausa:
        rotulo(d, 540, 635, "PAUSA", 80, AMARELO)
    else:
        bx = 300 + (ciclo / 2.3) * 480
        d.ellipse([bx - 50, 580, bx + 50, 680], fill=(255, 205, 40), outline=O, width=6)
    for i, x in enumerate((220, 430, 650, 860)):
        y = 960
        d.ellipse([x - 90, y - 90, x + 90, y + 90], fill=PELE, outline=O, width=6)
        for sx in (-1, 1):
            ex = x + sx * 38
            if pausa:
                d.line([ex - 22, y - 10, ex + 22, y - 10], fill=O, width=8)
            else:
                d.ellipse([ex - 20, y - 32, ex + 20, y + 12], fill=BRANCO, outline=O, width=4)
                d.ellipse([ex - 8, y - 16, ex + 8, y], fill=O)
    k = k_(t)
    if k > 0.05:
        rotulo(d, 540, 1150, "PISCAM JUNTOS", int(58 * k) + 1, AMARELO)
        rotulo(d, 540, 1230, "NAS PAUSAS DO VÍDEO", int(46 * k) + 1, BRANCO)


def n_serotonina(d, img, t, T):
    """Intestino fabricando serotonina."""
    sc.intestino(d, 540, 860, 0.9, T, rede=0.4)
    n = int(4 + 14 * ease(min(1, t / 1.6)))
    for i in range(n):
        a = i * 2.4 + T * 0.7
        r = 200 + 120 * ((i * 37 % 10) / 10)
        x, y = 540 + math.cos(a) * r, 860 + math.sin(a) * r * 0.8
        for j in range(6):
            aa = j * math.pi / 3
            if j:
                d.line([(x + math.cos(aa - math.pi / 3) * 18, y + math.sin(aa - math.pi / 3) * 18),
                        (x + math.cos(aa) * 18, y + math.sin(aa) * 18)], fill=(255, 200, 80), width=5)
        d.line([(x + 18, y), (x + 18 * math.cos(5 * math.pi / 3), y + 18 * math.sin(5 * math.pi / 3))], fill=(255, 200, 80), width=5)
    k = k_(t)
    if k > 0.05:
        rotulo(d, 540, 520, "SEROTONINA", int(60 * k) + 1, AMARELO)
        rotulo(d, 540, 1190, "~90% FEITA NA BARRIGA", int(50 * k) + 1, VERDE)


def n_parto(d, img, t, T):
    """Bebê nasce quase sem bactérias no intestino e ganha no parto, no leite, no colo."""
    cx, cy = 540, 850
    d.ellipse([cx - 120, cy - 300, cx + 120, cy - 60], fill=PELE, outline=O, width=7)
    d.ellipse([cx - 170, cy - 70, cx + 170, cy + 260], fill=(250, 240, 220), outline=O, width=7)  # manta
    for sx in (-1, 1):
        d.arc([cx + sx * 45 - 22, cy - 200, cx + sx * 45 + 22, cy - 170], 200, 340, fill=O, width=6)
    d.arc([cx - 30, cy - 150, cx + 30, cy - 110], 20, 160, fill=O, width=5)
    n = int(2 + 22 * ease(min(1, max(0, t - 0.6) / 2.0)))
    for i in range(n):
        a = i * 2.39
        r = 230 + 70 * ((i * 7) % 5) / 5
        ba.bacteria(d, cx + math.cos(a + T * 0.3) * r, cy + 40 + math.sin(a + T * 0.3) * r * 0.9, 0.8,
                    [(120, 220, 120), (255, 170, 80), (140, 170, 255)][i % 3], a)
    k = k_(t)
    if k > 0.05:
        rotulo(d, 540, 500, "NASCE QUASE SEM", int(52 * k) + 1, AMARELO)
        rotulo(d, 540, 1200, "GANHA NO PARTO E NO COLO", int(46 * k) + 1, VERDE)


def n_letras(d, img, t, T):
    """O manual do DNA: 3 bilhões de letras."""
    d.rounded_rectangle([170, 520, 910, 1060], 20, fill=(250, 245, 230), outline=O, width=8)
    d.line([(540, 520), (540, 1060)], fill=O, width=6)
    letras = "ACGT"
    f = fnt(40)
    off = int(T * 6)
    for lin in range(9):
        for col in range(6):
            for lado, x0 in ((0, 210), (1, 580)):
                ch = letras[(lin * 7 + col * 3 + lado * 5 + off) % 4]
                cor = {"A": (220, 60, 60), "C": (50, 120, 220), "G": (40, 160, 80), "T": (230, 150, 20)}[ch]
                d.text((x0 + col * 50, 560 + lin * 54), ch, font=f, fill=cor)
    k = k_(t)
    if k > 0.05:
        rotulo(d, 540, 1150, "3 BILHÕES DE LETRAS", int(56 * k) + 1, AMARELO)
        rotulo(d, 540, 1235, "1 POR SEGUNDO = ~95 ANOS", int(44 * k) + 1, BRANCO)


def n_cheiro(d, img, t, T):
    """Cada narina sente o cheiro de um jeito (fluxo rápido x lento)."""
    cn.nariz(d, 540, 760, 1.0, T, lado_aberto=1)
    for i in range(5):
        f = ((T * 0.9 + i * 0.2) % 1.0)
        yy = 1150 - f * 260
        d.ellipse([740 - 14, yy - 14, 740 + 14, yy + 14], fill=(150, 255, 170))
        f2 = ((T * 0.35 + i * 0.2) % 1.0)
        y2 = 1150 - f2 * 260
        d.ellipse([340 - 14, y2 - 14, 340 + 14, y2 + 14], fill=(255, 190, 120))
    k = k_(t)
    if k > 0.05:
        rotulo(d, 760, 1230, "AR RÁPIDO", int(44 * k) + 1, VERDE)
        rotulo(d, 320, 1230, "AR DEVAGAR", int(44 * k) + 1, (255, 190, 120))


# ---------------- montagem ----------------
def _v(x):
    return (x, R) if callable(x) else x


def item(n, nome, sub, fundo, abre, fatos, ficha, cap):
    vert_abre, fala_abre = abre
    va, ra = _v(vert_abre)
    cenas = [dict(tipo="abre", item=n, nome=nome, subtitulo=sub, vert=va, recorte=ra, fundo=fundo, fala=fala_abre, capitulo=cap)]
    for titulo, vert, f, fala in fatos:
        v, r = _v(vert)
        cenas.append(dict(tipo="fato", item=n, titulo=titulo, vert=v, recorte=r, fundo=f or fundo, fala=fala))
    num, titulo, vert, fala, extra = ficha
    v, r = _v(vert)
    cenas.append(dict(tipo="ficha", item=n, numero=num, titulo=titulo, vert=v, recorte=r, fundo=fundo, fala=fala, **extra))
    return cenas


AGUA = ((30, 80, 130), (8, 20, 45))
ACIDO = ((70, 90, 30), (20, 28, 8))
OLHO = ((30, 60, 110), (8, 15, 40))
RISO = ((120, 60, 30), (40, 18, 8))
PULMAO = ((120, 50, 80), (35, 12, 25))
PISCA = ((90, 50, 120), (20, 10, 32))
BARRIGA = ((40, 90, 70), (10, 30, 22))
BACT = ((40, 100, 60), (10, 30, 15))
DNA = ((30, 40, 110), (8, 10, 40))
NARIZ = ((110, 40, 60), (30, 10, 18))
NOITE = ((25, 20, 70), (5, 5, 25))

CENAS = [
    dict(tipo="abre", item=None, nome="10 COISAS QUE SEU CORPO FAZ SEM VOCÊ PERCEBER", subtitulo="e o número 1 está acontecendo agora",
         vert=pi.g_olho, recorte=R, fundo=NOITE, capitulo="Abertura",
         fala="Enquanto você assiste este vídeo, seus olhos apagam a visão várias vezes por minuto. Sua barriga trabalha sem pedir licença ao cérebro. "
              "Hoje são dez coisas que o seu corpo faz sem você perceber. E o número um está acontecendo agora, no seu rosto, e você vai poder testar."),
]

CENAS += item(10, "SEUS DEDOS ENRUGAM DE PROPÓSITO", "e não é a água entrando", AGUA,
    (de.g_dedo, "Número dez: os dedos enrugados depois do banho. Parece que a pele encharcou, né? Mas não. Seus dedos enrugam de propósito."),
    [("O NERVO APERTA", de.c_nervo, None,
      "Quem faz as rugas é o seu sistema nervoso. Ele aperta os vasinhos de sangue embaixo da pele da ponta dos dedos, a polpa murcha um pouco, e a pele por cima franze. Não é esponja inchando."),
     ("A PROVA DO NERVO", de.c_prova, ((40, 60, 90), (10, 18, 35)),
      "E a prova é curiosa: quando o nervo do dedo foi cortado num acidente, aquele dedo não enruga mais na água. Os médicos já usaram isso até como teste pra ver se um nervo estava funcionando."),
     ("O TESTE DAS BOLINHAS", n_bolinhas, ((30, 70, 90), (8, 20, 30)),
      "Mas pra que serve? Em dois mil e treze, cientistas na Inglaterra pediram pra voluntários passarem bolinhas molhadas de um pote pro outro. Com os dedos enrugados, eles foram mais rápidos. Com objetos secos, não fez diferença nenhuma."),
     ],
    (5, "MINUTOS NA ÁGUA PRA COMEÇAR", sem_label(de.g_dedo),
     "E tudo começa depois de uns cinco minutos na água morna. É como se o corpo trocasse o pneu liso por um pneu de chuva, sozinho. Mas o próximo órgão faz uma coisa bem mais perigosa: ele guarda ácido.",
     dict()),
    "#10 Seus dedos enrugam de propósito",
)

CENAS += item(9, "UM ÁCIDO DENTRO DE VOCÊ", "e ele não te digere", ACIDO,
    ((ea.g_acido, R), "Número nove: dentro do seu estômago tem ácido clorídrico. O mesmo ácido do ácido muriático, aquele de limpar piso."),
    [("CORRÓI METAL", ea.c_metal, None,
      "E ele é forte: a acidez do estômago fica perto de pê agá um e meio. Nesse nível, o ácido é capaz de corroer metal. É com ele que o estômago desmonta a comida e mata boa parte dos micróbios que você engole."),
     ("CAPA DE MUCO", ea.c_muco, ((40, 60, 90), (10, 18, 35)),
      "Então por que ele não digere a si mesmo? Porque a parede do estômago é coberta por uma camada grossa de muco, que funciona como uma capa de chuva contra o ácido."),
     ("O HOMEM COM UM BURACO", n_beaumont, ((80, 40, 30), (25, 12, 8)),
      "E a gente sabe tanto disso por causa de um acidente. Em mil oitocentos e vinte e dois, um caçador levou um tiro na barriga, e o buraco no estômago nunca fechou. O médico dele passou anos amarrando comida num barbante, enfiando pelo buraco, e puxando de volta pra ver o que tinha acontecido."),
     ],
    (5, "DIAS PRA TROCAR O FORRO", (ea.c_troca, R),
     "E mesmo com a capa, a parede se desgasta. Por isso o estômago troca as células da superfície a cada três a cinco dias. É uma obra que nunca termina. Mas o próximo pedaço do seu corpo respira sem pulmão nenhum.",
     dict()),
    "#9 Um ácido que não te digere",
)

CENAS += item(8, "SEU OLHO RESPIRA DIRETO DO AR", "sem nenhum vaso de sangue", OLHO,
    (ca.g_olho, "Número oito: um pedaço do seu olho pega oxigênio direto do ar, sem passar pelo sangue."),
    [("A CÓRNEA", ca.c_cornea, None,
      "É a córnea, a janelinha transparente na frente do olho. Ela não tem nenhum vaso de sangue, porque vasos atrapalhariam a luz. Então ela pega o oxigênio direto do ar, que se dissolve na lágrima."),
     ("PLANO B", ca.c_dormindo, ((40, 30, 80), (10, 8, 30)),
      "E quando você dorme de olho fechado? Aí entra o plano B: a córnea puxa oxigênio dos vasinhos da parte de dentro da pálpebra. É por isso que as lentes de contato são feitas pra deixar o oxigênio passar."),
     ("CAMPEÃ DE NERVOS", n_nervos, ((60, 40, 20), (20, 12, 5)),
      "E um fato que pouca gente sabe: a córnea é o lugar com mais terminações nervosas de todo o corpo. São centenas de vezes mais que na pele. É por isso que um cisco minúsculo no olho parece uma pedra."),
     ],
    (0.5, "MILÍMETRO DE ESPESSURA NO MEIO", (ca.c_cornea, R),
     "E tudo isso cabe numa camada de mais ou menos meio milímetro no centro. Mas o próximo segredo é sobre o seu cérebro estragando a sua diversão.",
     dict(sufixo=" mm")),
    "#8 Seu olho respira direto do ar",
)

CENAS += item(7, "VOCÊ NÃO SE FAZ CÓCEGAS", "o cérebro estraga a surpresa", RISO,
    (cg.g_cocegas, "Número sete: tenta fazer cócegas em você mesmo. Não dá, né? Nada acontece. E a culpa é do seu cérebro."),
    [("O CEREBELO PREVÊ", cg.c_cerebelo, None,
      "Lá atrás da cabeça fica o cerebelo. Quando você mexe a mão, ele prevê exatamente o toque que vai sentir. E o que é previsto perde a força. Sem surpresa, não tem cócega."),
     ("O ROBÔ DAS CÓCEGAS", cg.c_robo, ((40, 60, 90), (10, 18, 35)),
      "Cientistas em Londres testaram isso com um robô. A pessoa mexia uma alavanca, e o robô fazia a cócega na mão dela. Quando o robô atrasava o toque em só dois décimos de segundo, a cócega voltava."),
     ("RATO TAMBÉM RI", n_rato, ((40, 40, 80), (10, 10, 30)),
      "E não é só a gente. Ratos também riem quando recebem cócegas! Só que é uma risada em ultrassom, aguda demais pro ouvido humano. Com um aparelho especial, os cientistas ouviram, e os ratinhos até corriam atrás da mão pra pedir mais."),
     ],
    (2, "TIPOS DE CÓCEGAS", sem_label(cg.g_cocegas),
     "E existem dois tipos de cócegas: a leve, de pena, que só dá aquela coceirinha, e a que faz rir. A leve, você até consegue fazer em você mesmo. A de rir, não. Mas o próximo órgão é muito maior do que parece.",
     dict()),
    "#7 Você não consegue se fazer cócegas",
)

CENAS += [dict(tipo="cta", titulo="SE INSCREVE NO CANAL!", subtitulo="a Maia posta curiosidade todo dia",
               fala="Se você está curtindo, se inscreve no canal, que a Maia posta curiosidade todo dia. Agora, a segunda metade, que fica cada vez mais estranha.")]

CENAS += item(6, "UM APARTAMENTO NO PEITO", "seus pulmões abertos", PULMAO,
    (pa.g_ap, "Número seis: se desse pra abrir e esticar os seus pulmões, eles cobririam o chão de um apartamento inteiro."),
    [("BOLHINHAS DE AR", pa.c_alveolos, None,
      "Isso porque lá dentro o ar vai se dividindo em tubos cada vez menores, até terminar em bolhinhas, os alvéolos. São uns quatrocentos e oitenta milhões delas. É ali que o oxigênio passa pro sangue."),
     ("~70 M² ABERTOS", pa.c_aberto, ((90, 60, 40), (30, 18, 10)),
      "Abertas, essas bolhinhas dariam uns setenta metros quadrados. Um apartamento de dois quartos, dobrado dentro do seu peito. Quanto mais área, mais rápido o oxigênio entra."),
     ("OS DOIS NÃO SÃO IGUAIS", n_lados, ((70, 30, 60), (20, 8, 20)),
      "E o fato novo: os dois pulmões não são iguais. O direito tem três partes, e o esquerdo só duas. É que o esquerdo é um pouco menor, pra abrir espaço pro coração, que fica puxado pra esse lado."),
     ],
    (20, "RESPIRAÇÕES POR DIA", sem_label(pa.g_ap),
     "E você respira mais de vinte mil vezes por dia, sem pensar em nenhuma delas. Os pulmões têm tanto ar que, se colocados na água, eles boiam. Mas o próximo item acontece umas quinze vezes por minuto, e você nunca vê.",
     dict(prefixo="+", sufixo=" mil")),
    "#6 Um apartamento no seu peito",
)

CENAS += item(5, "VOCÊ FICA NO ESCURO", "e nem percebe", PISCA,
    (pi.g_olho, "Número cinco: somando tudo, você passa quase dez por cento do tempo acordado de olhos fechados."),
    [("APAGÕES", pi.c_conta, None,
      "A gente pisca umas quinze vezes por minuto. Cada piscada dura uma fração de segundo. É pouco, mas somando o dia inteiro, dá um apagão enorme."),
     ("EDIÇÃO AO VIVO", pi.c_cerebro, ((40, 60, 90), (10, 18, 35)),
      "E por que você não vê o mundo piscando? Porque, a cada piscada, o cérebro desliga por um instante as áreas da visão e cola as imagens de antes e de depois. É uma edição ao vivo, sem você perceber."),
     ("PISCAM JUNTOS", n_sincronia, ((50, 40, 20), (15, 12, 5)),
      "E tem mais: num estudo no Japão, pessoas assistindo o mesmo vídeo começaram a piscar juntas, quase no mesmo instante, sempre nas pausas da história. O cérebro escolhe a hora menos importante pra piscar. Então talvez você pisque agora."),
     ],
    (15, "PISCADAS POR MINUTO", (pi.c_conta, R),
     "E bebês recém-nascidos piscam bem menos, só umas poucas vezes por minuto. Ninguém sabe direito por quê. Mas o próximo item é um cérebro que você nem sabia que tinha.",
     dict()),
    "#5 Você fica no escuro sem perceber",
)

CENAS += item(4, "UM SEGUNDO CÉREBRO", "na sua barriga", BARRIGA,
    (sc.g_barriga, "Número quatro: sua barriga tem um cérebro próprio. São até meio bilhão de neurônios na parede do intestino."),
    [("TRABALHA SOZINHO", sc.c_sozinho, None,
      "Esse sistema tem mais neurônios que a medula espinhal, e consegue comandar a digestão sozinho: empurra a comida, controla o ritmo, decide quando liberar cada suco. Sem pedir nada ao cérebro de cima."),
     ("FÁBRICA DE SEROTONINA", n_serotonina, ((60, 50, 20), (18, 15, 5)),
      "E o fato novo: uns noventa por cento da serotonina do seu corpo é feita no intestino. Ela é famosa como mensageira do cérebro, mas a maior parte trabalha lá na barriga, controlando o movimento da digestão."),
     ],
    (80, "DAS MENSAGENS SOBEM DA BARRIGA", (sc.c_vago, R),
     "E a conversa é de mão quase única: no nervo vago, a grande estrada entre os dois, uns oitenta por cento das mensagens sobem da barriga pro cérebro. Mas o próximo item mora com você e não é você.",
     dict(sufixo="%")),
    "#4 Um segundo cérebro na barriga",
)

CENAS += item(3, "VOCÊ NÃO ESTÁ SOZINHO", "trilhões de bactérias", BACT,
    (ba.g_corpo, "Número três: agora mesmo, no seu corpo, tem mais bactérias do que células suas."),
    [("O PLACAR", ba.c_placar, None,
      "A conta mais recente, de dois mil e dezesseis, diz que são uns trinta e oito trilhões de bactérias, contra uns trinta trilhões de células humanas. Quase todas elas moram no intestino."),
     ("O PLACAR VIRA", ba.c_banheiro, ((40, 60, 90), (10, 18, 35)),
      "Mas o placar é apertado. Depois de uma ida ao banheiro, você perde uma parte das bactérias, e o jogo pode até virar. Uma partida decidida no banheiro, várias vezes por semana."),
     ("NASCE QUASE SEM", n_parto, ((80, 60, 30), (25, 18, 8)),
      "E o fato novo: o intestino do bebê começa praticamente sem bactérias. Ele vai sendo povoado a partir do parto, do leite, do colo e de tudo que o bebê toca. Em poucos anos, a cidade de micróbios está formada."),
     ],
    (200, "GRAMAS DE BACTÉRIAS EM VOCÊ", sem_label(ba.g_corpo),
     "E quanto pesa toda essa multidão? Só uns duzentos gramas. Trilhões de seres, no peso de um pacotinho de biscoito. Mas o próximo item é ainda mais absurdo, e está dentro de cada célula sua.",
     dict()),
    "#3 Você não está sozinho",
)

CENAS += item(2, "2 METROS DE DNA", "em cada célula", DNA,
    (dn.g_dna, "Número dois: cada célula sua guarda uns dois metros de DNA. Dois metros, dentro de uma coisa que você nem enxerga."),
    [("CARRETÉIS", dn.c_carretel, None,
      "Pra caber, o DNA fica enrolado em carretéis de proteína, e esses carretéis se enrolam de novo, várias vezes. Tudo isso num núcleo muito mais fino que um fio de cabelo."),
     ("ATÉ O SOL", dn.c_sol, ((90, 60, 20), (30, 18, 5)),
      "E se você esticasse o DNA de todas as suas células numa linha só, daria pra ir até o Sol e voltar dezenas de vezes. Você é, literalmente, um novelo."),
     ("O MANUAL", n_letras, ((60, 50, 30), (18, 15, 8)),
      "Esse DNA é um manual escrito com só quatro letras, e tem uns três bilhões delas. Se alguém lesse uma letra por segundo, sem parar nem pra dormir, ia levar uns noventa e cinco anos pra terminar."),
     ],
    (98.8, "DO DNA IGUAL AO DO CHIMPANZÉ", sem_label(dn.g_dna),
     "E comparando o manual: quase noventa e nove por cento das letras são iguais às do chimpanzé. A diferença está nos detalhes. E agora, o número um. Ele está acontecendo neste exato momento, no meio da sua cara.",
     dict(sufixo="%")),
    "#2 Dois metros de DNA em cada célula",
)

CENAS += item(1, "SEU NARIZ FAZ RODÍZIO", "e está fazendo agora", NARIZ,
    (cn.g_nariz, "Número um: agora mesmo, você está respirando mais por uma narina do que pela outra. E daqui a algumas horas, vai trocar."),
    [("TROCA DE TURNO", cn.c_turno, None,
      "Isso se chama ciclo nasal. Dentro do nariz, um tecido cheio de sangue incha de um lado e desincha do outro. Uma narina trabalha, a outra descansa e se recupera. E a cada poucas horas, elas trocam de turno."),
     ("DEITADO DE LADO", cn.c_deitado, ((40, 30, 80), (10, 8, 30)),
      "Sabe quando você deita de lado e uma narina entope? É a de baixo. O corpo muda o rodízio conforme a posição, e a narina de cima abre."),
     ("CADA NARINA CHEIRA DIFERENTE", n_cheiro, ((40, 70, 50), (10, 22, 15)),
      "E um estudo publicado na revista Nature mostrou uma coisa louca: como o ar passa mais rápido por uma narina e mais devagar pela outra, cada uma sente certos cheiros de um jeito diferente. Seu nariz tem dois sensores, ajustados de jeitos diferentes."),
     ],
    (10, "LITROS DE AR POR DIA", sem_label(cn.g_nariz),
     "E esse nariz filtra, esquenta e umedece mais de dez mil litros de ar por dia. Agora, o teste: tapa uma narina e respira. Depois tapa a outra. Uma delas vai estar passando bem mais ar. Esse é o seu nariz fazendo rodízio, sem você perceber.",
     dict(prefixo="+", sufixo=" mil")),
    "#1 Seu nariz faz rodízio",
)

CENAS += [
    dict(tipo="cta", titulo="QUAL TE SURPREENDEU?", subtitulo="Comenta o seu top 1", capitulo="Fechamento",
         fala="E aí, qual narina está ganhando agora? E qual dessas dez coisas te surpreendeu mais? Comenta o seu top um. Se inscreve no canal, que a Maia posta curiosidade todo dia, e domingo que vem tem outro vídeo longo!"),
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
