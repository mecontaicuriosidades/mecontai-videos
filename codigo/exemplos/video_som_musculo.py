"""Faz o teste: tapa os ouvidos com os polegares e fecha as mãos com força — dá pra ouvir um trovão baixinho: são os seus
músculos (CIÊNCIA BIZARRA #47). Teste de OUVIDO + braço, contagem 3-2-1, sem risco (tapar de leve).
Fatos: "tape de leve os ouvidos com os polegares, levante os cotovelos e feche os punhos": ouve-se um som parecido com um
trovão distante, que aumenta quanto mais se aperta; vem dos filamentos das fibras deslizando quando o músculo contrai; já
descrito no fim dos anos 1600 (American Scientist, "Sounding Out Muscle Health"; pesquisa de Karim Sabra, Georgia Tech /
Scripps). Curiosidade, sem conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #47"
A1 = (250, 180, 70); A2 = (140, 50, 30)
PELE = (250, 212, 180); PELE2 = (226, 170, 138); CAB = (40, 36, 60); BLUSA = (70, 100, 220); NUV = (90, 96, 130)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def punho(d, x, y, s, sx, T, aperta=1.0):
    """Punho fechado com o polegar apontando pra cabeça. sx = -1 lado esquerdo da tela, 1 = direito."""
    j = math.sin(T * 40) * 3 * aperta
    x += j
    membro(d, [(x - sx * 30 * s, y - 4 * s), (x - sx * 92 * s, y - 2 * s)], 34 * s, PELE)
    d.rounded_rectangle([x - 62 * s, y - 66 * s, x + 62 * s, y + 70 * s], radius=int(38 * s), fill=PELE, outline=O, width=8)
    for k in range(4):
        yy = y - 48 * s + k * 31 * s
        d.rounded_rectangle([x - 48 * s, yy - 14 * s, x + 44 * s, yy + 16 * s], radius=int(15 * s), fill=PELE, outline=O, width=5)


def pessoa(d, cx, cy, s, T, aperta=1.0, olho="fecha"):
    """(cx, cy) = centro do rosto. Braços abertos, polegares nos ouvidos."""
    d.rounded_rectangle([cx - 170 * s, cy + 200 * s, cx + 170 * s, 1300], radius=int(80 * s), fill=BLUSA, outline=O, width=9)
    membro(d, [(cx, cy + 120 * s), (cx, cy + 205 * s)], 78 * s, PELE)
    for sx in (-1, 1):
        o = (cx + sx * 140 * s, cy + 265 * s); c = (cx + sx * 395 * s, cy + 180 * s); m = (cx + sx * 262 * s, cy + 50 * s)
        membro(d, [c, m], 62 * s, PELE); membro(d, [o, c], 84 * s, BLUSA)
    d.ellipse([cx - 162 * s, cy - 182 * s, cx + 162 * s, cy + 120 * s], fill=CAB, outline=O, width=9)
    for sx in (-1, 1):
        ox = cx + sx * 148 * s
        d.ellipse([ox - 30 * s, cy - 32 * s, ox + 30 * s, cy + 40 * s], fill=PELE, outline=O, width=7)
    d.ellipse([cx - 142 * s, cy - 132 * s, cx + 142 * s, cy + 160 * s], fill=PELE, outline=O, width=8)
    d.chord([cx - 142 * s, cy - 150 * s, cx + 142 * s, cy + 46 * s], 188, 352, fill=CAB)
    for k in range(5):  # franja
        x = cx + (-100 + k * 50) * s
        d.polygon([(x - 30 * s, cy - 66 * s), (x + 30 * s, cy - 66 * s), (x + 4 * s, cy - 30 * s)], fill=CAB)
    for sx in (-1, 1):
        ex = cx + sx * 58 * s; ey = cy + 20 * s
        if olho == "fecha":
            d.arc([ex - 28 * s, ey - 20 * s, ex + 28 * s, ey + 18 * s], 10, 170, fill=O, width=int(9 * s))
        else:
            r = 30 * s; d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=(255, 255, 255), outline=O, width=6)
            r = 12 * s; d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=O)
        d.ellipse([cx + sx * 92 * s - 22 * s, cy + 58 * s, cx + sx * 92 * s + 22 * s, cy + 84 * s], fill=(250, 170, 150))
    if olho == "fecha":
        d.line([(cx - 34 * s, cy + 98 * s), (cx + 34 * s, cy + 98 * s)], fill=O, width=int(9 * s))
    else:
        d.ellipse([cx - 26 * s, cy + 78 * s, cx + 26 * s, cy + 130 * s], fill=(130, 40, 50), outline=O, width=6)
    for sx in (-1, 1):
        punho(d, cx + sx * 255 * s, cy + 8 * s, s, sx, T, aperta)


def tremor(d, cx, cy, s, T):
    for sx in (-1, 1):
        for k in range(3):
            r = (86 + k * 30 + (T * 60) % 30) * s; x = cx + sx * 255 * s; y = cy + 8 * s
            a = -50 if sx == 1 else 130
            d.arc([x - r, y - r, x + r, y + r], a, a + 100, fill=(255, 250, 200), width=9)


def nuvem(d, cx, cy, s, T, raio=True):
    if raio and (T * 1.6) % 1 < .6:
        p = [(cx - 6 * s, cy + 40 * s), (cx - 46 * s, cy + 128 * s), (cx - 6 * s, cy + 120 * s), (cx - 34 * s, cy + 200 * s), (cx + 50 * s, cy + 92 * s), (cx + 10 * s, cy + 98 * s), (cx + 40 * s, cy + 40 * s)]
        d.polygon(p, fill=AMARELO); d.line(p + [p[0]], fill=O, width=7, joint="curve")
    for e, c in ((8, O), (0, NUV)):
        for x, y, r in ((-90, 20, 52), (-40, -20, 66), (36, -26, 72), (96, 18, 54), (0, 26, 60)):
            q = r * s + e; d.ellipse([cx + x * s - q, cy + y * s - q, cx + x * s + q, cy + y * s + q], fill=c)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    tremor(d, 540, 800, 1.0, T)
    pessoa(d, 540, 800, 1.0, T)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05:
            rotulo(d, 540, 560, "POLEGARES NOS OUVIDOS", int(50 * k) + 1, (255, 255, 255))
            rotulo(d, 640, 1235, "E APERTA AS MÃOS!", int(56 * k) + 1, AMARELO)


def c_ouviu(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    pessoa(d, 540, 910, .86, T, olho="abre")
    nuvem(d, 540, 615, 1.2, T, raio=False)
    k = pop(min(1, (t - 1.6) / .4))
    if k > .05:
        rotulo(d, 540, 615, "BRRRUUUM...", int(56 * k) + 1, (255, 255, 255))
    if t > 4.2:  # volume
        n = min(6, int((t - 4.2) / .18) + 1)
        for i in range(6):
            h = 34 + i * 24; x = 820 + i * 38
            c = ((110, 230, 140), (110, 230, 140), (255, 220, 90), (255, 220, 90), (250, 130, 60), (240, 70, 70))[i] if i < n else (60, 60, 100)
            d.rounded_rectangle([x, 730 - h, x + 28, 730], radius=7, fill=c, outline=O, width=5)
    k = pop(min(1, max(0, t - 4.2) / .4))
    if k > .05: rotulo(d, 540, 1235, "MAIS FORÇA = MAIS ALTO", int(52 * k) + 1, AMARELO)


def c_fibras(d, img, t, T):
    selo(d)
    # lupa com fibras deslizando
    cx, cy, R = 560, 830, 290
    membro(d, [(cx + 215, cy + 215), (cx + 340, cy + 330)], 60, (250, 200, 80))
    d.ellipse([cx - R - 26, cy - R - 26, cx + R + 26, cy + R + 26], fill=(250, 200, 80), outline=O, width=10)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(150, 30, 50))
    for i in range(7):
        y0 = cy - 234 + i * 78
        lado = 1 if i % 2 else -1
        des = 46 * math.sin(T * 5) * lado
        h = math.sqrt(max(0, (R - 24) ** 2 - (y0 - cy) ** 2))
        if h < 40: continue
        pts = [(x, y0 + 7 * math.sin(x / 26 + T * 26)) for x in range(int(cx - h), int(cx + h) + 1, 12)]
        d.line(pts, fill=O, width=58, joint="curve"); d.line(pts, fill=(240, 96, 100) if i % 2 else (255, 150, 140), width=44, joint="curve")
        x = cx - h + 20 + (des % 84)
        while x < cx + h - 18:
            d.line([(x, y0 - 18), (x, y0 + 18)], fill=(120, 20, 40), width=9); x += 84
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=O, width=10)
    for sx in (-1, 1):
        for k in range(3):
            r = R + 50 + k * 34 + (T * 60) % 34
            a = -22 if sx == 1 else 158
            d.arc([cx - r, cy - r, cx + r, cy + r], a, a + 44, fill=(255, 250, 200), width=9)
    k = pop(min(1, max(0, t - .5) / .4))
    if k > .05: rotulo(d, 500, 1165, "FIBRAS DO SEU MÚSCULO", int(50 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 3.2) / .4))
    if k > .05: rotulo(d, 540, 1235, "TRILHA SONORA PRÓPRIA!", int(54 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="TROVOADA!", titulo_y=400, desenho=g_teste, fundo=(A1, A2),
         fala="Tapa os ouvidos com os polegares e aperta as mãos com força! Agora!"),
    dict(tipo="fato", titulo="OUVIU?", desenho=c_ouviu, fundo=((110, 130, 190), (20, 22, 60)),
         fala="Três, dois, um... parece um trovão bem longe! E quanto mais aperta, mais alto!"),
    dict(tipo="fato", titulo="É VOCÊ!", desenho=c_fibras, fundo=((60, 180, 180), (8, 52, 80)),
         fala="São os seus músculos! As fibras vibram. Você tem trilha sonora própria!"),
    dict(tipo="cta", titulo="TROVOADA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(A1, A2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não ouviu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "som_musculo.mp4"))
