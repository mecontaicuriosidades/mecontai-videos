"""Faz o teste: olha por um canudo de papel com um olho e põe a mão aberta do lado — aparece um buraco na mão
(CIÊNCIA BIZARRA #49). Teste de MÃO + olhos, contagem 3-2-1, sem risco.
Fatos: com os dois olhos abertos, um olho vê um círculo do mundo pelo tubo e o outro vê a mão; o cérebro junta as duas
imagens e parece que a mão tem um buraco (Scientific American / Science Buddies "Can You See a Hole in Your Hand?";
American Academy of Ophthalmology "Experiment: Hole in Your Hand"; National Eye Institute "Cool Eye Tricks")."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #49"
C1 = (250, 130, 110); C2 = (110, 24, 60)
PELE = (222, 164, 122); PELE2 = (186, 124, 86); PAPEL = (250, 246, 232); CAB = (70, 40, 30); BLUSA = (60, 170, 150)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def paisagem(d, cx, cy, r, T):
    """Vista redonda pelo canudo: céu, sol, morro e passarinho."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 215, 250))
    q = r * .24; sx, sy = cx + r * .42, cy - r * .42
    d.ellipse([sx - q, sy - q, sx + q, sy + q], fill=(255, 225, 80))
    d.chord([cx - r, cy - r, cx + r, cy + r], 18, 162, fill=(96, 200, 110))
    bx = cx - r * .55 + (T * .35 % 1) * r * .9; by = cy - r * .12 + math.sin(T * 7) * r * .05; a = r * .16; f = math.sin(T * 12) * a * .5
    d.line([(bx - a, by - f), (bx, by), (bx + a, by - f)], fill=O, width=max(4, int(r * .06)), joint="curve")
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=O, width=max(6, int(r * .08)))


def mao(d, cx, cy, s, T, buraco=0.0):
    """Mão aberta, palma pra nós, dedos pra cima. (cx, cy) = centro da palma."""
    b = 3 * math.sin(T * 2.5)
    membro(d, [(cx, cy + 90 * s), (cx, cy + 300 * s)], 150 * s, PELE)
    for x, a, l in ((-86, -13, 190), (-30, -4, 225), (28, 5, 212), (84, 14, 165)):
        an = math.radians(a + b * (x / 60)); x0, y0 = cx + x * s, cy - 70 * s
        x1, y1 = x0 + math.sin(an) * l * s, y0 - math.cos(an) * l * s
        membro(d, [(x0, y0), (x1, y1)], 54 * s, PELE)
        for u in (.4, .7):
            mx, my = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
            d.line([(mx - 17 * s, my), (mx + 17 * s, my)], fill=PELE2, width=max(3, int(6 * s)))
    membro(d, [(cx + 70 * s, cy + 70 * s), (cx + 165 * s, cy + 5 * s), (cx + 205 * s, cy - 70 * s)], 58 * s, PELE)
    d.rounded_rectangle([cx - 122 * s, cy - 100 * s, cx + 122 * s, cy + 140 * s], radius=int(64 * s), fill=PELE, outline=O, width=8)
    for x, _, _ in ((-86, 0, 0), (-30, 0, 0), (28, 0, 0), (84, 0, 0)):
        d.ellipse([cx + (x - 23) * s, cy - 112 * s, cx + (x + 23) * s, cy - 66 * s], fill=PELE)
    d.ellipse([cx + 70 * s, cy + 24 * s, cx + 122 * s, cy + 92 * s], fill=PELE)
    d.arc([cx - 100 * s, cy - 60 * s, cx + 160 * s, cy + 160 * s], 190, 265, fill=PELE2, width=int(7 * s))
    if buraco > .03: paisagem(d, cx - 4 * s, cy + 18 * s, 84 * s * buraco, T)


def perfil_teste(d, cx, cy, s, T):
    """De lado: cabeça olhando pra direita, canudo no olho e a mão encostada no meio do canudo."""
    d.rounded_rectangle([cx - 130 * s, cy + 155 * s, cx + 80 * s, cy + 330 * s], radius=int(60 * s), fill=BLUSA, outline=O, width=7)
    membro(d, [(cx - 20 * s, cy + 90 * s), (cx - 20 * s, cy + 180 * s)], 70 * s, PELE)
    d.ellipse([cx - 138 * s, cy - 140 * s, cx + 100 * s, cy + 110 * s], fill=CAB, outline=O, width=7)
    d.ellipse([cx - 80 * s, cy - 100 * s, cx + 106 * s, cy + 130 * s], fill=PELE, outline=O, width=7)
    d.polygon([(cx + 96 * s, cy + 12 * s), (cx + 136 * s, cy + 44 * s), (cx + 94 * s, cy + 58 * s)], fill=PELE); d.line([(cx + 98 * s, cy + 14 * s), (cx + 136 * s, cy + 44 * s), (cx + 96 * s, cy + 58 * s)], fill=O, width=6, joint="curve")
    d.arc([cx + 40 * s, cy + 54 * s, cx + 100 * s, cy + 96 * s], 20, 150, fill=O, width=6)
    d.ellipse([cx - 62 * s, cy - 20 * s, cx - 18 * s, cy + 40 * s], fill=PELE, outline=O, width=6)
    x0, x1, y = cx + 62 * s, cx + 345 * s, cy - 22 * s
    membro(d, [(cx + 40 * s, cy + 270 * s), (cx + 190 * s, cy + 200 * s), (cx + 205 * s, cy + 90 * s)], 48 * s, PELE)  # braço da mão aberta
    d.rectangle([x0, y - 33 * s, x1, y + 33 * s], fill=PAPEL, outline=O, width=7)
    d.line([(x0 + 8, y + 12 * s), (x1 - 10, y + 12 * s)], fill=(206, 200, 184), width=5)
    d.ellipse([x1 - 16 * s, y - 33 * s, x1 + 16 * s, y + 33 * s], fill=(90, 80, 90), outline=O, width=6)
    membro(d, [(cx + 205 * s, cy + 90 * s), (cx + 208 * s, cy - 10 * s)], 50 * s, PELE)  # palma de lado
    for k in range(2):
        membro(d, [(cx + (200 + k * 17) * s, cy - 10 * s), (cx + (196 + k * 24) * s, cy - 135 * s)], 25 * s, PELE)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    d.rounded_rectangle([40, 570, 530, 1130], radius=40, fill=(255, 236, 200), outline=O, width=8)
    perfil_teste(d, 195, 800, .88, T)
    mao(d, 785, 905, 1.0, T, buraco=1 + .05 * math.sin(T * 4))
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 660, 1240, "2 OLHOS ABERTOS!", int(56 * k) + 1, AMARELO)


def c_buraco(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        perfil_teste(d, 270, 840, 1.1, T)
        rotulo(d, 830, 850, str(max(1, n)), int(300 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    g = pop(min(1, (t - 1.5) / .5))
    mao(d, 530, 900, 1.35, T, buraco=g)
    k = pop(min(1, max(0, t - 2.0) / .4))
    if k > .05:
        rotulo(d, 190, 1000, "DÁ PRA VER", int(42 * k) + 1); rotulo(d, 190, 1050, "ATRAVÉS!", int(42 * k) + 1)
        rotulo(d, 540, 1235, "BURACO NA MÃO!", int(60 * k) + 1, AMARELO)


def olho(d, x, y, s, T):
    d.ellipse([x - 78 * s, y - 46 * s, x + 78 * s, y + 46 * s], fill=(255, 255, 255), outline=O, width=7)
    d.ellipse([x - 36 * s, y - 42 * s, x + 36 * s, y + 30 * s], fill=(110, 70, 40), outline=O, width=4)
    d.ellipse([x - 15 * s, y - 24 * s, x + 15 * s, y + 6 * s], fill=O)


def c_motivo(d, img, t, T):
    selo(d)
    for x in (270, 810): olho(d, x, 1170, 1.0, T)
    g = ease(min(1, max(0, t - 2.9) / .9))
    for i, x in enumerate((270, 810)):
        k = pop(min(1, max(0, t - .2 - i * 1.3) / .4))
        if k <= .05: continue
        d.line([(x, 1120), (x, 1050)], fill=CIANO, width=10)
        d.ellipse([x - 130, 795, x + 130, 1055], fill=(60, 30, 90), outline=O, width=8)
        if i == 0: paisagem(d, x, 925, 88 * k, T)
        else: mao(d, x, 935, .42 * k, T)
        if k > .5 and g < .1: rotulo(d, x, 755, ("VÊ PELO CANUDO", "VÊ A MÃO")[i], 42)
    if 0 < g <= .9:  # cópias das duas imagens indo se juntar
        mao(d, 810 - 270 * g, 935 - 225 * g, .42, T); paisagem(d, 270 + 270 * g, 925 - 225 * g, 60, T)
    if g > .9:
        d.ellipse([360, 500, 720, 860], fill=(255, 190, 205), outline=O, width=10)
        mao(d, 540, 720, .62, T, buraco=1)
        for sx in (-1, 1): seta(d, 540 + sx * 250, 800, 540 + sx * 188, 745, AMARELO, 12)
    k = pop(min(1, max(0, t - 4.8) / .4))
    if k > .05: rotulo(d, 540, 1250, "RAIO X DE MENTIRA!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="BURACO!", titulo_y=400, desenho=g_teste, fundo=(C1, C2),
         fala="Olha por um canudo de papel e encosta a mão aberta do lado! Dois olhos abertos!"),
    dict(tipo="fato", titulo="APARECEU?", desenho=c_buraco, fundo=((90, 190, 170), (12, 70, 80)),
         fala="Três, dois, um... tem um buraco no meio da sua mão!"),
    dict(tipo="fato", titulo="A MISTURA", desenho=c_motivo, fundo=((150, 110, 220), (40, 20, 90)),
         fala="Um olho vê o canudo, o outro vê a mão, e o cérebro mistura os dois! Raio X de mentira!"),
    dict(tipo="cta", titulo="BURACO!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(C1, C2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não viu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "buraco_mao.mp4"))
