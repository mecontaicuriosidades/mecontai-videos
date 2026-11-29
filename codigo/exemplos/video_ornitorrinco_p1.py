"""Ornitorrinco, Parte 1 (BICHOS INSANOS #14). Formato v3 + ESTRATÉGIA DA SEMANA 23/11
(20–28 s, fato chocante no 1º segundo, 1 frase de opinião da MAIA). Convite sem a palavra proibida.
Fatos (Australian Museum; San Diego Zoo; PBS Nature; Univ. Melbourne AVRU; UWA): o ornitorrinco é um mamífero da
Austrália que bota ovos (monotremado); o macho tem um esporão nas patas de trás ligado a uma glândula de veneno, e a
picada causa em humanos uma dor fortíssima que pode durar dias ou semanas (não mata gente); debaixo d'água ele
fecha olhos, orelhas e narinas; caça com o bico, que tem dezenas de milhares de receptores que sentem os
campos elétricos dos músculos das presas (eletrorrecepção)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "BICHOS INSANOS #14"
PELO = (140, 90, 55); PELO2 = (100, 62, 38); BICO = (60, 60, 70); PATA = (70, 60, 60)
OVO = (250, 240, 215); VENENO = (150, 255, 90)
RIO1 = (30, 90, 120); RIO2 = (8, 28, 45)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def ornitorrinco(d, cx, cy, s=1.0, T=0.0, lado=1, olho_fechado=False, esporao=False, brilho=None):
    """Ornitorrinco de lado: corpo de pelo, rabo de castor, bico de pato. lado=1 olha pra direita.
    brilho=(r,g,b) pinta o pelo com essa cor (fluorescência)."""
    L = lado
    cor = brilho or PELO
    cor2 = brilho and tuple(int(c * 0.75) for c in brilho) or PELO2
    w = max(3, int(6 * s))
    # rabo de castor
    d.ellipse([cx - 260 * s if L > 0 else cx + 120 * s, cy - 40 * s, cx - 120 * s if L > 0 else cx + 260 * s, cy + 50 * s],
              fill=cor2, outline=O, width=w)
    # patas (com membrana)
    for px in (-70, 70):
        x = cx + px * s * L
        d.polygon([(x - 30 * s, cy + 50 * s), (x + 30 * s, cy + 50 * s), (x + 45 * s, cy + 100 * s),
                   (x - 45 * s, cy + 100 * s)], fill=PATA, outline=O)
    # esporão na pata de trás
    if esporao:
        x = cx - 70 * s * L
        d.polygon([(x - 10 * s * L, cy + 70 * s), (x - 60 * s * L, cy + 95 * s), (x - 15 * s * L, cy + 90 * s)],
                  fill=(240, 230, 200), outline=O)
    # corpo
    d.ellipse([cx - 150 * s, cy - 70 * s, cx + 150 * s, cy + 75 * s], fill=cor, outline=O, width=w)
    # cabeça
    hx = cx + 130 * s * L
    d.ellipse([hx - 60 * s, cy - 60 * s, hx + 60 * s, cy + 45 * s], fill=cor, outline=O, width=w)
    # bico de pato
    bx = hx + 40 * s * L
    x0, x1 = sorted([bx, bx + 150 * s * L])
    d.rounded_rectangle([x0, cy - 30 * s, x1, cy + 25 * s], radius=int(25 * s), fill=BICO, outline=O, width=w)
    nx = bx + 125 * s * L
    d.ellipse([nx - 6 * s, cy - 18 * s, nx + 6 * s, cy - 8 * s], fill=O)
    # olho
    ex, ey = hx + 10 * s * L, cy - 25 * s
    if olho_fechado:
        d.arc([ex - 12 * s, ey - 8 * s, ex + 12 * s, ey + 10 * s], 10, 170, fill=O, width=max(2, int(5 * s)))
    else:
        d.ellipse([ex - 12 * s, ey - 12 * s, ex + 12 * s, ey + 12 * s], fill=(255, 255, 255), outline=O, width=3)
        d.ellipse([ex - 6 * s + 3 * s * L, ey - 6 * s, ex + 6 * s + 3 * s * L, ey + 6 * s], fill=O)


def ovo(d, cx, cy, r, T=0.0, rachado=False):
    d.ellipse([cx - r * 0.8, cy - r, cx + r * 0.8, cy + r], fill=OVO, outline=O, width=6)
    if rachado:
        pts = [(cx - r * 0.6, cy - r * 0.1), (cx - r * 0.3, cy - r * 0.3), (cx, cy - r * 0.05),
               (cx + r * 0.3, cy - r * 0.3), (cx + r * 0.6, cy - r * 0.1)]
        d.line(pts, fill=O, width=6)


def agua(d, y, T, cor=(60, 160, 210)):
    pts = [(0, y)]
    for x in range(0, 1081, 40):
        pts.append((x, y + math.sin(x / 70 + T * 3) * 10))
    d.line(pts, fill=cor, width=8)


def g_ovo(d, img, t, T, label=True):
    etiqueta(d)
    ornitorrinco(d, 470, 790 + math.sin(T * 2) * 6, 1.4, T, esporao=True)
    k = pop(min(1, max(0, t - 0.2) / 0.5))
    if k > 0.05:
        ovo(d, 800, 1060, 75 * k, T, rachado=True)
        ovo(d, 640, 1080, 58 * k, T)
    if label:
        kk = pop(min(1, max(0, t - 0.7) / 0.5))
        if kk > 0.05:
            rotulo(d, 330, 1080, "MAMÍFERO!", int(56 * kk) + 1, AMARELO)


def c_esporao(d, img, t, T):
    selo(d)
    ornitorrinco(d, 600, 740, 1.45, T, esporao=True)
    # destaque no esporão
    x, y = 600 - 70 * 1.45 - 45, 740 + 90 * 1.45
    r = 70 + 8 * math.sin(T * 6)
    d.ellipse([x - r, y - r, x + r, y + r], outline=VENENO, width=8)
    seta(d, 300, 1050, x - 25, y + 60, VENENO, 12)
    kk = pop(min(1, max(0, t - 0.5) / 0.5))
    if kk > 0.05:
        rotulo(d, 540, 1100, "ESPORÃO DE VENENO", int(48 * kk) + 1, VENENO)
        rotulo(d, 540, 1190, "DOR POR SEMANAS", int(52 * kk) + 1, AMARELO)


def c_fecha(d, img, t, T):
    selo(d)
    agua(d, 560, T)
    d.rectangle([0, 580, 1080, 1920], fill=(20, 70, 105))
    agua(d, 580, T, (90, 190, 230))
    ornitorrinco(d, 500, 820, 1.35, T, olho_fechado=True)
    kk = pop(min(1, max(0, t - 0.4) / 0.5))
    if kk > 0.05:
        for i, txt in enumerate(["OLHOS", "ORELHAS", "NARIZ"]):
            rotulo(d, 220 + i * 320, 1090, txt, int(46 * kk) + 1, (255, 255, 255))
        rotulo(d, 540, 1180, "TUDO FECHADO", int(52 * kk) + 1, AMARELO)


def c_radar(d, img, t, T):
    selo(d)
    d.rectangle([0, 520, 1080, 1920], fill=(15, 55, 85))
    ornitorrinco(d, 300, 900, 1.05, T, olho_fechado=True)
    # ondas elétricas saindo do camarão até o bico
    cam_x, cam_y = 850, 900
    d.ellipse([cam_x - 60, cam_y - 30, cam_x + 60, cam_y + 30], fill=(255, 140, 110), outline=O, width=5)
    d.ellipse([cam_x - 70, cam_y - 18, cam_x - 50, cam_y - 2], fill=O)
    for i in range(4):
        f = (T * 0.8 + i / 4) % 1
        r = 40 + 260 * f
        d.arc([cam_x - r, cam_y - r, cam_x + r, cam_y + r], 140, 220, fill=AMARELO, width=6)
    # raios no bico
    brilhos(d, 300 + 245, 900, 60, T, n=6, cor=AMARELO)
    kk = pop(min(1, max(0, t - 0.6) / 0.5))
    if kk > 0.05:
        rotulo(d, 540, 640, "SENTE ELETRICIDADE", int(50 * kk) + 1, AMARELO)
        rotulo(d, 850, 1000, "PRESA", int(44 * kk) + 1, (255, 255, 255))


def c_cta(d, img, t, T):
    g_ovo(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="BOTA OVO!", titulo_y=400, desenho=g_ovo, fundo=(RIO1, RIO2),
         fala="Esse mamífero bota ovo e tem veneno na pata! E o fim é o mais louco."),
    dict(tipo="fato", titulo="O ESPORÃO", desenho=c_esporao, fundo=((70, 50, 90), (20, 12, 30)),
         fala="É o ornitorrinco, da Austrália. Segue a Maia, que tem mais: a picada dele dói por semanas."),
    dict(tipo="fato", titulo="MERGULHO CEGO", desenho=c_fecha, fundo=((40, 90, 120), (10, 25, 40)),
         fala="Debaixo d'água, ele fecha os olhos, as orelhas e o nariz."),
    dict(tipo="fato", titulo="BICO-RADAR", desenho=c_radar, fundo=((30, 60, 90), (8, 15, 28)),
         fala="E caça assim mesmo: o bico sente a eletricidade da presa. Um radar de pato!"),
    dict(tipo="cta", titulo="BOTA OVO!", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520, desenho=c_cta,
         fundo=(RIO1, RIO2),
         fala="E o pelo dele guarda um segredo: segue a Maia pra ver a parte dois às seis da tarde! Porque esse mamífero..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "ornitorrinco_p1.mp4"))
