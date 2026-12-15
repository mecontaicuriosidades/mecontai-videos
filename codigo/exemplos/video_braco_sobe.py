"""Faz o teste: empurra a parede com as costas da mão por 30 segundos e solta — o braço sobe sozinho (fenômeno de
Kohnstamm) (CIÊNCIA BIZARRA #42). ESTRATÉGIA DA SEMANA 14/12: avulso "FAZ O TESTE" com o próprio corpo, instrução no 1º
segundo, contagem 3-2-1, 15–20 s, opinião da MAIA, loop. Sem risco (empurrar a parede sem dor).
Fatos (De Havas, Gomi & Haggard, "Experimental investigations of control principles of involuntary movement: a
comprehensive review of the Kohnstamm phenomenon", Experimental Brain Research 2017, PMC5486926): empurrar forte pra fora
por ~30 s com as costas da mão e relaxar faz o braço subir sem querer, com sensação de leveza; músculo deltoide; descrito
em 1915; acontece com cerca de 75% das pessoas. Curiosidade, sem conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #42"
AZ1 = (90, 140, 250); AZ2 = (16, 22, 96)
PELE = (240, 195, 160); CAMISA = (240, 100, 80); CALCA = (60, 60, 90); CABELO = (190, 110, 50); PAREDE = (235, 220, 195)
VERM = (240, 70, 70)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def membro(d, pts, larg, cor):
    for e, c in ((14, O), (0, cor)):
        r = (larg + e) / 2
        d.line(pts, fill=c, width=int(larg + e), joint="curve")
        for x, y in pts:
            d.ellipse([x - r, y - r, x + r, y + r], fill=c)


def parede(d, x, y0=590, y1=1290):
    d.rectangle([x, y0, 1080, y1], fill=PAREDE, outline=O, width=8)
    for i, y in enumerate(range(y0 + 70, y1, 70)):
        d.line([(x, y), (1080, y)], fill=(200, 180, 150), width=5)
        for k in range(4):
            xx = x + 60 + k * 130 + (i % 2) * 60
            if xx < 1080: d.line([(xx, y - 70), (xx, y)], fill=(200, 180, 150), width=5)


def pessoa(d, cx, cy, s, T, ang=24, ang2=8, musculo=0.0, surpresa=False, base=1290):
    """De frente, da cintura pra cima; (cx, cy) = centro dos ombros. ang = abertura (graus) do braço da direita da
    tela, ang2 = do outro. musculo 0..1 = ombro (deltoide) aceso. Retorna a posição da mão."""
    om = (cx + 120 * s, cy + 22 * s); om2 = (cx - 120 * s, cy + 22 * s)
    L = 330 * s
    def mao(o, a, sx):
        a = math.radians(a); return (o[0] + sx * math.sin(a) * L, o[1] + math.cos(a) * L)
    m2 = mao(om2, ang2, -1)
    membro(d, [om2, m2], 52 * s, PELE)
    d.rounded_rectangle([cx - 130 * s, cy - 20 * s, cx + 130 * s, base + 30], radius=int(60 * s), fill=CAMISA, outline=O, width=8)
    membro(d, [(cx, cy - 10 * s), (cx, cy - 60 * s)], 60 * s, PELE)
    m = mao(om, ang, 1)
    membro(d, [om, m], 52 * s, PELE)
    for o, mm in ((om, m), (om2, m2)):  # manga curta
        u = 0.3; membro(d, [o, (o[0] + (mm[0] - o[0]) * u, o[1] + (mm[1] - o[1]) * u)], 66 * s, CAMISA)
    if musculo > 0.05:
        r = (48 + 8 * math.sin(T * 10)) * s * musculo
        d.ellipse([om[0] - r, om[1] - r, om[0] + r, om[1] + r], fill=(255, 225, 90), outline=O, width=6)
        for k in range(8):
            a = k * math.pi / 4 + T
            d.line([(om[0] + math.cos(a) * r * 1.25, om[1] + math.sin(a) * r * 1.25),
                    (om[0] + math.cos(a) * r * 1.65, om[1] + math.sin(a) * r * 1.65)], fill=(255, 225, 90), width=int(10 * s))
    r = 40 * s
    d.ellipse([m[0] - r, m[1] - r, m[0] + r, m[1] + r], fill=PELE, outline=O, width=6)
    # cabeça
    hx, hy, R = cx, cy - 150 * s, 100 * s
    d.ellipse([hx - R * 1.12, hy - R * 1.2, hx + R * 1.12, hy + R * .7], fill=CABELO, outline=O, width=7)
    d.ellipse([hx - R, hy - R * .85, hx + R, hy + R], fill=PELE, outline=O, width=7)
    d.chord([hx - R, hy - R * 1.02, hx + R, hy + R * .3], 190, 350, fill=CABELO)
    for sx in (-1, 1):
        ex = hx + sx * 38 * s; rr = (22 if surpresa else 13) * s
        if surpresa: d.ellipse([ex - rr, hy - rr, ex + rr, hy + rr], fill=(255, 255, 255), outline=O, width=4)
        d.ellipse([ex - 9 * s + (6 * s if surpresa else 0), hy - 11 * s, ex + 9 * s + (6 * s if surpresa else 0), hy + 11 * s], fill=O)
    if surpresa:
        d.ellipse([hx - 18 * s, hy + 40 * s, hx + 18 * s, hy + 76 * s], fill=(120, 40, 40), outline=O, width=5)
    else:
        d.arc([hx - 34 * s, hy + 20 * s, hx + 34 * s, hy + 64 * s], 20, 160, fill=O, width=int(7 * s))
    return m


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    f = 0.5 + 0.5 * math.sin(T * 8)
    parede(d, 835, 600)
    m = pessoa(d, 515, 850, 1.0, T, ang=32, musculo=0)
    # força na parede
    for k in (-1, 0, 1):
        d.line([(m[0] + 52 + f * 12, m[1] + k * 34), (m[0] + 96 + f * 16, m[1] + k * 52)], fill=VERM, width=14)
    if label:
        k = pop(min(1, max(0, t - 0.2) / 0.5))
        if k > 0.05:
            rotulo(d, 860, 700, "30 s", int(92 * k) + 1, AMARELO, traduzir=False)
            rotulo(d, 560, 1235, "COM AS COSTAS DA MÃO", int(52 * k) + 1, AMARELO)


def c_flutua(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / 0.5); u = (t % 0.5) / 0.5
        rotulo(d, 540, 820, str(max(1, n)), int(320 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    g = ease(min(1, max(0, t - 1.8) / 2.2))
    m = pessoa(d, 470, 840, 1.0, T, ang=12 + 86 * g + math.sin(T * 3) * 3, surpresa=True, base=1290)
    for i in range(4):  # bolhinhas de "leveza"
        u = (T * .8 + i / 4) % 1
        x = m[0] - 45 + i * 32; y = m[1] + 120 - u * 60
        seta(d, x, y, x, y - 34, (255, 255, 255), 8)
    k = pop(min(1, max(0, t - 2.2) / 0.5))
    if k > 0.05:
        rotulo(d, 800, 600, "SOZINHO!", int(62 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1235, "PARECE QUE FLUTUA!", int(54 * k) + 1, AMARELO)


def c_piloto(d, img, t, T):
    selo(d)
    pessoa(d, 330, 850, 0.95, T, ang=97 + math.sin(T * 2.5) * 5, musculo=1.0, base=1290)
    k = pop(min(1, max(0, t - 0.4) / 0.5))
    if k > 0.05:
        rotulo(d, 720, 590, "O MÚSCULO NÃO DESLIGA", int(44 * k) + 1, (255, 225, 90))
    # 3 em cada 4
    for i in range(4):
        q = pop(min(1, max(0, t - 2.3 - i * .12) / 0.35))
        if q > 0.05:
            x = 690 + i * 100; c = (110, 230, 140) if i < 3 else (150, 150, 165); y = 1110
            d.ellipse([x - 28, y - 82, x + 28, y - 26], fill=c, outline=O, width=5)
            d.rounded_rectangle([x - 34, y - 20, x + 34, y + 80], radius=22, fill=c, outline=O, width=5)
            if i < 3: membro(d, [(x + 24, y), (x + 52, y - 46)], 12, c)
    k1 = pop(min(1, max(0, t - 2.6) / 0.5))
    if k1 > 0.05:
        rotulo(d, 840, 975, "3 EM CADA 4", int(52 * k1) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 1.0) / 0.5))
    if k2 > 0.05:
        rotulo(d, 540, 1235, "PILOTO AUTOMÁTICO!", int(54 * k2) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="EMPURRA!", titulo_y=400, desenho=g_teste, fundo=(AZ1, AZ2),
         fala="Faz isso agora: empurra a parede com as costas da mão por trinta segundos!"),
    dict(tipo="fato", titulo="SUBIU?", desenho=c_flutua, fundo=((255, 180, 80), (150, 60, 20)),
         fala="Três, dois, um... solta! O braço sobe sozinho, parece que flutua!"),
    dict(tipo="fato", titulo="O MOTIVO", desenho=c_piloto, fundo=((170, 110, 220), (44, 14, 84)),
         fala="O músculo fica no piloto automático! Funciona com três em cada quatro pessoas."),
    dict(tipo="cta", titulo="EMPURRA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(AZ1, AZ2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não subiu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "braco_sobe.mp4"))
