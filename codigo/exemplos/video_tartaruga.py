"""Tartaruga que respira pelo bumbum (BICHOS INSANOS #31). Vídeo ÚNICO do dia (sem Parte 1/2), "ADIVINHA" A ou B
(decisão de 16/12/2026: 1 bicho + 3 "Faz o teste" por dia). Resposta certa: B.
Fatos: a tartaruga-do-rio-Fitzroy (Rheodytes leukops, Queensland/Austrália) tira oxigênio da água pela cloaca
(respiração cloacal), até ~70% do oxigênio por via aquática (tese/estudos de Gordos et al., core.ac.uk 15006295) e fica
dias seguidos submersa (Scientific American "Butt-breathing turtle"; James Cook University, nov/2014; mergulhos de 2,2 a
3,8 dias registrados). Sapo (A) é só a alternativa errada."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_cavalo_marinho_p1 import cartao
from video_braco_sobe import membro

SERIE = "BICHOS INSANOS #31"
CASCO = (140, 104, 60); CASCO2 = (98, 70, 40); PELE = (130, 175, 110); PELE2 = (90, 135, 80); BAR = (235, 215, 160)
A1 = (60, 200, 200); A2 = (8, 50, 80)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def tartaruga(d, cx, cy, s, T, nada=1.0, pisca=True):
    """Perfil, cabeça pra esquerda, bumbum pra direita; (cx, cy) = centro da base do casco. Retorna o bumbum."""
    P = lambda x, y: (cx + x * s, cy + y * s)
    w = max(3, int(7 * s))
    f = math.sin(T * 4) * 18 * nada
    for x, dx in ((-95, -25), (110, 25)):  # patas de trás do desenho
        membro(d, [P(x + 25, 20), P(x + 25 + dx - f * .6, 80)], 34 * s, PELE2)
    membro(d, [P(150, 18), P(196, 30), P(226, 22 + f * .4)], 18 * s, PELE)  # rabo
    membro(d, [P(-130, 5), P(-200, -30)], 52 * s, PELE)  # pescoço
    a, b = P(-232, -48)
    d.ellipse([a - 52 * s, b - 40 * s, a + 52 * s, b + 40 * s], fill=PELE, outline=O, width=w)
    d.polygon([P(-272, -62), P(-304, -44), P(-270, -28)], fill=PELE, outline=O)
    ex, ey = P(-246, -60)
    if pisca and T % 2.7 < .12:
        d.line([(ex - 13 * s, ey), (ex + 13 * s, ey)], fill=O, width=w)
    else:
        d.ellipse([ex - 15 * s, ey - 15 * s, ex + 15 * s, ey + 15 * s], fill=(255, 255, 255), outline=O, width=max(2, int(4 * s)))
        d.ellipse([ex - 11 * s, ey - 7 * s, ex + 3 * s, ey + 9 * s], fill=O)
    d.arc([a - 46 * s, b - 14 * s, a - 4 * s, b + 22 * s], 30, 130, fill=O, width=max(2, int(5 * s)))
    d.rounded_rectangle([*P(-165, -14), *P(168, 40)], radius=int(26 * s), fill=BAR, outline=O, width=w)
    d.pieslice([*P(-185, -150), *P(185, 170)], 180, 360, fill=CASCO, outline=O, width=w)
    for x in (-100, 0, 100):
        h = 160 * math.sqrt(1 - (x / 185) ** 2)
        pts = [P(x - 34, 0), P(x - 42, -h * .45), P(x * .92, -h * .8), P(x + 42, -h * .45), P(x + 34, 0)]
        d.polygon(pts, fill=CASCO2, outline=O)
    for x, dx in ((-110, -30), (95, 30)):
        membro(d, [P(x, 28), P(x + dx + f, 98)], 38 * s, PELE)
    return P(182, 12)


def sapo(d, cx, cy, s, T):
    w = max(3, int(6 * s)); V = (110, 200, 90); V2 = (200, 235, 160)
    for sx in (-1, 1):
        d.ellipse([cx + sx * 100 * s - 55 * s, cy + 30 * s, cx + sx * 100 * s + 55 * s, cy + 150 * s], fill=V, outline=O, width=w)
        for k in (-26, 0, 26):
            d.ellipse([cx + sx * 100 * s + (k - 16) * s, cy + 134 * s, cx + sx * 100 * s + (k + 16) * s, cy + 162 * s], fill=V, outline=O, width=max(2, int(4 * s)))
    d.ellipse([cx - 105 * s, cy - 60 * s, cx + 105 * s, cy + 150 * s], fill=V, outline=O, width=w)
    inf = 1 + .1 * math.sin(T * 4)
    d.ellipse([cx - 62 * s * inf, cy + 10 * s, cx + 62 * s * inf, cy + 135 * s], fill=V2)
    d.ellipse([cx - 120 * s, cy - 130 * s, cx + 120 * s, cy + 35 * s], fill=V, outline=O, width=w)
    for sx in (-1, 1):
        ex, ey = cx + sx * 66 * s, cy - 125 * s
        d.ellipse([ex - 40 * s, ey - 40 * s, ex + 40 * s, ey + 40 * s], fill=V, outline=O, width=w)
        d.ellipse([ex - 25 * s, ey - 25 * s, ex + 25 * s, ey + 25 * s], fill=(255, 255, 255), outline=O, width=max(2, int(4 * s)))
        d.ellipse([ex - 12 * s, ey - 12 * s, ex + 12 * s, ey + 14 * s], fill=O)
    d.arc([cx - 78 * s, cy - 80 * s, cx + 78 * s, cy + 12 * s], 20, 160, fill=O, width=w)


def bolha(d, x, y, r, cor=(200, 245, 255)):
    d.ellipse([x - r, y - r, x + r, y + r], outline=O, width=9)
    d.ellipse([x - r + 3, y - r + 3, x + r - 3, y + r - 3], outline=cor, width=6)
    d.arc([x - r * .6, y - r * .6, x + r * .6, y + r * .6], 190, 260, fill=(255, 255, 255), width=5)


def g_adivinha(d, img, t, T, label=True):
    etiqueta(d)
    cartao(d, 285, 870, "A")
    sapo(d, 285, 930, 1.12, T)
    cartao(d, 795, 870, "B")
    x, y = tartaruga(d, 818, 930, .68, T)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 640, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def c_bumbum(d, img, t, T):
    selo(d)
    cx = 440 + math.sin(T * 1.2) * 10
    bx, by = tartaruga(d, cx, 900 + math.sin(T * 2) * 10, 1.3, T)
    # oxigênio entrando pelo bumbum
    for i in range(6):
        u = (T * .55 + i / 6) % 1
        x = 1060 - (1060 - bx) * u; y = by + (1 - u) * math.sin(i * 2.1) * 190
        r = 40 - 22 * u
        bolha(d, x, y, r)
        if r > 25: rotulo(d, x, y, "O2", int(r * .8), (255, 255, 255), traduzir=False)
    f = 8 * math.sin(T * 8)
    seta(d, bx + 150 + f, by - 170 + f, bx + 40 + f, by - 50 + f, AMARELO, 20)
    k = pop(min(1, max(0, t - 0.9) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 590, "TARTARUGA DA AUSTRÁLIA", int(50 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 2.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1190, "ATÉ 70% DO OXIGÊNIO", int(60 * k) + 1, AMARELO)


def c_dias(d, img, t, T):
    selo(d)
    # superfície lá em cima e fundo do rio
    for k, c in ((0, (255, 255, 255)), (16, (150, 220, 250))):
        d.line([(x, 540 + k + math.sin(x / 60 + T * 2) * 10) for x in range(0, 1100, 20)], fill=c, width=10)
    d.rectangle([0, 1130, 1080, 1920], fill=(150, 120, 80)); d.line([(0, 1130), (1080, 1130)], fill=O, width=8)
    for x, r in ((70, 50), (930, 70), (1040, 44)):
        d.pieslice([x - r, 1130 - r, x + r, 1130 + r], 180, 360, fill=(120, 125, 135), outline=O, width=7)
    for i, x in enumerate((150, 860)):
        pts = [(x + math.sin(T * 1.6 + i + k * .4) * 4 * k, 1130 - 32 * k) for k in range(8)]
        d.line(pts, fill=O, width=24); d.line(pts, fill=(60, 160, 90), width=14)
    bx, by = tartaruga(d, 500, 1025, 1.05, T, nada=.15)
    for i in range(4):
        u = (T * .5 + i / 4) % 1
        bolha(d, bx + 250 * (1 - u) + 10, by - 20 + math.sin(i * 3) * 60 * (1 - u), 24 - 12 * u)
    # sol e lua se revezando + calendário
    n = min(3, 1 + int(t / 1.0))
    u = (t % 1.0)
    k = 1 + .12 * max(0, 1 - u * 4)
    x, y = 540, 720
    d.rounded_rectangle([x - 130 * k, y - 110 * k, x + 130 * k, y + 110 * k], radius=24, fill=(255, 250, 240), outline=O, width=8)
    d.rounded_rectangle([x - 130 * k, y - 110 * k, x + 130 * k, y - 46 * k], radius=24, fill=(240, 80, 70), outline=O, width=8)
    rotulo(d, x, y - 78 * k, "DIA", int(44 * k), (255, 255, 255))
    rotulo(d, x, y + 34 * k, str(n), int(120 * k), AMARELO, traduzir=False)
    k = pop(min(1, max(0, t - 0.5) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1215, "SNORKEL DE BUMBUM!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="BUMBUM!", titulo_y=400, desenho=g_adivinha, fundo=(A1, A2),
         fala="Adivinha: qual desses bichos respira pelo bumbum? A ou B?"),
    dict(tipo="fato", titulo="É O B!", desenho=c_bumbum, fundo=((90, 150, 240), (14, 30, 96)),
         fala="É o B! Essa tartaruga da Austrália puxa o oxigênio da água pelo bumbum!"),
    dict(tipo="fato", titulo="SEM SUBIR", desenho=c_dias, fundo=((110, 190, 150), (14, 66, 70)),
         fala="Assim, ela consegue passar dias sem subir pra respirar. Snorkel de bumbum!"),
    dict(tipo="cta", titulo="BUMBUM!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(A1, A2),
         fala="Segue a Maia: amanhã tem outro bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "tartaruga.mp4"))
