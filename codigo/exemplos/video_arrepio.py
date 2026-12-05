"""Seu arrepio é herança de ancestrais peludos (CIÊNCIA BIZARRA #21). Formato v3 + ESTRATÉGIA DA SEMANA 30/11
(15–20 s, corpo humano/"você", selo visual sem fala, 1 frase de opinião da MAIA). Convite sem a palavra proibida.
Fatos (NIH Research Matters, "What goosebumps are for", 2020; Harvard Gazette / HSCRB 2020; Shwartz et al., Cell
2020, laboratório de Ya-Chieh Hsu): o arrepio é o músculo eretor do pelo (arrector pili) puxando cada pelo de pé;
em animais de pelagem grossa isso prende ar e ajuda a manter o calor — em humanos, quase sem pelo, não esquenta
quase nada, mas o reflexo continua. Em camundongos, o mesmo nervo simpático que causa o arrepio, ligado às
células-tronco pelo músculo, ativa as células-tronco do folículo e faz crescer pelo novo (frio → pelo novo em
menos de 2 semanas). Resultado em camundongos; em humanos ainda não testado."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #21"
FRIO1 = (60, 120, 190); FRIO2 = (10, 24, 50)
PELE = (240, 190, 150); PELE2 = (205, 150, 115); PELO = (90, 60, 40); MUSC = (220, 80, 90)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def braco(d, x0, y0, x1, y1, arrepio, T):
    """Antebraço na horizontal com bolinhas de arrepio e pelinhos que se levantam (arrepio 0..1)."""
    d.rounded_rectangle([x0, y0, x1, y1], radius=int((y1 - y0) / 2), fill=PELE, outline=O, width=6)
    n = 9
    for i in range(n):
        for j in range(2):
            x = x0 + 70 + i * (x1 - x0 - 140) / (n - 1) + (25 if j else 0)
            y = y0 + 8 + j * 34
            r = 4 + 7 * arrepio
            d.ellipse([x - r, y - r, x + r, y + r], fill=PELE2, outline=None)
            ang = math.radians(160 - 80 * arrepio)
            d.line([(x, y), (x + math.cos(ang) * 50, y - math.sin(ang) * 50)], fill=PELO, width=4)


def ancestral(d, cx, cy, s, T, fofo=1.0):
    """Bicho peludo genérico (bola de pelo com carinha), pelos eriçados conforme fofo."""
    r = 120 * s * (1 + 0.25 * fofo)
    for i in range(36):
        a = i * 2 * math.pi / 36
        d.line([(cx + math.cos(a) * r * 0.7, cy + math.sin(a) * r * 0.7),
                (cx + math.cos(a) * r * 1.15, cy + math.sin(a) * r * 1.15)], fill=(150, 100, 60), width=max(3, int(10 * s)))
    d.ellipse([cx - r * 0.8, cy - r * 0.8, cx + r * 0.8, cy + r * 0.8], fill=(170, 120, 75), outline=O, width=5)
    for k in (-1, 1):
        d.ellipse([cx + k * 35 * s - 12 * s, cy - 30 * s, cx + k * 35 * s + 12 * s, cy - 6 * s], fill=O)
    d.ellipse([cx - 14 * s, cy + 10 * s, cx + 14 * s, cy + 28 * s], fill=(60, 30, 30))


def g_arrepio(d, img, t, T, label=True):
    etiqueta(d)
    arr = 0.5 + 0.5 * math.sin(T * 2.2)
    ancestral(d, 760, 760, 0.85, T, fofo=arr)
    braco(d, 120, 980, 1000, 1110, arr, T)
    for i in range(3):
        a = T * 1.5 + i * 2
        sx, sy = 200 + i * 110, 690 + math.sin(a) * 20
        for k in range(3):
            an = k * math.pi / 3
            d.line([(sx - math.cos(an) * 22, sy - math.sin(an) * 22), (sx + math.cos(an) * 22, sy + math.sin(an) * 22)],
                   fill=(220, 240, 255), width=5)
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            rotulo(d, 560, 1190, "HERANÇA PELUDA", int(60 * k) + 1, AMARELO)


def c_musculo(d, img, t, T):
    selo(d)
    puxa = 0.5 + 0.5 * math.sin(T * 2.5)
    # corte da pele: camada, folículo, músculo puxando o pelo
    d.rectangle([120, 640, 960, 700], fill=PELE, outline=O, width=5)
    d.rectangle([120, 700, 960, 1060], fill=(230, 160, 140), outline=O, width=5)
    fx, fy = 420, 960
    d.ellipse([fx - 40, fy - 40, fx + 40, fy + 40], fill=(250, 220, 200), outline=O, width=5)
    ang = math.radians(150 - 70 * puxa)
    tx, ty = fx + math.cos(ang) * 420, fy - math.sin(ang) * 420
    d.line([(fx, fy), (tx, ty)], fill=PELO, width=12)
    # músculo: do pelo até a pele
    mx, my = fx + math.cos(ang) * 150, fy - math.sin(ang) * 150
    d.line([(mx, my), (700, 720)], fill=MUSC, width=int(26 - 10 * puxa))
    rotulo(d, 760, 790, "MUSCULINHO", 46, (255, 230, 230))
    # bolha da pele em cima (o arrepio)
    r = 10 + 30 * puxa
    d.ellipse([tx - r, 640 - r * 0.8, tx + r, 640 + r * 0.4], fill=PELE2, outline=O, width=3) if 140 < tx < 940 else None
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1150, "PELO EM PÉ = AR QUENTE PRESO", int(46 * k) + 1, AMARELO)


def camundongo(d, cx, cy, s, T, pelo=0.0):
    d.ellipse([cx - 150 * s, cy - 90 * s, cx + 150 * s, cy + 90 * s], fill=(200, 200, 210), outline=O, width=5)
    d.ellipse([cx + 90 * s, cy - 150 * s, cx + 170 * s, cy - 70 * s], fill=(230, 180, 190), outline=O, width=4)
    d.ellipse([cx + 150 * s, cy - 30 * s, cx + 180 * s, cy], fill=O)
    d.line([(cx - 150 * s, cy + 20 * s), (cx - 300 * s, cy - 40 * s + math.sin(T * 3) * 20 * s)],
           fill=(230, 160, 170), width=max(3, int(8 * s)))
    n = int(pelo * 22)
    for i in range(n):
        x = cx - 120 * s + i * 11 * s
        d.line([(x, cy - 70 * s), (x - 8 * s, cy - (100 + 20 * pelo) * s)], fill=(170, 170, 185), width=max(2, int(5 * s)))


def c_bonus(d, img, t, T):
    g = ease(min(1, max(0, t - 0.4) / 1.6))
    camundongo(d, 540, 900, 1.3, T, pelo=g)
    # nervo com faísca
    d.line([(160, 640), (320, 720), (300, 790), (420, 860)], fill=AMARELO, width=8)
    brilhos(d, 420, 860, 50, T, n=6)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 700, 640, "HARVARD · 2020", int(46 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1150, "PELO NOVO CRESCENDO", int(52 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_arrepio(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ARREPIOU!", titulo_y=400, desenho=g_arrepio, fundo=(FRIO1, FRIO2),
         fala="Seu arrepio é resto de quando seus ancestrais eram peludos!"),
    dict(tipo="fato", titulo="O MÚSCULO", desenho=c_musculo, fundo=((150, 70, 80), (34, 14, 18)),
         fala="Um musculinho puxa cada pelo de pé. Em bicho peludo, isso segura o calor."),
    dict(tipo="fato", titulo="O BÔNUS", desenho=c_bonus, fundo=((70, 80, 130), (14, 16, 34)),
         fala="Em camundongos, ele ainda acorda o pelo novo. Arrepio com bônus!"),
    dict(tipo="cta", titulo="ARREPIOU!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(FRIO1, FRIO2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Porque seu arrepio..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "arrepio.mp4"))
