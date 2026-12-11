"""Faz o teste: tapa o nariz, fecha a boca e tenta cantarolar "hummm" — o som morre em segundos (CIÊNCIA BIZARRA #34).
Formato v3 + ESTRATÉGIA DA SEMANA 07/12: avulso "FAZ O TESTE" (testável agora, sentado, em 5 s, sem risco), instrução no
1º segundo, 15–20 s, opinião da MAIA, final em loop.
Fatos (Grunge "Why It's Impossible To Hum When Holding Your Nose"; Interesting Facts; Singing For Dummies "Moving air
through the nose"): o cantarolar de boca fechada ("mmm") é um som nasal — o ar que faz as cordas vocais vibrarem sai
pelo nariz; com a boca fechada e o nariz tapado o ar não tem saída, a pressão se iguala e a vibração para em poucos
segundos. Curiosidade, sem conselho de saúde (é só parar e respirar)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #34"
ROX1 = (140, 85, 200); ROX2 = (28, 12, 50)
PELE = (240, 195, 160); PELE2 = (205, 150, 115); CABELO = (40, 30, 30)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def nota(d, x, y, s, cor=(255, 255, 255)):
    d.ellipse([x - 22 * s, y - 16 * s, x + 22 * s, y + 16 * s], fill=cor, outline=O, width=4)
    d.line([(x + 18 * s, y), (x + 18 * s, y - 80 * s)], fill=O, width=int(12 * s))
    d.line([(x + 18 * s, y), (x + 18 * s, y - 80 * s)], fill=cor, width=int(6 * s))
    d.line([(x + 18 * s, y - 80 * s), (x + 50 * s, y - 60 * s)], fill=cor, width=int(8 * s))


def rosto(d, cx, cy, s, T, bochecha=0.0, aperta=True):
    """Rosto de frente, boca fechada; mão apertando o nariz."""
    r = 220 * s
    inch = 1 + 0.08 * bochecha
    d.ellipse([cx - r * inch, cy - r * 1.1, cx + r * inch, cy + r * 1.1], fill=PELE, outline=O, width=8)
    d.chord([cx - r, cy - r * 1.1, cx + r, cy + r * 0.1], 180, 360, fill=CABELO, outline=O, width=8)
    for k in (-1, 1):
        ex, ey = cx + k * 80 * s, cy - 10 * s
        d.ellipse([ex - 26 * s, ey - 26 * s, ex + 26 * s, ey + 26 * s], fill=(255, 255, 255), outline=O, width=5)
        d.ellipse([ex - 11 * s, ey - 11 * s, ex + 11 * s, ey + 11 * s], fill=(40, 26, 18))
        if bochecha > 0.3:
            d.ellipse([cx + k * 140 * s - 40 * s, cy + 90 * s, cx + k * 140 * s + 40 * s, cy + 140 * s], fill=(245, 150, 140))
    # nariz
    nx, ny = cx, cy + 70 * s
    d.polygon([(nx, ny - 60 * s), (nx - 34 * s, ny + 30 * s), (nx + 34 * s, ny + 30 * s)], fill=PELE2, outline=O)
    # boca fechada (linha reta)
    d.line([(cx - 55 * s, cy + 175 * s), (cx + 55 * s, cy + 175 * s)], fill=O, width=8)
    if aperta:
        # dedos apertando dos dois lados do nariz + mão embaixo
        for k in (-1, 1):
            fx = nx + k * 48 * s
            d.ellipse([fx - 30 * s, ny - 10 * s, fx + 30 * s, ny + 45 * s], fill=PELE, outline=O, width=6)
        d.line([(nx + 60 * s, ny + 25 * s), (nx + 300 * s, ny + 260 * s)], fill=O, width=int(70 * s))
        d.line([(nx + 60 * s, ny + 25 * s), (nx + 300 * s, ny + 260 * s)], fill=PELE, width=int(56 * s))
        d.line([(nx - 48 * s, ny + 15 * s), (nx + 40 * s, ny - 15 * s)], fill=O, width=int(26 * s))
        d.line([(nx - 48 * s, ny + 15 * s), (nx + 40 * s, ny - 15 * s)], fill=PELE, width=int(14 * s))
        for k in (-1, 1):
            fx = nx + k * 48 * s
            d.ellipse([fx - 30 * s, ny - 10 * s, fx + 30 * s, ny + 45 * s], fill=PELE, outline=O, width=6)
    return nx, ny


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    rosto(d, 540, 790, 0.95, T)
    for i in range(3):
        y = 760 - ((T * 90 + i * 60) % 180)
        nota(d, 220 + i * 40, y + 60, 0.9, (140, 230, 255))
        nota(d, 820 + i * 30, y + 120, 0.8, AMARELO)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1235, "TAPA O NARIZ E CANTAROLA", int(48 * k) + 1, AMARELO)


def c_travou(d, img, t, T):
    selo(d)
    g = ease(min(1, max(0, t - 0.2) / 1.2))
    rosto(d, 540, 800, 0.9, T, bochecha=g)
    # notas sumindo
    for i in range(4):
        sz = max(0.05, 0.9 * (1 - g) - i * 0.1)
        if sz > 0.1:
            nota(d, 200 + i * 60, 700 - i * 40, sz, (140, 230, 255))
    if g > 0.7:
        d.line([(780, 600), (920, 740)], fill=(240, 60, 60), width=18)
        d.line([(920, 600), (780, 740)], fill=(240, 60, 60), width=18)
        rotulo(d, 850, 800, "SEM SOM", 44, (255, 140, 120))
    k = pop(min(1, max(0, t - 1.4) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1170, "O SOM MORRE EM SEGUNDOS", int(52 * k) + 1, (255, 255, 255))


def c_motivo(d, img, t, T):
    selo(d)
    # cabeça de perfil em corte: caminho do ar garganta -> nariz
    cx, cy = 480, 790
    d.ellipse([cx - 230, cy - 260, cx + 210, cy + 220], fill=PELE, outline=O, width=8)
    d.polygon([(cx + 190, cy - 40), (cx + 270, cy + 30), (cx + 195, cy + 50)], fill=PELE, outline=O)  # nariz
    d.line([(cx + 200, cy + 130), (cx + 140, cy + 130)], fill=O, width=8)  # boca fechada
    d.rounded_rectangle([cx - 60, cy + 150, cx + 40, cy + 330], radius=30, fill=PELE, outline=O, width=8)  # pescoço
    g = ease(min(1, max(0, t - 0.2) / 1.0))
    # ar subindo (setas azuis)
    pts = [(cx - 10, cy + 300), (cx - 10, cy + 120), (cx + 40, cy + 20), (cx + 200, cy + 10)]
    n = min(3, int(1 + g * 3))
    for i in range(n):
        d.line([pts[i], pts[i + 1]], fill=(80, 200, 255), width=16)
    rotulo(d, cx - 10, cy + 380, "CORDAS VOCAIS", 38, (140, 230, 255))
    # bloqueios: nariz e boca
    if g > 0.8:
        for (x, y) in ((cx + 255, cy + 20), (cx + 215, cy + 130)):
            d.line([(x - 35, y - 35), (x + 35, y + 35)], fill=(240, 60, 60), width=14)
            d.line([(x + 35, y - 35), (x - 35, y + 35)], fill=(240, 60, 60), width=14)
        rotulo(d, 860, 640, "NARIZ TAPADO", 40, (255, 140, 120))
        rotulo(d, 860, 1000, "BOCA FECHADA", 40, (255, 140, 120))
    k = pop(min(1, max(0, t - 1.6) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1170, "O AR NÃO TEM SAÍDA", int(54 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1240, "BECO SEM SAÍDA!", int(50 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="HUMMM?", titulo_y=400, desenho=g_teste, fundo=(ROX1, ROX2),
         fala="Faz isso agora: tapa o nariz, fecha a boca e tenta cantarolar!"),
    dict(tipo="fato", titulo="TRAVOU!", desenho=c_travou, fundo=((70, 160, 150), (8, 40, 36)),
         fala="O som morre em poucos segundos!"),
    dict(tipo="fato", titulo="O MOTIVO", desenho=c_motivo, fundo=((220, 120, 70), (60, 20, 8)),
         fala="Esse hummm sai pelo nariz. Com tudo fechado, o ar não tem pra onde ir. Beco sem saída!"),
    dict(tipo="cta", titulo="HUMMM?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(ROX1, ROX2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não travou? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "cantarolar.mp4"))
