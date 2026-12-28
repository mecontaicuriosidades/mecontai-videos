"""Grilo: tem os OUVIDOS nas patas da frente, logo abaixo do joelho (BICHOS INSANOS #43). Vídeo ÚNICO do dia (sem
Parte 1/2), "ADIVINHA" A ou B. A = coelho (pegadinha: orelhão), B = grilo (resposta certa). Resposta certa: B.
Fatos: os ouvidos (tímpanos) do grilo ficam nas patas da frente, logo abaixo do "joelho" (Today I Found Out, "A Cricket's
Ears Are On Its Front Legs", 2012; Scientific American "Awesome Ears: The Weird World of Insect Hearing"; National
Geographic sobre os ouvidos nos joelhos de esperanças). O canto do grilo NÃO vem das pernas: ele esfrega uma asa na outra
(uma asa tem uma "lixa"/fileira de dentinhos e a outra um raspador) — Washington State University, Ask Dr. Universe,
"How do crickets make sound?" (2023); KQED Deep Look "Crickets chirp to flirt"."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_cavalo_marinho_p1 import cartao
from video_castor import coelho

SERIE = "BICHOS INSANOS #43"
F1 = (120, 70, 170); F2 = (40, 15, 80)
CORPO = (125, 90, 45); CORPO2 = (85, 60, 30); ASA = (150, 115, 60); PATA = (105, 75, 35)
TIMP = (255, 225, 120); ONDA = (140, 230, 255)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def perna(d, pts, larg, cor):
    d.line(pts, fill=O, width=int(larg + 12), joint="curve")
    d.line(pts, fill=cor, width=int(larg), joint="curve")


def grilo(d, cx, cy, s, T, lado=1, ouvido=False, asas=0.0, pula=0.0):
    """Grilo de lado, cabeça para o lado `lado` (1 = direita). (cx, cy) = centro do corpo.
    ouvido=True acende o tímpano na pata da frente; asas (0..1) = asas levantadas esfregando."""
    k = lado
    w = max(4, int(7 * s))
    cy = cy - pula * 60 * s
    X = lambda x: cx + k * x * s
    Y = lambda y: cy + y * s
    # perna de trás (grande, de pular)
    perna(d, [(X(-60), Y(10)), (X(-170), Y(-90)), (X(-230), Y(90))], 30 * s, PATA)
    perna(d, [(X(-230), Y(90)), (X(-120), Y(110))], 14 * s, PATA)
    # patas do meio
    perna(d, [(X(10), Y(30)), (X(-10), Y(95)), (X(-45), Y(115))], 13 * s, PATA)
    # corpo
    el(d, X(-40), Y(0), 125 * s, 52 * s, CORPO, w)
    for j in range(4):
        x = X(-120 + j * 32)
        d.line([(x, Y(-40)), (x, Y(40))], fill=CORPO2, width=max(3, w - 3))
    # asas
    if asas > 0.01:
        a = math.sin(T * 30) * 6 * asas
        d.polygon([(X(40), Y(-30)), (X(-170), Y(-60 - 70 * asas + a)), (X(-150), Y(-20 - 30 * asas))], fill=ASA, outline=O)
        d.polygon([(X(40), Y(-25)), (X(-175), Y(-35 - 40 * asas - a)), (X(-140), Y(5 - 10 * asas))], fill=ASA, outline=O)
    else:
        d.polygon([(X(50), Y(-35)), (X(-165), Y(-40)), (X(-150), Y(10)), (X(40), Y(5))], fill=ASA, outline=O)
        d.line([(X(30), Y(-15)), (X(-150), Y(-15))], fill=CORPO2, width=max(3, w - 3))
    # cabeça
    el(d, X(105), Y(-5), 52 * s, 48 * s, CORPO2, w)
    el(d, X(120), Y(-18), 13 * s, 15 * s, (20, 15, 10), 0)
    el(d, X(124), Y(-23), 4 * s, 4 * s, (255, 255, 255), 0)
    # antenas compridas
    for j, f in ((0, 0), (1, 1.3)):
        aa = math.sin(T * 2.2 + f) * 25
        d.line([(X(130), Y(-40)), (X(190 + aa), Y(-170 - j * 25)), (X(250 + aa), Y(-120 - j * 50))], fill=O, width=max(4, int(6 * s)), joint="curve")
    # pata da FRENTE (com o ouvido logo abaixo do joelho)
    joelho = (X(80), Y(80))
    perna(d, [(X(70), Y(30)), joelho], 15 * s, PATA)
    perna(d, [joelho, (X(130), Y(125)), (X(165), Y(130))], 13 * s, PATA)
    tx, ty = X(97), Y(95)
    if ouvido:
        el(d, tx, ty, 13 * s, 9 * s, TIMP, max(3, w - 3), o=(255, 255, 255))
        for r in (1, 2, 3):
            rr = (30 + r * 28 + (T * 60) % 28) * s
            d.arc([tx - rr, ty - rr, tx + rr, ty + rr], 200 if k > 0 else -20, 340 if k > 0 else 120, fill=ONDA, width=max(3, int(6 * s)))
    return tx, ty


def g_adivinha(d, img, t, T, label=True, resposta=0.0):
    etiqueta(d)
    cartao(d, 285, 870, "A", ok=False if resposta else None, k=resposta)
    coelho(d, 285, 990, .78, T)
    cartao(d, 795, 870, "B", ok=True if resposta else None, k=resposta)
    grilo(d, 805, 965, .6, T, lado=-1, pula=max(0, math.sin(T * 2.5)) * .4)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 540, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def c_resposta(d, img, t, T):
    selo(d)
    tx, ty = grilo(d, 560, 930, 1.45, T, lado=1, ouvido=t > 1.2)
    k = pop(min(1, max(0, t - .2) / .4))
    if k > .05: rotulo(d, 540, 560, "O GRILO!", int(66 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 1.3) / .4))
    if k > .05:
        seta(d, 820, 1150, tx + 20, ty + 25, AMARELO, 12)
        rotulo(d, 780, 1200, "OUVIDO AQUI!", int(56 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 2.6) / .4))
    if k > .05: rotulo(d, 540, 645, "ABAIXO DO JOELHO", int(42 * k) + 1, TIMP)


def notas(d, x, y, T, n=3):
    for i in range(n):
        u = (T * .7 + i / n) % 1
        nx, ny = x + 120 * i * .6 + 40 * math.sin(T * 2 + i), y - u * 260
        el(d, nx, ny, 20, 15, AMARELO, 5)
        d.line([(nx + 17, ny), (nx + 17, ny - 60)], fill=O, width=9)
        d.line([(nx + 17, ny), (nx + 17, ny - 60)], fill=AMARELO, width=5)


def c_canto(d, img, t, T):
    selo(d)
    grilo(d, 600, 1000, 1.4, T, lado=1, asas=1.0)
    notas(d, 150, 1030, T)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05:
        rotulo(d, 540, 555, "PERNA? NÃO!", int(56 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 630, "ESFREGA AS ASAS", int(58 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 2.2) / .4))
    if k > .05:
        # zoom da "lixa" da asa
        d.rounded_rectangle([690, 1090, 1010, 1170], radius=30, fill=ASA, outline=O, width=6)
        for i in range(14):
            x = 710 + i * 21
            d.polygon([(x, 1160), (x + 10, 1105), (x + 20, 1160)], fill=CORPO2)
        rotulo(d, 850, 1205, "LIXA DA ASA", int(40 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 3.6) / .4))
    if k > .05: rotulo(d, 330, 1205, "VIOLINO DE BOLSO!", int(48 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="NA PERNA!", titulo_y=400, desenho=g_adivinha, fundo=(F1, F2),
         fala="Adivinha: qual desses bichos tem os ouvidos nas pernas? A ou B?"),
    dict(tipo="fato", titulo="É O B!", desenho=c_resposta, fundo=((190, 235, 150), (40, 120, 50)),
         fala="É o B! O grilo! Os ouvidos dele ficam nas patas da frente, logo abaixo do joelho!"),
    dict(tipo="fato", titulo="O CANTO", desenho=c_canto, fundo=((255, 205, 150), (180, 80, 40)),
         fala="E o canto não sai das pernas: ele esfrega uma asa na outra, que tem uma lixinha. Violino de bolso!"),
    dict(tipo="cta", titulo="NA PERNA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "grilo.mp4"))
