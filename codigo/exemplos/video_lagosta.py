"""Lagosta: faz xixi pela CARA (BICHOS INSANOS #44). Vídeo ÚNICO do dia (sem Parte 1/2), "ADIVINHA" A ou B.
A = lagosta (resposta certa), B = cachorro (pegadinha: também usa xixi como recado, mas pelo lugar de sempre).
Estratégia de 28/12: parte do corpo num lugar absurdo.
Fatos: a bexiga da lagosta fica na cabeça e a urina sai por dois poros (nefróporos) na base das antenas, bem na "cara";
elas jogam xixi na cara umas das outras como recado químico nas brigas e no namoro (Breithaupt & Atema, Behav. Ecol.
Sociobiol. 2000, "The timing of chemical signaling with urine in dominance fights of male lobsters"; Snopes 04/03/2022,
"Lobsters 'Pee' Out of Their Faces"). Os "dentes" que trituram a comida ficam DENTRO do estômago (moinho gástrico,
"gastric mill") — University of Maine, Lobster Institute, "Diet and Digestion"; UMaine Wahle Lab."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_cavalo_marinho_p1 import cartao
from video_golfinho import cachorro

SERIE = "BICHOS INSANOS #44"
F1 = (40, 120, 150); F2 = (10, 40, 70)
CASCA = (205, 75, 45); CASCA2 = (150, 45, 30); PATA = (185, 65, 40)
XIXI = (235, 225, 90); ESTOM = (255, 170, 150); DENTE = (250, 245, 230)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def traco(d, pts, larg, cor):
    d.line(pts, fill=O, width=int(larg + 12), joint="curve")
    d.line(pts, fill=cor, width=int(larg), joint="curve")


def lagosta(d, cx, cy, s, T, xixi=0.0, raiox=False, alvo=None):
    """Lagosta vista de cima, cabeça pra CIMA; (cx, cy) = centro da carapaça.
    xixi (0..1) = jatos saindo dos poros na base das antenas; raiox=True mostra o estômago com dentes.
    Devolve (x, y) do poro da direita."""
    w = max(4, int(7 * s))
    X = lambda x: cx + x * s
    Y = lambda y: cy + y * s
    # patinhas (4 de cada lado)
    for k in (-1, 1):
        for i in range(4):
            y0 = Y(-10 + i * 38)
            mov = 8 * math.sin(T * 6 + i + k) * s
            traco(d, [(X(k * 55), y0), (X(k * 120), y0 + 20 * s + mov), (X(k * 150), y0 + 70 * s + mov)], 11 * s, PATA)
    # cauda segmentada + leque
    for i in range(5):
        yy = Y(110 + i * 48)
        rx = (62 - i * 6) * s
        el(d, cx, yy, rx, 30 * s, CASCA if i % 2 == 0 else CASCA2, w)
    ly = Y(360)
    for a in (-1, -.5, 0, .5, 1):
        d.polygon([(cx, ly - 20 * s), (X(a * 70 - 28), ly + 70 * s), (X(a * 70 + 28), ly + 70 * s)], fill=CASCA, outline=O)
    # carapaça
    el(d, cx, cy, 72 * s, 120 * s, CASCA, w)
    d.line([(cx, Y(-100)), (cx, Y(100))], fill=CASCA2, width=max(3, w - 2))
    # garras grandes
    for k in (-1, 1):
        ab = .5 + .5 * math.sin(T * 3 + k)
        traco(d, [(X(k * 55), Y(-70)), (X(k * 140), Y(-150)), (X(k * 170), Y(-250))], 26 * s, PATA)
        gx, gy = X(k * 175), Y(-320)
        el(d, gx, gy, 62 * s, 95 * s, CASCA, w)
        d.polygon([(gx - k * 10 * s, gy - 60 * s), (gx + k * (12 + 30 * ab) * s, gy - 170 * s), (gx + k * 35 * s, gy - 70 * s)], fill=CASCA2, outline=O)
        d.polygon([(gx - k * 40 * s, gy - 55 * s), (gx - k * (60 + 25 * ab) * s, gy - 160 * s), (gx - k * 10 * s, gy - 75 * s)], fill=CASCA, outline=O)
    # cabeça, olhos e antenas
    hy = Y(-125)
    for k in (-1, 1):
        aa = math.sin(T * 2 + k) * 30
        d.line([(X(k * 18), hy), (X(k * 120 + aa), Y(-420)), (X(k * 260 + aa), Y(-520))], fill=O, width=max(5, int(9 * s)), joint="curve")
        d.line([(X(k * 18), hy), (X(k * 120 + aa), Y(-420)), (X(k * 260 + aa), Y(-520))], fill=CASCA2, width=max(3, int(5 * s)), joint="curve")
        el(d, X(k * 30), hy - 10 * s, 14 * s, 14 * s, O, 0)
        el(d, X(k * 33), hy - 14 * s, 4 * s, 4 * s, (255, 255, 255), 0)
    poros = [(X(-14), hy + 10 * s), (X(14), hy + 10 * s)]
    if xixi > .02:
        for k, (px, py) in zip((-1, 1), poros):
            el(d, px, py, 7 * s, 7 * s, XIXI, max(2, w - 4))
            tx, ty = alvo if alvo else (px + k * 330 * s, py - 60 * s)
            for j in range(7):
                u = ((T * 2.2 + j / 7) % 1) * xixi
                gx = px + (tx - px) * u + 0
                gy = py + (ty - py) * u - math.sin(u * 3.1) * 70 * s
                el(d, gx, gy, (16 - 6 * u) * s + 3, (16 - 6 * u) * s + 3, XIXI, 3)
    if raiox:
        el(d, cx, Y(-30), 48 * s, 55 * s, ESTOM, max(3, w - 2), o=(255, 255, 255))
        mast = math.sin(T * 8) * 6 * s
        for k in (-1, 1):
            for i in range(3):
                bx = cx + k * (12 * s + mast * (k > 0))
                by = Y(-60 + i * 22)
                d.polygon([(cx + k * 44 * s, by), (bx, by + 8 * s), (cx + k * 44 * s, by + 16 * s)], fill=DENTE, outline=O)
    return poros[1]


def g_adivinha(d, img, t, T, label=True, resposta=0.0):
    etiqueta(d)
    cartao(d, 285, 870, "A", ok=True if resposta else None, k=resposta)
    lagosta(d, 285, 900, .5, T)
    cartao(d, 795, 870, "B", ok=False if resposta else None, k=resposta)
    cachorro(d, 795, 930, .72, T)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 540, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def c_resposta(d, img, t, T):
    selo(d)
    jx = min(1, max(0, t - 1.6) / .6)
    px, py = lagosta(d, 540, 985, .74, T, xixi=jx)
    k = pop(min(1, max(0, t - .2) / .4))
    if k > .05: rotulo(d, 540, 520, "A LAGOSTA!", int(66 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 1.4) / .4))
    if k > .05:
        seta(d, 860, 1150, px + 25, py + 15, AMARELO, 12)
        rotulo(d, 830, 1210, "SAI AQUI!", int(56 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 2.8) / .4))
    if k > .05: rotulo(d, 250, 1150, "BEXIGA NA CABEÇA", int(40 * k) + 1, XIXI)


def c_estomago(d, img, t, T):
    selo(d)
    lagosta(d, 540, 985, .76, T, raiox=t > .8)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05: rotulo(d, 540, 520, "DENTES NO ESTÔMAGO", int(50 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 1.2) / .4))
    if k > .05:
        seta(d, 860, 1100, 600, 985, AMARELO, 12)
        rotulo(d, 850, 1160, "NHAC NHAC!", int(50 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 3.2) / .4))
    if k > .05: rotulo(d, 540, 1240, "MONTADA AO CONTRÁRIO!", int(50 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="PELA CARA!", titulo_y=400, desenho=g_adivinha, fundo=(F1, F2),
         fala="Adivinha: qual desses bichos faz xixi pela cara? A ou B?"),
    dict(tipo="fato", titulo="É O A!", desenho=c_resposta, fundo=((255, 215, 160), (190, 90, 40)),
         fala="É o A! A lagosta! A bexiga fica na cabeça, e o xixi sai por furinhos perto das antenas. Ela espirra na cara das outras pra mandar recado!"),
    dict(tipo="fato", titulo="NHAC!", desenho=c_estomago, fundo=((200, 235, 255), (40, 90, 170)),
         fala="E tem mais: os dentes dela ficam dentro do estômago! Ela mastiga com a barriga. Montada ao contrário!"),
    dict(tipo="cta", titulo="PELA CARA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "lagosta.mp4"))
