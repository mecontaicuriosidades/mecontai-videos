"""Dois metros de DNA em cada célula (CIÊNCIA BIZARRA #12). Formato v3 + ESTRATÉGIA DA SEMANA 30/11
(15–20 s, 1 fato + 1 virada, corpo humano/"você", selo visual sem fala, opinião da MAIA).
Fatos (Nature Scitable "DNA packaging"; BBC Science Focus "How long is your DNA?"; Popular Science 2009): o DNA de
uma célula humana, esticado, mede cerca de 2 metros e cabe num núcleo de ~6 micrômetros (bem mais fino que um fio de
cabelo, ~70 µm), enrolado em carretéis de proteína (histonas → nucleossomos → cromatina). Somando as células com
núcleo (as hemácias não têm DNA; ~5 trilhões de células com núcleo × 2 m ≈ 10 bilhões de km), dá para ir até o Sol
(150 milhões de km) e voltar dezenas de vezes (~30 ou mais)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, sol, O
import idioma

SERIE = "CIÊNCIA BIZARRA #12"
CELULA = (120, 200, 170); NUCLEO = (90, 120, 210); FITA1 = (255, 110, 150); FITA2 = (255, 210, 80)
FUNDO1 = (90, 40, 110); FUNDO2 = (22, 10, 30)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def helice(d, x0, y0, x1, y1, T, amp=28, voltas=6, w=8):
    """Dupla hélice de x0,y0 até x1,y1."""
    n = 60
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    a, b = [], []
    for i in range(n + 1):
        u = i / n
        ph = u * voltas * 2 * math.pi + T * 3
        cx, cy = x0 + dx * u, y0 + dy * u
        a.append((cx + nx * amp * math.sin(ph), cy + ny * amp * math.sin(ph)))
        b.append((cx - nx * amp * math.sin(ph), cy - ny * amp * math.sin(ph)))
    for i in range(0, n + 1, 3):
        d.line([a[i], b[i]], fill=(240, 240, 240), width=3)
    d.line(a, fill=FITA1, width=w, joint="curve")
    d.line(b, fill=FITA2, width=w, joint="curve")


def celula(d, cx, cy, r, T):
    d.ellipse([cx - r, cy - r * 0.85, cx + r, cy + r * 0.85], fill=CELULA, outline=O, width=7)
    rn = r * 0.42
    d.ellipse([cx - rn, cy - rn, cx + rn, cy + rn], fill=NUCLEO, outline=O, width=6)
    # novelo dentro do núcleo
    for k in range(7):
        a = k * 0.9 + T
        d.arc([cx - rn * 0.7, cy - rn * 0.7, cx + rn * 0.7, cy + rn * 0.7], math.degrees(a) % 360,
              (math.degrees(a) + 120) % 360, fill=FITA1 if k % 2 else FITA2, width=5)


def g_dna(d, img, t, T, label=True):
    etiqueta(d)
    celula(d, 330, 760, 190, T)
    # a fita sai do núcleo e se estica até a régua
    u = ease(min(1, t / 1.2)) if label else 1
    helice(d, 360, 760, 360 + 560 * u, 760 + 380 * u, T, amp=24, voltas=7)
    d.line([(150, 1210), (1000, 1210)], fill=(255, 255, 255), width=8)
    for i in range(5):
        x = 150 + i * 212
        d.line([(x, 1190), (x, 1230)], fill=(255, 255, 255), width=6)
    rotulo(d, 860, 1160, "2 M", 64, AMARELO, traduzir=False)


def c_carretel(d, img, t, T):
    selo(d)
    # fio de cabelo gigante x núcleo minúsculo
    d.rounded_rectangle([110, 560, 230, 1180], radius=50, fill=(90, 60, 40), outline=O, width=6)
    rotulo(d, 170, 1230, "CABELO", 40, (230, 200, 170))
    d.ellipse([300, 860, 330, 890], fill=NUCLEO, outline=O, width=3)
    seta(d, 380, 875, 340, 875, AMARELO, 8)
    rotulo(d, 330, 930, "NÚCLEO", 36, CIANO)
    # zoom: carretéis (histonas) com o fio enrolado
    d.rounded_rectangle([420, 560, 1010, 1180], radius=30, outline=(255, 255, 255), width=6)
    pts = []
    for i, (x, y) in enumerate(((520, 680), (720, 640), (900, 720), (840, 900), (620, 920), (520, 1080), (760, 1090))):
        rr = 52
        d.ellipse([x - rr, y - rr * 0.7, x + rr, y + rr * 0.7], fill=(170, 140, 220), outline=O, width=5)
        for k in range(2):
            d.arc([x - rr - 8, y - rr * 0.7 - 6 + k * 10, x + rr + 8, y + rr * 0.7 + 6 + k * 10],
                  20 + T * 40, 340 + T * 40, fill=FITA1 if k else FITA2, width=6)
        pts.append((x, y + 30))
    d.line(pts, fill=FITA1, width=5, joint="curve")
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 715, 1150, "CARRETÉIS DE PROTEÍNA", int(38 * k) + 1, AMARELO)


def c_sol(d, img, t, T):
    sol(d, 820, 760, 150, T)
    from desenhos import terra
    terra(d, 200, 1000, 90, T, rosto=False)
    u = ease(min(1, t / 1.6))
    # fita indo e voltando várias vezes entre a Terra e o Sol
    for k in range(4):
        off = (k - 1.5) * 34
        helice(d, 250, 960 + off, 250 + (680 - 250) * u, 960 + off - (960 - 820) * u, T + k, amp=10, voltas=9, w=5)
    k = pop(min(1, max(0, t - 0.4) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1160, "IDA E VOLTA", int(50 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1230, "DEZENAS DE VEZES", int(50 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_dna(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="2 METROS!", titulo_y=400, desenho=g_dna, fundo=(FUNDO1, FUNDO2),
         fala="Cada célula sua guarda dois metros de DNA!"),
    dict(tipo="fato", titulo="CARRETEL", desenho=c_carretel, fundo=((40, 80, 110), (10, 20, 30)),
         fala="Enrolado em carretéis, num núcleo mais fino que um cabelo."),
    dict(tipo="fato", titulo="ATÉ O SOL", desenho=c_sol, fundo=((20, 25, 60), (4, 6, 16)), estrelas=True,
         fala="Somando todas as células, dá pra ir ao Sol e voltar dezenas de vezes. Você é um novelo!"),
    dict(tipo="cta", titulo="2 METROS!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520, desenho=c_cta,
         fundo=(FUNDO1, FUNDO2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Porque cada célula sua..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "dna_2metros.mp4"))
