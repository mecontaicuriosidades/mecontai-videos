"""Tatu-galinha, Parte 1 (BICHOS INSANOS #30). ESTRATÉGIA DA SEMANA 14/12: "ADIVINHA" (A ou B) no 1º segundo, resposta em
~5 s, fato + virada, 15–20 s, loop. Convite sem a palavra proibida.
Fatos: o tatu-galinha (Dasypus novemcinctus, comum no Brasil) quase sempre tem 4 filhotes idênticos, de um único óvulo
que se divide (Florida Museum of Natural History "Five facts: nine-banded armadillo"; Library of Congress "Everyday
Mysteries"; Olhar Digital 30/01/2025); no susto pula reto pro alto, 3–4 pés (~1 m) segundo a Library of Congress e
4–5 pés segundo o Florida Museum — a fala usa "um metro". Coelho (B) é só a alternativa errada.
Os desenhos tatu/chao/etiqueta/selo/SERIE são importados pela P2."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_cavalo_marinho_p1 import cartao
import idioma

SERIE = "BICHOS INSANOS #30"
CASCO = (176, 140, 112); CASCO2 = (120, 88, 68); PELE = (228, 186, 160); ROSA = (245, 165, 160)
CE1 = (250, 190, 90); CE2 = (120, 52, 24)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def chao(d, y=1150, cor=(150, 92, 48), cor2=(90, 150, 60)):
    d.rectangle([0, y, 1080, 1920], fill=cor)
    d.line([(0, y), (1080, y)], fill=O, width=8)
    for i in range(14):
        x = 30 + i * 80
        for k in (-14, 0, 14):
            d.line([(x, y), (x + k, y - 34 - (i % 3) * 8)], fill=cor2, width=8)


def tatu(d, cx, cy, s, T, lado=1, anda=0.0, incha=0.0, pula=0.0, cor=CASCO, fechado=False):
    """Tatu-galinha de perfil; (cx, cy) = meio do corpo, patas em cy+120*s; lado 1 = focinho pra direita.
    anda: patas mexendo; incha 0..1: barriga cheia de ar; pula: patas esticadas pra baixo."""
    L = lado
    P = lambda x, y: (cx + x * s * L, cy + y * s)
    w = max(3, int(7 * s))

    def capsula(pts, r, c):
        pts = [P(*p) for p in pts]
        for e, col in ((w, O), (0, c)):
            rr = r * s + e
            d.line(pts, fill=col, width=max(1, int(rr * 2)), joint="curve")
            for x, y in pts:
                d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=col)

    def elip(x, y, rx, ry, c, borda=True):
        a, b = P(x, y)
        d.ellipse([a - rx * s, b - ry * s, a + rx * s, b + ry * s], fill=c, outline=O if borda else None, width=w if borda else 0)

    # rabo com anéis (do grosso pro fino)
    bal = math.sin(T * 3) * 10
    rabo = [(-140, 40), (-185, 58), (-228, 66 + bal * .3), (-268, 62 + bal * .6), (-305, 48 + bal)]
    for e, c in ((w / s, O), (0, cor)):
        for i in range(len(rabo) - 1):
            for k in range(8):
                u = k / 8; x = rabo[i][0] + (rabo[i + 1][0] - rabo[i][0]) * u; y = rabo[i][1] + (rabo[i + 1][1] - rabo[i][1]) * u
                r = 26 - 5 * (i + u) + e
                a, b = P(x, y); d.ellipse([a - r * s, b - r * s, a + r * s, b + r * s], fill=c)
    for i, (x, y) in enumerate(rabo[1:4]):
        r = 19 - 5 * i
        d.line([P(x, y - r), P(x, y + r)], fill=CASCO2, width=max(2, int(6 * s)))
    # patas com garras
    for i, x in enumerate((-95, -45, 65, 110)):
        f = math.sin(T * 9 + i * 1.7) * 24 * anda
        pe = (x + f + (10 if pula else 0), 112 + 45 * pula - max(0, f) * .4)
        capsula([(x, 60), pe], 17, PELE)
        for k in (0, 12, 24):
            d.line([P(pe[0] + k, pe[1] + 8), P(pe[0] + k + 14, pe[1] + 22)], fill=(255, 245, 225), width=max(3, int(8 * s)))
    # barriga
    elip(0, 48, 138 + 22 * incha, 52 + 62 * incha, PELE)
    # cabeça: cone até o focinho
    capsula([(150, 28), (172, 34)], 46, PELE)
    for e, c in ((w / s, O), (0, PELE)):
        for k in range(14):
            u = k / 13; r = 42 - 28 * u + e
            a, b = P(175 + 105 * u, 36 + 34 * u); d.ellipse([a - r * s, b - r * s, a + r * s, b + r * s], fill=c)
    elip(284, 70, 13, 12, ROSA)
    # placa da testa, orelhas
    elip(172, 8, 40, 24, cor)
    for x in (140, 172):
        a = [P(x - 18, -8), P(x - 14, -78), P(x + 4, -92), P(x + 20, -74), P(x + 20, -6)]
        d.polygon(a, fill=ROSA, outline=O); d.line(a + [a[0]], fill=O, width=w, joint="curve")
    # olho e boca
    if fechado:
        d.line([P(190, 28), P(214, 30)], fill=O, width=w)
    else:
        elip(203, 26, 15, 16, (255, 255, 255)); elip(207, 28, 7, 9, O, False)
    d.line([P(225, 78), P(255, 80)], fill=O, width=max(2, int(5 * s)))
    # casco: cúpula com cintas
    x0, y0 = P(-165, -125) if L == 1 else P(165, -125)
    x1, y1 = P(165, 190) if L == 1 else P(-165, 190)
    d.pieslice([x0 - w, y0 - w, x1 + w, y1 + w], 180, 360, fill=O)
    d.pieslice([x0, y0, x1, y1], 180, 360, fill=cor)
    d.line([P(-165, 34), P(165, 34)], fill=O, width=w)
    for i in range(9):
        x = -64 + i * 16
        h = 157 * math.sqrt(max(0, 1 - (x / 165) ** 2))
        d.line([P(x * 1.06, 30), P(x * .92, 34 - h + 8)], fill=CASCO2, width=max(2, int(6 * s)))
    for x, y in ((-125, 0), (-100, -35), (-95, 8), (-128, -25), (105, -30), (128, -2), (98, 6)):
        elip(x, y, 8, 7, CASCO2, False)


def coelho(d, cx, cy, s, T):
    w = max(3, int(6 * s)); B = (250, 245, 240)
    for sx in (-1, 1):
        a = cx + sx * 36 * s; dx = sx * math.sin(T * 3) * 5 * s
        d.ellipse([a - 24 * s + dx, cy - 250 * s, a + 24 * s + dx, cy - 70 * s], fill=B, outline=O, width=w)
        d.ellipse([a - 11 * s + dx, cy - 225 * s, a + 11 * s + dx, cy - 95 * s], fill=ROSA)
    d.ellipse([cx - 92 * s, cy + 0 * s, cx + 92 * s, cy + 175 * s], fill=B, outline=O, width=w)
    for sx in (-1, 1):
        d.ellipse([cx + sx * 50 * s - 40 * s, cy + 140 * s, cx + sx * 50 * s + 40 * s, cy + 185 * s], fill=B, outline=O, width=w)
    d.ellipse([cx - 88 * s, cy - 105 * s, cx + 88 * s, cy + 50 * s], fill=B, outline=O, width=w)
    for sx in (-1, 1):
        e = cx + sx * 36 * s
        d.ellipse([e - 12 * s, cy - 48 * s, e + 12 * s, cy - 18 * s], fill=O)
        d.ellipse([e - 2 * s, cy - 44 * s, e + 7 * s, cy - 34 * s], fill=(255, 255, 255))
        for k in (-8, 6):
            d.line([(cx + sx * 24 * s, cy + (4 + k * .3) * s), (cx + sx * 74 * s, cy + k * s)], fill=(150, 140, 140), width=max(2, int(4 * s)))
    d.polygon([(cx - 11 * s, cy - 10 * s), (cx + 11 * s, cy - 10 * s), (cx, cy + 4 * s)], fill=ROSA, outline=O)


def g_adivinha(d, img, t, T, label=True):
    etiqueta(d)
    cartao(d, 285, 870, "A")
    tatu(d, 280, 915, 0.68, T, anda=0.4)
    cartao(d, 795, 870, "B")
    coelho(d, 810, 915, 0.95, T)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 640, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def c_quatro(d, img, t, T):
    selo(d)
    chao(d, 1130)
    # um óvulo que se divide em 4, e cada um vira um filhote
    g = ease(min(1, max(0, t - 0.9) / 1.0)); f = ease(min(1, max(0, t - 2.2) / 0.7))
    alvo = [(250, 690), (800, 690), (250, 960), (800, 960)]
    for i, (ax, ay) in enumerate(alvo):
        x = 540 + (ax - 540) * g; y = 800 + (ay - 800) * g
        if 0.05 < g < 1:
            d.line([(540, 800), (x, y)], fill=(255, 250, 235), width=8)
        if f < 0.5:
            r = (110 - 45 * g) * (1 - f)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 225, 190), outline=O, width=8)
            d.ellipse([x - r * .4, y - r * .4, x + r * .4, y + r * .4], fill=(250, 130, 110))
        else:
            tatu(d, x, y, 0.66 * f, T, anda=0.5, cor=(215, 160, 140))
    if g < 0.2:
        rotulo(d, 540, 990, "1 ÓVULO SÓ", 54, (255, 255, 255))
    k = pop(min(1, max(0, t - 2.6) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1225, "4 CÓPIAS IGUAIZINHAS!", int(54 * k) + 1, AMARELO)


def c_susto(d, img, t, T):
    selo(d)
    chao(d, 1150)
    u = (t % 1.5) / 1.5
    h = max(0, math.sin(min(1, u / 0.75) * math.pi)) * 300
    r = 150 - h * .25
    d.ellipse([470 - r, 1150, 470 + r, 1184], fill=(95, 56, 30))
    tatu(d, 470, 1035 - h, 1.0, T, pula=1 if h > 20 else 0)
    # régua de 1 metro
    d.line([(900, 1146), (900, 720)], fill=O, width=22); d.line([(900, 1146), (900, 720)], fill=(255, 255, 255), width=10)
    for i in range(5):
        y = 1146 - i * 106
        d.line([(870, y), (930, y)], fill=(255, 255, 255), width=8)
    rotulo(d, 900, 665, "1 METRO", 52, (255, 255, 255))
    if h > 60:
        for dx in (-110, 0, 110):
            d.line([(470 + dx, 1135), (470 + dx, 1135 - h * .4)], fill=(255, 255, 255), width=10)
    k = pop(min(1, max(0, t - 0.3) / 0.4))
    if k > 0.05:
        rotulo(d, 210, 570, "BUUU!", int(72 * k) + 1, (255, 120, 110))
    k2 = pop(min(1, max(0, t - 2.4) / 0.5))
    if k2 > 0.05:
        rotulo(d, 540, 1225, "TATU DE MOLA!", int(58 * k2) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="4 CLONES!", titulo_y=400, desenho=g_adivinha, fundo=(CE1, CE2),
         fala="Adivinha: qual bicho quase sempre nasce em quatro gêmeos idênticos? A ou B?"),
    dict(tipo="fato", titulo="É O A!", desenho=c_quatro, fundo=((110, 200, 190), (14, 60, 70)),
         fala="É o A, o tatu-galinha! Um óvulo só se divide em quatro filhotes iguaizinhos."),
    dict(tipo="fato", titulo="O SUSTO", desenho=c_susto, fundo=((130, 120, 220), (40, 24, 90)),
         fala="E, no susto, ele pula um metro pro alto! Tatu de mola!"),
    dict(tipo="cta", titulo="4 CLONES!", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520,
         desenho=c_cta, fundo=(CE1, CE2),
         fala="Segue a Maia: parte dois às seis, ainda mais louca! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "tatu_p1.mp4"))
