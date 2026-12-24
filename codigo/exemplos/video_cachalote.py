"""Cachalote: dorme parado, na vertical, no meio do mar (BICHOS INSANOS #39). Vídeo ÚNICO do dia (sem Parte 1/2), "ADIVINHA" A ou B.
A = polvo, B = cachalote. Resposta certa: B.
Fatos: cachalotes dormem em cochilos curtos boiando na vertical, parados, com a cabeça perto da superfície, em grupo; nos
dados de 59 baleias com sensores (562 horas), esse descanso ocupou só ~7% do tempo (Miller et al., Current Biology, fev/2008;
University of St Andrews "Drifting off to sleep"; National Geographic). O cachalote tem o cérebro mais pesado do reino
animal, ~9 kg, cerca de 6 vezes o humano (~1,4 kg) (Guinness World Records "Heaviest brain")."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_cavalo_marinho_p1 import cartao
import idioma

SERIE = "BICHOS INSANOS #39"
BALEIA = (95, 105, 130); BALEIA2 = (150, 160, 185)
POLVO = (235, 110, 90); POLVO2 = (255, 170, 140)
MAR = (40, 110, 190); MAR2 = (20, 60, 130)
CEREBRO = (250, 165, 180); CEREBRO2 = (205, 105, 130)
F1 = (90, 180, 235); F2 = (10, 40, 110)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def cachalote(d, cx, cy, s, T, ang=0.0, olho_fechado=False):
    """Cachalote; (cx, cy) = centro do corpo; ang em graus (0 = nadando pra direita, -90 = cabeça pra cima)."""
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    w = max(5, int(8 * s))

    def P(x, y):
        return (cx + (x * ca - y * sa) * s, cy + (x * sa + y * ca) * s)

    sw = 18 * math.sin(T * 2.2)
    # cauda (nadadeira em V)
    cauda = [(-250, 0), (-330, -70 + sw), (-300, 0), (-330, 70 + sw)]
    d.polygon([P(*p) for p in cauda], fill=BALEIA, outline=O, width=w)
    # corpo afinando + cabeçona quadrada
    corpo = [(-255, -14), (-120, -55), (40, -82), (210, -86), (250, -70), (262, -30), (262, 40), (245, 72),
             (200, 84), (40, 82), (-120, 52), (-255, 14)]
    d.polygon([P(*p) for p in corpo], fill=BALEIA, outline=O, width=w)
    barriga = [(-200, 18), (-80, 46), (60, 70), (190, 74), (60, 82), (-120, 52)]
    d.polygon([P(*p) for p in barriga], fill=BALEIA2)
    # mandíbula fininha embaixo da cabeça
    d.line([P(70, 64), P(225, 62)], fill=O, width=w)
    for k in range(5):
        x = 95 + k * 28
        d.polygon([P(x, 62), P(x + 8, 50), P(x + 16, 62)], fill=(255, 255, 255), outline=O)
    # rugas no corpo
    for k in range(3):
        x = -60 - k * 45
        d.line([P(x, -30), P(x - 10, 20)], fill=BALEIA2, width=max(3, w - 3))
    # nadadeira peitoral
    d.polygon([P(30, 50), P(-20, 110), P(-40, 95), P(0, 50)], fill=BALEIA, outline=O, width=max(3, w - 2))
    ex, ey = P(60, 30)
    if olho_fechado or T % 3.1 < .12:
        d.arc([ex - 12 * s, ey - 8 * s, ex + 12 * s, ey + 10 * s], 10, 170, fill=O, width=max(3, w - 2))
    else:
        el(d, ex, ey, 10 * s, 10 * s, O, 0); el(d, ex + 3 * s, ey - 3 * s, 3 * s, 3 * s, (255, 255, 255), 0)


def polvo(d, cx, cy, s, T):
    """Polvo de frente; (cx, cy) = centro da cabeça."""
    w = max(5, int(8 * s))
    for k in range(8):
        x0 = cx + (-105 + k * 30) * s
        pts = []
        for j in range(8):
            u = j / 7
            pts.append((x0 + (k - 3.5) * 22 * u * s + 18 * math.sin(T * 3 + k + u * 5) * s, cy + (70 + 150 * u) * s))
        d.line(pts, fill=O, width=int(30 * s) + 8, joint="curve")
        d.line(pts, fill=POLVO, width=int(30 * s), joint="curve")
    el(d, cx, cy, 115 * s, 110 * s, POLVO, w)
    el(d, cx - 35 * s, cy - 40 * s, 22 * s, 14 * s, POLVO2, 0)
    for sx in (-1, 1):
        ex = cx + sx * 42 * s; ey = cy + 20 * s
        el(d, ex, ey, 22 * s, 24 * s, (255, 255, 255), max(3, w - 3)); el(d, ex, ey + 4 * s, 10 * s, 12 * s, O, 0)


def zzz(d, x, y, T, s=1.0):
    for k in range(3):
        u = (T * .8 + k / 3) % 1
        rotulo(d, x + 30 * k * s, y - 90 * u * s, "z", int((34 + 16 * k) * s), (255, 255, 255), traduzir=False)


def g_adivinha(d, img, t, T, label=True, resposta=0.0):
    etiqueta(d)
    cartao(d, 285, 870, "A", ok=False if resposta else None, k=resposta)
    d.rectangle([60, 960, 510, 1130], fill=MAR)
    polvo(d, 285, 880, .62, T)
    cartao(d, 795, 870, "B", ok=True if resposta else None, k=resposta)
    d.rectangle([570, 730, 1020, 1130], fill=MAR)
    d.line([(570, 730), (1020, 730)], fill=(200, 235, 255), width=7)
    cachalote(d, 795, 935, .56, T, ang=-90)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 540, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def c_resposta(d, img, t, T):
    selo(d)
    y = 600
    d.rectangle([0, y, 1080, 1920], fill=MAR)
    d.line([(0, y), (1080, y)], fill=(200, 235, 255), width=8)
    for i, x in enumerate((230, 540, 850)):
        bob = 8 * math.sin(T * 1.5 + i)
        cachalote(d, x, y + 235 + bob, .68, T, ang=-90 + 4 * math.sin(T + i), olho_fechado=True)
        zzz(d, x + 30, y - 20, T + i * .4)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05: rotulo(d, 540, 1238, "DORME NA VERTICAL!", int(56 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 3.2) / .4))
    if k > .05: rotulo(d, 540, 1150, "SÓ ~7% DO TEMPO", int(52 * k) + 1, (255, 255, 255))


def cerebro(d, cx, cy, r, T):
    el(d, cx, cy, r * 1.25, r, CEREBRO, max(5, int(r / 15)))
    d.line([(cx, cy - r * .95), (cx, cy + r * .9)], fill=CEREBRO2, width=max(3, int(r / 18)))
    for k in range(4):
        yy = cy - r * .55 + k * r * .35
        for x0, x1 in ((cx - r * 1.0, cx - r * .12), (cx + r * .12, cx + r * 1.0)):
            d.arc([x0, yy - r * .18, x1, yy + r * .18], 200, 340, fill=CEREBRO2, width=max(3, int(r / 20)))


def c_cerebro(d, img, t, T):
    selo(d)
    cachalote(d, 540, 640, .62, T)
    gx, gy = 540 + 150 * .62, 640 - 20 * .62
    r = (34 + 5 * math.sin(T * 6))
    d.ellipse([gx - r, gy - r, gx + r, gy + r], outline=AMARELO, width=7)
    k = ease(min(1, max(0, t - .4) / .6))
    if k > .05:
        cerebro(d, 330, 960, 150 * k, T)
        rotulo(d, 330, 1150, "~9 KG", int(56 * k) + 1, (255, 255, 255), traduzir=False)
    k2 = ease(min(1, max(0, t - 1.4) / .5))
    if k2 > .05:
        cerebro(d, 820, 1000, 62 * k2, T)
        rotulo(d, 820, 1150, "VOCÊ: ~" + idioma.num(1.4, 1) + " KG", int(46 * k2) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 2.6) / .4))
    if k > .05: rotulo(d, 540, 1238, "CABEÇÃO!", int(60 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="VERTICAL?", titulo_y=400, desenho=g_adivinha, fundo=(F1, F2),
         fala="Adivinha: qual desses bichos dorme parado, em pé, no meio do mar? A ou B?"),
    dict(tipo="fato", titulo="É O B!", desenho=c_resposta, fundo=((150, 215, 255), (60, 120, 200)),
         fala="É o B! O cachalote: cochila em pé, em grupo... e só uns sete por cento do tempo!"),
    dict(tipo="fato", titulo="CÉREBRO", desenho=c_cerebro, fundo=((120, 90, 200), (40, 20, 100)),
         fala="E ele tem o cérebro mais pesado do planeta: uns nove quilos, seis vezes o seu!"),
    dict(tipo="cta", titulo="VERTICAL?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "cachalote.mp4"))
