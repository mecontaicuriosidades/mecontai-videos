"""Lontra-marinha: tem um bolso de pele debaixo do braço e dorme enrolada em alga (BICHOS INSANOS #35). Vídeo ÚNICO do dia
(sem Parte 1/2), "ADIVINHA" A ou B. A = canguru (pegadinha: o bolso dele é na barriga), B = lontra-marinha. Resposta certa: B.
Fatos: a lontra-marinha tem uma dobra de pele solta debaixo do braço (axila) onde guarda a comida que pegou e a pedra que usa
pra quebrar as conchas; pra não se separarem enquanto descansam, elas se enrolam em algas (kelp) e formam uma "jangada";
pelo com 600 mil a 1 milhão de pelos por polegada quadrada (U.S. Department of the Interior, "12 Facts About Otters for
Sea Otter Awareness Week"; Discover Magazine)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_cavalo_marinho_p1 import cartao
from video_braco_sobe import membro

SERIE = "BICHOS INSANOS #35"
PELO = (120, 80, 50); PELO2 = (92, 58, 36); CARA = (226, 214, 190); NARIZ = (40, 30, 30)
CANG = (205, 130, 70); CANG2 = (235, 175, 115)
ALGA = (120, 150, 40); ALGA2 = (80, 110, 30); MAR1 = (40, 120, 170); MAR2 = (20, 60, 110)
PEDRA = (150, 150, 160); CONCHA = (60, 50, 90)
G1 = (90, 200, 220); G2 = (20, 70, 130)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def lontra(d, cx, cy, s, T, pedra=True, bolso=0.0, dorme=False, bate=False, lado=1):
    """Boiando de barriga pra cima, cabeça pro lado `lado` (1 = direita). (cx, cy) = centro da barriga."""
    w = max(5, int(8 * s)); L = lado
    onda = 6 * math.sin(T * 2.2) * s; cy = cy + onda
    # cauda e patas de trás (pro lado oposto da cabeça)
    membro(d, [(cx - L * 150 * s, cy + 6 * s), (cx - L * 250 * s, cy - 18 * s)], 46 * s, PELO2)
    for k in (-1, 1):
        el(d, cx - L * 160 * s, cy - (40 + 18 * k) * s, 34 * s, 20 * s, PELO2, w)
    # corpo
    el(d, cx, cy, 180 * s, 78 * s, PELO, w)
    el(d, cx + L * 20 * s, cy - 14 * s, 120 * s, 46 * s, (140, 98, 64), 0)
    # cabeça
    hx, hy = cx + L * 205 * s, cy - 40 * s
    el(d, hx - L * 34 * s, hy - 48 * s, 18 * s, 16 * s, PELO, w)
    el(d, hx, hy, 82 * s, 70 * s, CARA, w)
    el(d, hx + L * 34 * s, hy + 18 * s, 34 * s, 24 * s, (240, 232, 214), 0)
    el(d, hx + L * 48 * s, hy + 4 * s, 15 * s, 11 * s, NARIZ, 0)
    for k in (-1, 0, 1):
        d.line([(hx + L * 46 * s, hy + (22 + 4 * k) * s), (hx + L * 104 * s, hy + (14 + 16 * k) * s)], fill=O, width=max(2, int(3 * s)))
    for ex in (-14, 22):
        x, y = hx + L * ex * s, hy - 18 * s
        if dorme or T % 3.1 < .12: d.arc([x - 14 * s, y - 10 * s, x + 14 * s, y + 10 * s], 20, 160, fill=O, width=max(3, int(5 * s)))
        else: el(d, x, y, 10 * s, 12 * s, O, 0); el(d, x + 3 * s, y - 4 * s, 3 * s, 3 * s, (255, 255, 255), 0)
    if dorme:
        d.arc([hx + L * 6 * s - 18 * s, hy + 26 * s, hx + L * 6 * s + 18 * s, hy + 44 * s], 20, 160, fill=O, width=max(3, int(5 * s)))
    # bolso debaixo do braço
    if bolso > .02:
        bx, by = cx + L * 70 * s, cy + 22 * s
        el(d, bx, by, 64 * s * bolso, 40 * s * bolso, PELO2, w)
        el(d, bx, by + 6 * s * bolso, 46 * s * bolso, 24 * s * bolso, (60, 36, 24), 0)
        if pedra: el(d, bx - 6 * s, by + 2 * s, 30 * s * bolso, 20 * s * bolso, PEDRA, max(3, w - 2))
    elif pedra:
        el(d, cx + L * 40 * s, cy - 84 * s, 46 * s, 30 * s, PEDRA, w)
    # braços / patas da frente segurando no peito
    sob = (14 * abs(math.sin(T * 9)) * s) if bate else 0
    for k, dx in ((0, 70), (1, 120)):
        a = (cx + L * (dx + 10) * s, cy - 30 * s); b = (cx + L * (dx - 30) * s, cy - 110 * s - sob)
        membro(d, [a, b], 34 * s, PELO)
        el(d, b[0], b[1], 22 * s, 18 * s, PELO2, max(3, w - 2))
    if bate:
        el(d, cx + L * 75 * s, cy - 150 * s - sob, 40 * s, 26 * s, CONCHA, w)
        d.arc([cx + L * 75 * s - 30 * s, cy - 168 * s - sob, cx + L * 75 * s + 30 * s, cy - 132 * s - sob], 200, 340, fill=(200, 190, 230), width=max(3, int(4 * s)))


def canguru(d, cx, cy, s, T):
    """De lado olhando pra direita, sentado na cauda; (cx, cy) = centro da barriga."""
    w = max(5, int(8 * s))
    membro(d, [(cx - 60 * s, cy + 80 * s), (cx - 200 * s, cy + 150 * s), (cx - 250 * s, cy + 130 * s)], 46 * s, CANG)
    membro(d, [(cx - 10 * s, cy + 60 * s), (cx + 10 * s, cy + 150 * s), (cx + 110 * s, cy + 160 * s)], 50 * s, CANG)
    el(d, cx, cy, 90 * s, 120 * s, CANG, w)
    el(d, cx + 30 * s, cy + 30 * s, 52 * s, 70 * s, CANG2, 0)
    el(d, cx + 38 * s, cy + 2 * s, 22 * s, 20 * s, CANG2, max(3, w - 2)); el(d, cx + 46 * s, cy - 2 * s, 5 * s, 6 * s, O, 0)  # filhote
    d.arc([cx - 10 * s, cy + 10 * s, cx + 80 * s, cy + 60 * s], 0, 180, fill=O, width=w)  # boca da bolsa
    hx, hy = cx + 60 * s, cy - 150 * s + 4 * math.sin(T * 2) * s
    for k in (-1, 1): el(d, hx - (14 - 18 * k) * s, hy - 70 * s, 16 * s, 44 * s, CANG, w)
    el(d, hx, hy, 52 * s, 44 * s, CANG, w)
    el(d, hx + 54 * s, hy + 12 * s, 36 * s, 24 * s, CANG, w); el(d, hx + 84 * s, hy + 6 * s, 9 * s, 8 * s, NARIZ, 0)
    if T % 2.7 < .12: d.line([(hx + 4 * s, hy - 8 * s), (hx + 28 * s, hy - 8 * s)], fill=O, width=w)
    else: el(d, hx + 16 * s, hy - 8 * s, 11 * s, 13 * s, O, 0)
    for k in (0, 1): membro(d, [(cx + 40 * s, cy - 60 * s + k * 30 * s), (cx + 100 * s, cy - 20 * s + k * 30 * s)], 22 * s, CANG)


def mar(d, y, T, cor=MAR1):
    d.rectangle([0, y, 1080, 1920], fill=cor); d.line([(0, y), (1080, y)], fill=O, width=8)
    for i in range(8):
        x = (i * 170 + T * 50) % 1260 - 90
        d.arc([x, y + 24 + i % 3 * 40, x + 100, y + 60 + i % 3 * 40], 200, 340, fill=(150, 220, 240), width=7)


def g_adivinha(d, img, t, T, label=True):
    etiqueta(d)
    cartao(d, 285, 870, "A"); canguru(d, 300, 930, .82, T)
    cartao(d, 795, 870, "B")
    d.rectangle([570, 960, 1020, 1130], fill=MAR1)
    lontra(d, 790, 975, .72, T, pedra=True)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 540, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def c_bolso(d, img, t, T):
    selo(d)
    mar(d, 1000, T)
    k = ease(min(1, t / .7))
    lontra(d, 470, 990, 1.35, T, pedra=t > 2.2 or t < 1.0, bolso=k, bate=t > 2.2)
    if t <= 2.2:
        k2 = pop(min(1, max(0, t - .6) / .4))
        if k2 > .05:
            rotulo(d, 820, 640, "BOLSO DE PELE", int(52 * k2) + 1, (255, 200, 150)); seta(d, 800, 690, 600, 990, (255, 200, 150), 12)
            rotulo(d, 320, 1238, "PEDRA FAVORITA!", int(50 * k2) + 1, AMARELO)
    else:
        k2 = pop(min(1, (t - 2.2) / .3))
        rotulo(d, 840, 640, "TOC! TOC!", int(66 * k2) + 1, AMARELO)
        rotulo(d, 540, 1238, "MARTELO DE PEDRA!", int(56 * k2) + 1, AMARELO)
        brilhos(d, 570, 790, 70, T, n=6)


def c_alga(d, img, t, T):
    selo(d)
    d.rectangle([0, 1040, 1080, 1920], fill=(30, 90, 140))
    mar(d, 1040, T, (30, 90, 140))
    for i, (x, y) in enumerate(((330, 900), (700, 1060))):
        lontra(d, x, y, .95, T + i, pedra=False, dorme=True, lado=1 if i == 0 else -1)
        for j in range(3):  # alga enrolada
            u = j - 1
            pts = [(x + (-170 + 340 * v / 12) * .95, y + (60 * u + 24 * math.sin(v * 1.3 + j)) * .95) for v in range(13)]
            d.line(pts, fill=O, width=26, joint="curve"); d.line(pts, fill=ALGA, width=14, joint="curve")
        for v in range(4):
            lx = x - 140 + v * 90; d.ellipse([lx, y + 40, lx + 40, y + 64], fill=ALGA2, outline=O, width=4)
    for j in range(3):  # z z z
        u = ((T * .6) + j / 3) % 1; rotulo(d, 520 + 60 * u, 760 - 120 * u, "z", int(30 + 30 * u), (220, 240, 255), traduzir=False)
    k = pop(min(1, max(0, t - .6) / .4))
    if k > .05: rotulo(d, 790, 640, "ENROLADAS NA ALGA", int(48 * k) + 1, (190, 255, 160))
    k = pop(min(1, max(0, t - 2.6) / .4))
    if k > .05: rotulo(d, 540, 1238, "COBERTOR DE MAR!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="BOLSO!", titulo_y=400, desenho=g_adivinha, fundo=(G1, G2),
         fala="Adivinha: qual desses bichos tem um bolso debaixo do braço? A ou B?"),
    dict(tipo="fato", titulo="É O B!", desenho=c_bolso, fundo=((255, 200, 120), (190, 90, 60)),
         fala="É o B! A lontra-marinha guarda ali a pedra favorita, pra quebrar conchas!"),
    dict(tipo="fato", titulo="PRA DORMIR", desenho=c_alga, fundo=((60, 60, 140), (10, 20, 60)),
         fala="E pra dormir sem sair boiando, ela se enrola na alga! Cobertor de mar!"),
    dict(tipo="cta", titulo="BOLSO!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(G1, G2),
         fala="Segue a Maia: amanhã tem outro bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "lontra.mp4"))
