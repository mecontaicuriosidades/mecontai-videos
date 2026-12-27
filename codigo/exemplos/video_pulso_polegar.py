"""Seu polegar tem pulso próprio (CIÊNCIA BIZARRA #76). Teste de MÃO/PULSO, sozinho e sem objeto, contagem 3-2-1.
Fatos: o polegar tem a sua própria pulsação; por isso as orientações para medir o pulso dizem para usar a ponta do
indicador e do dedo do meio, e NÃO o polegar, que pode confundir com o pulso dele mesmo (Healthwise / HealthLink BC e
Alberta Health Services, "Taking a Pulse (Heart Rate)": "Do not use your thumb, because it has its own pulse").
Curiosidade, sem conselho de saúde (não fala de valores de pulso nem de doenças)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #76"
F1 = (250, 215, 90); F2 = (190, 120, 10)
PELE = (240, 190, 150); PELE2 = (210, 150, 110); MANGA = (70, 120, 220); MANGA2 = (230, 80, 110)
VERM = (235, 60, 70); VERDE = (60, 200, 110)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def antebraco(d, y, x0=60, x1=700):
    """Antebraço deitado, palma pra cima, mão à direita. Retorna o ponto do pulso."""
    d.rounded_rectangle([-40, y - 85, x0 + 60, y + 85], radius=40, fill=MANGA, outline=O, width=7)
    membro(d, [(x0, y), (x1, y)], 140, PELE)
    # palma
    d.rounded_rectangle([x1 - 10, y - 95, x1 + 170, y + 95], radius=60, fill=PELE, outline=O, width=7)
    for i in range(4):
        yy = y - 72 + i * 48
        d.rounded_rectangle([x1 + 150, yy - 20, x1 + 270 - abs(i - 1.5) * 18, yy + 20], radius=20, fill=PELE, outline=O, width=6)
    d.arc([x1 + 20, y - 50, x1 + 120, y + 40], 100, 260, fill=PELE2, width=5)
    # linhas do pulso
    for k in (-1, 1):
        d.arc([x1 - 40, y - 60 + k * 8, x1 + 10, y + 60 + k * 8], 100, 260, fill=PELE2, width=4)
    return x1 - 50, y - 45


def polegar_aperta(d, px, py, T, s=1.0):
    """Outra mão vindo de cima, polegar apertando o ponto (px, py)."""
    d.rounded_rectangle([px + 180 * s, py - 330 * s, px + 440 * s, py - 190 * s], radius=int(50 * s), fill=MANGA2, outline=O, width=7)
    d.rounded_rectangle([px - 40 * s, py - 340 * s, px + 220 * s, py - 170 * s], radius=int(60 * s), fill=PELE2, outline=O, width=7)
    for i in range(3):
        d.line([(px + 60 * s + i * 50 * s, py - 330 * s), (px + 60 * s + i * 50 * s, py - 290 * s)], fill=O, width=4)
    membro(d, [(px + 10 * s, py - 200 * s), (px, py - 30 * s)], 62 * s, PELE2)
    el(d, px, py - 52 * s, 20 * s, 15 * s, (255, 225, 215), 3)


def pulsa(d, x, y, T, cor=VERM, bpm=1.2, r0=30):
    u = (T * bpm) % 1
    if u < .5:
        r = r0 + 90 * u
        a = int(255 * (1 - u * 2))
        d.ellipse([x - r, y - r, x + r, y + r], outline=cor + (a,), width=8)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    px, py = antebraco(d, 1010)
    polegar_aperta(d, px, py, T)
    pulsa(d, px, py, T)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1225, "POLEGAR NO PULSO E APERTA!", int(50 * k) + 1, AMARELO)


def coracaozinho(d, x, y, r, cor=VERM):
    d.ellipse([x - r, y - r, x, y], fill=cor, outline=O, width=5)
    d.ellipse([x, y - r, x + r, y], fill=cor, outline=O, width=5)
    d.polygon([(x - r + 3, y - r / 2 + 6), (x + r - 3, y - r / 2 + 6), (x, y + r)], fill=cor, outline=O)
    d.rectangle([x - r + 9, y - r / 2, x + r - 9, y - r / 2 + 10], fill=cor)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    px, py = antebraco(d, 1060, x0=40, x1=640)
    polegar_aperta(d, px, py, T, s=1.0)
    b = 1 + .15 * max(0, math.sin(T * 1.2 * 2 * math.pi))
    coracaozinho(d, px - 190, py - 200, int(60 * b))
    pulsa(d, px - 190, py - 215, T, r0=70)
    seta(d, px - 130, py - 170, px - 30, py - 120, (255, 255, 255), 10)
    k = pop(min(1, u / .4))
    if k > .05: rotulo(d, 540, 590, "TUM... TUM...", int(64 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, u - 1.2) / .4))
    if k > .05: rotulo(d, 540, 1235, "É DO POLEGAR!", int(62 * k) + 1, AMARELO)


def dois_dedos(d, x, y, s=1.0):
    for j, L in enumerate((250, 280)):
        yy = y - 40 * s + j * 70 * s
        membro(d, [(x + L * s, yy - 120 * s), (x + 10 * s, yy)], 56 * s, PELE2)
        el(d, x + 25 * s, yy - 5 * s, 15 * s, 12 * s, (255, 225, 215), 3)


def c_jeito(d, img, t, T):
    selo(d)
    k1 = pop(min(1, max(0, t - .2) / .4))
    # em cima: polegar ✗
    membro(d, [(80, 720), (560, 720)], 110, PELE)
    membro(d, [(420, 560), (330, 690)], 56, PELE2)
    if k1 > .05:
        d.line([(640, 640), (760, 760)], fill=O, width=30); d.line([(640, 640), (760, 760)], fill=VERM, width=18)
        d.line([(760, 640), (640, 760)], fill=O, width=30); d.line([(760, 640), (640, 760)], fill=VERM, width=18)
        rotulo(d, 860, 700, "POLEGAR", int(46 * k1) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 2.0) / .4))
    if k2 > .05:
        membro(d, [(80, 1020), (560, 1020)], 110, PELE)
        dois_dedos(d, 330, 1000)
        d.line([(640, 1020), (690, 1070), (790, 950)], fill=O, width=30); d.line([(640, 1020), (690, 1070), (790, 950)], fill=VERDE, width=18)
        rotulo(d, 880, 1010, "2 DEDOS", int(46 * k2) + 1, (255, 255, 255))
    k3 = pop(min(1, max(0, t - 3.6) / .4))
    if k3 > .05: rotulo(d, 540, 1235, "DEDO FOFOQUEIRO!", int(56 * k3) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="POLEGAR?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Seu polegar tem pulso próprio! Encosta ele no pulso da outra mão e aperta."),
    dict(tipo="fato", titulo="SENTIU?", desenho=c_contagem, fundo=((255, 170, 170), (180, 40, 70)),
         fala="Três, dois, um... sentiu batendo? Pode ser o pulso do próprio polegar!"),
    dict(tipo="fato", titulo="O JEITO", desenho=c_jeito, fundo=((170, 230, 200), (20, 120, 90)),
         fala="Por isso o pulso se mede com o indicador e o dedo do meio, nunca com o polegar. Dedo fofoqueiro!"),
    dict(tipo="cta", titulo="POLEGAR?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! E lembra..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "pulso_polegar.mp4"))
