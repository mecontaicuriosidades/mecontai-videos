"""Faz o teste: alguém solta uma nota entre os seus dedos e você tenta pegar — quase ninguém consegue
(CIÊNCIA BIZARRA #43). Teste com o próprio corpo (mão), contagem 3-2-1, sem risco.
Fatos: uma nota leva cerca de um quinto de segundo ou menos pra cair o próprio comprimento, e o aviso olho → cérebro →
mão demora mais (Indiana University "A Moment of Science: Catch a Falling Dollar"); reação média ~0,2 s (Gizmodo/
fórmula de queda livre). Nota de R$ 20: 14,2 cm (Banco Central) → raiz(2*0,142/9,8) = 0,17 s."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_braco_sobe import membro
import idioma

SERIE = "CIÊNCIA BIZARRA #43"
V1 = (255, 205, 80); V2 = (190, 70, 30)
PELE = (150, 98, 66); PELE_B = (245, 205, 175); NOTA = (120, 205, 150); NOTA2 = (50, 130, 90); VERM = (240, 80, 70)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def nota(d, cx, topo, s=1.0, ang=0.0):
    """Cédula genérica (inventada) na vertical, levemente de lado."""
    h, w = 330 * s, 140 * s
    ca, sa = math.cos(ang), math.sin(ang)
    P = lambda x, y: (cx + x * ca - y * sa, topo + x * sa + y * ca)
    q = [P(-w / 2, 0), P(w / 2, 14 * s), P(w / 2, h), P(-w / 2, h - 14 * s)]
    d.polygon(q, fill=NOTA); d.line(q + [q[0], q[1]], fill=O, width=8, joint="curve")
    m = .14
    q = [P(-w * .38, h * .06), P(w * .38, h * .09), P(w * .38, h * .94), P(-w * .38, h * .91)]
    d.line(q + [q[0]], fill=NOTA2, width=6, joint="curve")
    x, y = P(0, h * .5); r = 40 * s
    d.ellipse([x - r, y - r, x + r, y + r], fill=(235, 250, 225), outline=NOTA2, width=6)
    for sx in (-1, 1):
        d.ellipse([x + sx * 14 * s - 5 * s, y - 14 * s, x + sx * 14 * s + 5 * s, y - 2 * s], fill=NOTA2)
    d.arc([x - 18 * s, y - 8 * s, x + 18 * s, y + 20 * s], 20, 160, fill=NOTA2, width=5)
    for f in (.17, .83):
        x, y = P(0, h * f); d.ellipse([x - 16 * s, y - 16 * s, x + 16 * s, y + 16 * s], fill=NOTA2)


def mao_cima(d, cx, y, aberta=0.0):
    """Mão de outra pessoa segurando a nota por cima (vem da direita)."""
    g = 34 * aberta
    membro(d, [(cx + 420, y - 60), (cx + 170, y - 30)], 120, (70, 130, 220))
    membro(d, [(cx + 200, y - 30), (cx + 130, y - 20)], 104, PELE_B)
    membro(d, [(cx + 130, y + 20), (cx + 50, y + 36 + g), (cx + 4, y + 20 + g)], 40, PELE_B)
    membro(d, [(cx + 130, y - 46), (cx + 50, y - 46 - g), (cx - 4, y - 4 - g)], 44, PELE_B)


def mao_baixo(d, cx, y, fecha=0.0, T=0):
    """Sua mão: pinça aberta em U, esperando. fecha 0..1."""
    a = 125 - 85 * fecha
    membro(d, [(cx + 10, y + 1100), (cx + 10, y + 260)], 130, PELE)
    d.rounded_rectangle([cx - 95, y + 130, cx + 115, y + 320], radius=70, fill=PELE, outline=O, width=8)
    for i in range(3):  # dedos dobrados
        d.rounded_rectangle([cx - 10 + i * 6, y + 165 + i * 46, cx + 118, y + 212 + i * 46], radius=23, fill=PELE, outline=O, width=6)
    membro(d, [(cx - 70, y + 200), (cx - a - 20, y + 110), (cx - a + 12, y + 10)], 50, PELE)  # polegar
    membro(d, [(cx + 85, y + 165), (cx + a + 24, y + 80), (cx + a - 10, y - 14)], 46, PELE)  # indicador
    for sx, yy in ((-1, 6), (1, -18)):
        x = cx + sx * (a - 12)
        d.ellipse([x - 12, y + yy - 16, x + 12, y + yy + 8], fill=(225, 170, 140))


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    b = math.sin(T * 3) * 5
    nota(d, 480, 655 + b, 1.0, math.sin(T * 2) * .02)
    mao_cima(d, 480, 665 + b)
    tr = math.sin(T * 14) * 4
    mao_baixo(d, 480 + tr, 960, 0.08 + .06 * math.sin(T * 6))
    for sx in (-1, 1):
        x = 480 + sx * 215
        d.line([(x, 940), (x + sx * 40, 922)], fill=(255, 255, 255), width=12)
        d.line([(x + sx * 4, 985), (x + sx * 48, 985)], fill=(255, 255, 255), width=12)
    if label:
        k = pop(min(1, max(0, t - 0.2) / 0.5))
        if k > 0.05:
            rotulo(d, 830, 830, "SOLTA!", int(58 * k) + 1, (255, 255, 255))
            rotulo(d, 540, 1225, "SEM ENCOSTAR ANTES", int(56 * k) + 1, AMARELO)


def c_caiu(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / 0.5); u = (t % 0.5) / 0.5
        nota(d, 480, 590); mao_cima(d, 480, 600); mao_baixo(d, 480, 900, .05)
        rotulo(d, 860, 880, str(max(1, n)), int(260 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    ciclo = u % 2.2
    cai = min(1, ciclo / .42)
    mao_cima(d, 480, 600, min(1, ciclo / .1))
    y = 590 + 1000 * cai ** 2
    if y < 1290: nota(d, 480 + 40 * cai, y, 1.0, .12 * cai)
    mao_baixo(d, 480, 900, ease(min(1, max(0, ciclo - .34) / .12)))
    if ciclo > .45:
        for a in range(-60, 61, 30):
            r = math.radians(a - 90)
            d.line([(480 + math.cos(r) * 70, 850 + math.sin(r) * 70), (480 + math.cos(r) * 120, 850 + math.sin(r) * 120)], fill=(255, 255, 255), width=12)
    k = pop(min(1, max(0, u - .5) / .4))
    if k > 0.05:
        rotulo(d, 850, 900, "VAZIA!", int(64 * k) + 1, VERM)
        rotulo(d, 540, 1225, "QUASE NINGUÉM PEGA!", int(56 * k) + 1, AMARELO)


def cerebro(d, cx, cy, r, T):
    for sx in (-1, 1):
        f = math.sin(T * 14 + (0 if sx > 0 else math.pi)) * 34
        membro(d, [(cx + sx * 22, cy + r * .7), (cx + sx * 22 + f, cy + r * 1.35)], 16, (240, 140, 160))
    for e, c in ((8, O), (0, (250, 165, 185))):
        for a in range(0, 360, 40):
            x, y = cx + math.cos(math.radians(a)) * r * .62, cy + math.sin(math.radians(a)) * r * .46
            q = r * .46 + e; d.ellipse([x - q, y - q, x + q, y + q], fill=c)
    d.ellipse([cx - r * .6, cy - r * .5, cx + r * .6, cy + r * .5], fill=(250, 165, 185))
    for dx in (-.55, .0, .5):
        d.arc([cx + (dx - .3) * r, cy - r * .75, cx + (dx + .3) * r, cy - r * .25], 10, 200, fill=(205, 100, 130), width=7)
    for sx in (-1, 1):
        ex = cx + 14 + sx * 24
        d.ellipse([ex - 17, cy - 14, ex + 17, cy + 24], fill=(255, 255, 255), outline=O, width=5)
        d.ellipse([ex - 2, cy - 2, ex + 12, cy + 16], fill=O)
    d.ellipse([cx + 2, cy + 34, cx + 26, cy + 54], fill=(120, 40, 50), outline=O, width=4)
    for k in (0, 1):  # suor
        u = (T * 2 + k * .5) % 1
        d.ellipse([cx - r - 20 - u * 40, cy - 40 + k * 30, cx - r - 4 - u * 40, cy - 14 + k * 30], fill=(140, 220, 255), outline=O, width=3)


def c_corrida(d, img, t, T):
    selo(d)
    for y in (610, 880):
        d.rounded_rectangle([40, y, 1040, y + 240], radius=40, fill=(60, 44, 120), outline=O, width=8)
        for x in range(80, 900, 110):
            d.line([(x, y + 120), (x + 54, y + 120)], fill=(120, 104, 190), width=8)
        for i in range(8):
            for j in range(2):
                d.rectangle([900 + j * 30, y + 4 + i * 29, 930 + j * 30, y + 33 + i * 29], fill=(255, 255, 255) if (i + j) % 2 else O)
    u = min(1, max(0, t - .4) / 1.5)
    xa = 130 + 840 * min(1, u / .75)
    nota(d, xa, 630, .58, 0)
    xc = 130 + 640 * u
    cerebro(d, xc, 985, 66, T)
    k = pop(min(1, max(0, t - 1.6) / 0.4))
    if k > 0.05:
        rotulo(d, 480, 700, idioma.num(0.17, 2) + " s", int(92 * k) + 1, AMARELO, traduzir=False)
    k = pop(min(1, max(0, t - 2.0) / 0.4))
    if k > 0.05:
        rotulo(d, 420, 960, "+" + idioma.num(0.2, 1) + " s", int(92 * k) + 1, VERM, traduzir=False)
    k = pop(min(1, max(0, t - 2.4) / 0.4))
    if k > 0.05:
        rotulo(d, 540, 1215, "CÉREBRO ATRASADO!", int(60 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="PEGA!", titulo_y=400, desenho=g_teste, fundo=(V1, V2),
         fala="Faz isso agora: pede pra alguém soltar uma nota entre os seus dedos e tenta pegar!"),
    dict(tipo="fato", titulo="CAIU!", desenho=c_caiu, fundo=((250, 130, 130), (110, 20, 60)),
         fala="Três, dois, um... Caiu! Quase ninguém consegue pegar."),
    dict(tipo="fato", titulo="A CORRIDA", desenho=c_corrida, fundo=((110, 200, 230), (20, 50, 110)),
         fala="A nota passa em menos de dois décimos de segundo. Seu cérebro chega atrasado!"),
    dict(tipo="cta", titulo="PEGA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(V1, V2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Pegou? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "nota_cai.mp4"))
