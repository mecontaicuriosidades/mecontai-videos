"""Castor: os dentes da frente são cor de LARANJA (BICHOS INSANOS #40). Vídeo ÚNICO do dia (sem Parte 1/2), "ADIVINHA" A ou B.
A = castor, B = coelho (pegadinha: também é roedor de dentão, mas os dentes dele são brancos). Resposta certa: A.
Fatos: o esmalte dos dentes do castor tem ferro, que deixa a frente dos dentes laranja e mais resistente ao desgaste e ao
ácido (Gordon et al., Science, fev/2015, Northwestern University "Making teeth tough: Beavers show way to improve our
enamel"; McGill Office for Science and Society "Beavers have metal teeth"); os dentes nunca param de crescer.
Debaixo d'água o castor fecha os lábios ATRÁS dos dentes da frente, assim roi e corta galhos sem a água entrar na boca
(National Park Service, Gates of the Arctic, "The Water Wizard")."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_cavalo_marinho_p1 import cartao

SERIE = "BICHOS INSANOS #40"
MARROM = (135, 85, 50); MARROM2 = (180, 125, 80); RABO = (75, 60, 55); RABO2 = (110, 90, 80)
LARANJA = (245, 140, 30); BRANCO = (250, 250, 245)
COELHO = (225, 225, 230); COELHO2 = (250, 200, 210)
TRONCO = (160, 110, 60); MADEIRA = (240, 205, 150)
RIO = (40, 130, 170); RIO2 = (20, 80, 120)
F1 = (110, 190, 110); F2 = (25, 85, 45)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def castor(d, cx, cy, s, T, lado=1, labios=False, roi=0.0):
    """Castor sentado de lado; (cx, cy) = centro do corpo. lado=1 olha pra direita.
    labios=True: lábios fechados atrás dos dentes (modo mergulho)."""
    w = max(5, int(8 * s))
    L = lado

    def X(x): return cx + L * x * s

    def Y(y): return cy + y * s

    # rabo achatado (raquete) atrás
    sw = 6 * math.sin(T * 2)
    d.rounded_rectangle([min(X(-120), X(-260)), Y(40 + sw), max(X(-120), X(-260)), Y(110 + sw)], radius=int(30 * s),
                        fill=RABO, outline=O, width=w)
    for k in range(4):
        xx = X(-150 - k * 28)
        d.line([(xx, Y(50 + sw)), (xx, Y(100 + sw))], fill=RABO2, width=max(2, w - 4))
    # corpo
    el(d, cx, cy, 130 * s, 120 * s, MARROM, w)
    el(d, X(25), Y(30), 70 * s, 70 * s, MARROM2, 0)
    # pé
    el(d, X(40), Y(115), 55 * s, 20 * s, RABO, max(3, w - 2))
    # cabeça
    hx, hy = X(115), Y(-95 + 4 * math.sin(T * 3) * roi)
    el(d, hx, hy, 85 * s, 75 * s, MARROM, w)
    el(d, hx - L * 55 * s, hy - 55 * s, 20 * s, 18 * s, MARROM2, max(3, w - 3))  # orelha
    # focinho
    fx, fy = hx + L * 60 * s, hy + 18 * s
    el(d, fx, fy, 42 * s, 32 * s, MARROM2, max(3, w - 2))
    el(d, fx + L * 30 * s, fy - 16 * s, 14 * s, 10 * s, O, 0)  # nariz
    for k in (-1, 1):  # bigode
        d.line([(fx + L * 10 * s, fy + k * 4 * s), (fx + L * 70 * s, fy + k * 18 * s - 6 * s)], fill=O, width=max(2, int(3 * s)))
    # dentões laranja
    tx = fx + L * 12 * s; ty = fy + 26 * s
    for k in range(2):
        x0 = tx + L * (k * 23 - 24) * s
        x1 = x0 + L * 22 * s
        d.rectangle([min(x0, x1), ty, max(x0, x1), ty + 55 * s], fill=LARANJA, outline=O, width=max(3, w - 3))
    if labios:  # lábios fechando ATRÁS dos dentes
        d.arc([fx - 40 * s, ty - 10 * s, fx + 30 * s, ty + 40 * s], 200, 340, fill=O, width=max(4, w - 1))
        d.line([(fx - L * 30 * s, ty + 18 * s), (fx + L * 2 * s, ty + 18 * s)], fill=(240, 120, 140), width=max(4, int(8 * s)))
    # olho
    ex, ey = hx + L * 20 * s, hy - 15 * s
    if T % 3.3 < .12:
        d.line([(ex - 12 * s, ey), (ex + 12 * s, ey)], fill=O, width=max(3, w - 3))
    else:
        el(d, ex, ey, 11 * s, 12 * s, O, 0); el(d, ex + 3 * s, ey - 4 * s, 4 * s, 4 * s, (255, 255, 255), 0)
    # patinhas da frente
    el(d, X(110), Y(-5), 22 * s, 18 * s, RABO, max(3, w - 3))
    return (tx, ty)


def coelho(d, cx, cy, s, T):
    """Coelho sentado de frente; (cx, cy) = centro do corpo."""
    w = max(5, int(8 * s))
    el(d, cx, cy, 115 * s, 120 * s, COELHO, w)
    hx, hy = cx, cy - 145 * s
    for k in (-1, 1):  # orelhas
        a = .12 * math.sin(T * 2 + k)
        x0 = hx + k * 35 * s
        d.ellipse([x0 - 22 * s + a * 60 * s, hy - 210 * s, x0 + 22 * s + a * 60 * s, hy - 40 * s], fill=COELHO, outline=O, width=w)
        d.ellipse([x0 - 10 * s + a * 60 * s, hy - 190 * s, x0 + 10 * s + a * 60 * s, hy - 60 * s], fill=COELHO2)
    el(d, hx, hy, 85 * s, 75 * s, COELHO, w)
    for k in (-1, 1):
        el(d, hx + k * 32 * s, hy - 12 * s, 11 * s, 13 * s, O, 0)
        el(d, hx + k * 32 * s + 3 * s, hy - 16 * s, 4 * s, 4 * s, (255, 255, 255), 0)
    el(d, hx, hy + 18 * s, 12 * s, 9 * s, COELHO2, max(3, w - 4))
    for k in range(2):  # dentes brancos
        x0 = hx + (k * 16 - 16) * s
        d.rectangle([x0, hy + 30 * s, x0 + 15 * s, hy + 60 * s], fill=BRANCO, outline=O, width=max(3, w - 4))
    el(d, cx - 55 * s, cy + 110 * s, 40 * s, 18 * s, COELHO, max(3, w - 3))
    el(d, cx + 55 * s, cy + 110 * s, 40 * s, 18 * s, COELHO, max(3, w - 3))


def g_adivinha(d, img, t, T, label=True, resposta=0.0):
    etiqueta(d)
    cartao(d, 285, 870, "A", ok=True if resposta else None, k=resposta)
    castor(d, 290, 950, .85, T, lado=1)
    cartao(d, 795, 870, "B", ok=False if resposta else None, k=resposta)
    coelho(d, 795, 990, .78, T)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 540, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def tronco(d, cx, cy, h, roido=0.0):
    """Tronco em pé; roido (0..1) = cintura roída no meio."""
    m = 70 - 45 * roido
    pts_e = [(cx - 70, cy - h), (cx - 70, cy - 40), (cx - m, cy), (cx - 70, cy + 40), (cx - 70, cy + 260)]
    pts_d = [(cx + 70, cy + 260), (cx + 70, cy + 40), (cx + m, cy), (cx + 70, cy - 40), (cx + 70, cy - h)]
    d.polygon(pts_e + pts_d, fill=TRONCO, outline=O, width=7)
    if roido > .05:
        d.polygon([(cx - 69, cy - 40), (cx - m, cy), (cx - 69, cy + 40)], fill=MADEIRA)
        d.polygon([(cx + 69, cy - 40), (cx + m, cy), (cx + 69, cy + 40)], fill=MADEIRA)
    for k in range(3):
        y = cy - h + 60 + k * 90
        d.arc([cx - 40, y, cx + 10, y + 50], 90, 270, fill=(110, 70, 35), width=5)


def c_resposta(d, img, t, T):
    selo(d)
    k0 = ease(min(1, t / .6))
    tronco(d, 830, 880, 340, roido=min(1, t / 3))
    tx, ty = castor(d, 380, 930, 1.35, T, lado=1, roi=1)
    for i in range(5):  # lasquinhas
        u = (T * 1.3 + i / 5) % 1
        x = 700 + 60 * math.sin(i * 2.1) + 30 * u; y = 860 + 260 * u
        d.rectangle([x, y, x + 18, y + 10], fill=MADEIRA, outline=O, width=3)
    r = (60 + 6 * math.sin(T * 6))
    d.ellipse([tx - r, ty - r + 20, tx + r, ty + r + 20], outline=AMARELO, width=8)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05: rotulo(d, 400, 620, "DENTE LARANJA!", int(56 * k) + 1, LARANJA)
    k = pop(min(1, max(0, t - 2.2) / .4))
    if k > .05: rotulo(d, 540, 1238, "FERRO NO ESMALTE", int(58 * k) + 1, AMARELO)


def c_mergulho(d, img, t, T):
    selo(d)
    d.rectangle([0, 560, 1080, 1300], fill=RIO)
    d.line([(0, 560), (1080, 560)], fill=(190, 235, 255), width=8)
    d.rectangle([0, 1180, 1080, 1300], fill=RIO2)
    # galho na boca
    d.line([(560, 880), (1010, 760)], fill=O, width=40); d.line([(560, 880), (1010, 760)], fill=TRONCO, width=28)
    tx, ty = castor(d, 330, 930, 1.25, T, lado=1, labios=True, roi=1)
    for i in range(6):  # bolhas
        u = (T * .7 + i / 6) % 1
        x = 300 + 70 * i + 15 * math.sin(T * 3 + i); y = 1150 - 560 * u
        if y > 590: d.ellipse([x - 14, y - 14, x + 14, y + 14], outline=(220, 245, 255), width=5)
    r = (55 + 6 * math.sin(T * 6))
    d.ellipse([tx - 30 - r, ty - r + 15, tx - 30 + r, ty + r + 15], outline=AMARELO, width=8)
    k = pop(min(1, max(0, t - .4) / .4))
    if k > .05: rotulo(d, 540, 1100, "LÁBIOS ATRÁS DOS DENTES", int(52 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 2.6) / .4))
    if k > .05: rotulo(d, 540, 1238, "BOCA DE ZÍPER!", int(60 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="LARANJA?", titulo_y=400, desenho=g_adivinha, fundo=(F1, F2),
         fala="Adivinha: qual desses bichos tem os dentes cor de laranja? A ou B?"),
    dict(tipo="fato", titulo="É O A!", desenho=c_resposta, fundo=((255, 205, 130), (190, 95, 40)),
         fala="É o A! O castor! O laranja é ferro no esmalte, que deixa o dentão mais duro."),
    dict(tipo="fato", titulo="MERGULHO", desenho=c_mergulho, fundo=((150, 215, 240), (40, 110, 160)),
         fala="E ele roi debaixo d'água de boca fechada: os lábios fecham atrás dos dentes. Boca de zíper!"),
    dict(tipo="cta", titulo="LARANJA?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "castor.mp4"))
