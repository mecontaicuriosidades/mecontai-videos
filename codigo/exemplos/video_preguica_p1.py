"""Preguiça, Parte 1 (BICHOS INSANOS #24). Formato v3 + ESTRATÉGIA DA SEMANA 07/12 (15–20 s, 1º quadro legível com
objeto concreto — a preguiça pendurada no galho —, selo visual sem fala, opinião da MAIA). Convite sem a palavra
proibida.
Fatos (The Nature Conservancy, "The Incredible Adventure of the Pooping Sloth", 2018; Scientific American "Why Sloths
Leave the Trees to Defecate"; National Geographic "Can moths explain why sloths poo on the ground?", 2014 — Pauli et
al., Proc. R. Soc. B 2014; IFAW "Sloths"): a preguiça-de-três-dedos desce da árvore mais ou menos uma vez por semana
para fazer cocô no chão; num cocô só pode perder até cerca de um terço do peso do corpo (até ~30%); no pelo dela
crescem algas (Trichophilus) que deixam a pelagem esverdeada (e mariposas moram no pelo).
Os desenhos preguica/galho/selo/SERIE e as cores são importados pela P2."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "BICHOS INSANOS #24"
CEU1 = (110, 190, 170); CEU2 = (12, 52, 44)
PELO = (150, 125, 95); PELO2 = (110, 88, 64); ROSTO = (230, 210, 170); MASCARA = (60, 42, 30)
ALGA = (110, 170, 70); GALHO = (105, 70, 40); GALHO2 = (75, 48, 26); FOLHA = (70, 150, 60)
UNHA = (235, 225, 200)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def galho(d, x0, x1, y, folhas=True, T=0):
    d.rounded_rectangle([x0, y - 22, x1, y + 22], radius=22, fill=GALHO, outline=O, width=7)
    for i in range(6):
        xx = x0 + 40 + i * (x1 - x0 - 80) / 5
        d.line([(xx, y - 8), (xx + 40, y + 6)], fill=GALHO2, width=5)
    if folhas:
        for i in range(7):
            fx = x0 + 30 + i * (x1 - x0 - 60) / 6
            fy = y - 40 - 18 * math.sin(i * 1.7 + T * 1.5)
            d.ellipse([fx - 34, fy - 18, fx + 34, fy + 18], fill=FOLHA, outline=O, width=4)


def cabeca(d, hx, hy, s, T, ang=0.0, olho_fechado=False, sorri=True):
    """Cabeça redonda de frente com a 'máscara' escura dos olhos (marca da preguiça-de-três-dedos)."""
    r = 70 * s
    w = max(3, int(6 * s))
    d.ellipse([hx - r * 1.12, hy - r * 1.05, hx + r * 1.12, hy + r * 1.05], fill=PELO, outline=O, width=w)
    d.ellipse([hx - r * 0.85, hy - r * 0.75, hx + r * 0.85, hy + r * 0.8], fill=ROSTO)
    # máscara: faixas escuras que descem dos olhos para trás
    for sx in (-1, 1):
        ex = hx + sx * r * 0.38 + ang * r * 0.2
        ey = hy - r * 0.08
        d.polygon([(ex - r * 0.2, ey - r * 0.16), (ex + r * 0.2, ey - r * 0.16),
                   (ex + sx * r * 0.75, ey + r * 0.18), (ex + sx * r * 0.55, ey + r * 0.32)], fill=MASCARA)
        if olho_fechado:
            d.line([(ex - r * 0.12, ey), (ex + r * 0.12, ey)], fill=ROSTO, width=max(2, int(4 * s)))
        else:
            rr = r * 0.11
            d.ellipse([ex - rr, ey - rr, ex + rr, ey + rr], fill=(20, 14, 10))
            d.ellipse([ex - rr * 0.35, ey - rr * 0.6, ex + rr * 0.1, ey - rr * 0.15], fill=(255, 255, 255))
    nx, ny = hx + ang * r * 0.25, hy + r * 0.28
    d.ellipse([nx - r * 0.16, ny - r * 0.11, nx + r * 0.16, ny + r * 0.11], fill=(50, 34, 24))
    if sorri:
        d.arc([nx - r * 0.3, ny - r * 0.05, nx + r * 0.3, ny + r * 0.35], 20, 160, fill=(50, 34, 24), width=max(2, int(4 * s)))


def garras(d, x, y, s, para_cima=True):
    for k in (-1, 0, 1):
        bx = x + k * 14 * s
        if para_cima:
            d.arc([bx - 12 * s, y - 34 * s, bx + 14 * s, y + 4 * s], 180, 360, fill=UNHA, width=max(3, int(6 * s)))
        else:
            d.line([(bx, y), (bx + 4 * s, y + 26 * s)], fill=UNHA, width=max(3, int(6 * s)))


def manchas(d, cx, cy, s, n, verde):
    if verde <= 0:
        return
    for i in range(n):
        a = i * 2.39
        rr = (0.2 + 0.75 * ((i * 37) % 100) / 100)
        x = cx + math.cos(a) * 150 * s * rr
        y = cy + math.sin(a) * 70 * s * rr
        k = 18 * s * (0.6 + 0.4 * ((i * 53) % 10) / 10) * verde
        d.ellipse([x - k, y - k * 0.7, x + k, y + k * 0.7], fill=ALGA)


def preguica(d, cx, cy, s, T, galho_y=None, verde=0.0, olho_fechado=False, balanco=0.0):
    """Preguiça pendurada de costas para baixo num galho em galho_y (corpo centrado em cx, cy)."""
    w = max(3, int(7 * s))
    gy = galho_y if galho_y is not None else cy - 190 * s
    sw = balanco * math.sin(T * 1.6) * 12 * s
    cx = cx + sw
    # braços e pernas até o galho (atrás do corpo)
    for px, lx in ((-130, -165), (-60, -55), (70, 60), (140, 170)):
        a = (cx + px * s, cy - 10 * s)
        b = (cx + lx * s - sw * 0.6, gy)
        d.line([a, b], fill=O, width=int(50 * s))
        d.line([a, b], fill=PELO2, width=int(38 * s))
        garras(d, b[0], gy - 6 * s, s)
    # corpo
    d.ellipse([cx - 190 * s, cy - 85 * s, cx + 190 * s, cy + 95 * s], fill=PELO, outline=O, width=w)
    for i in range(9):
        x = cx - 150 * s + i * 38 * s
        d.arc([x - 20 * s, cy + 10 * s, x + 20 * s, cy + 70 * s], 20, 160, fill=PELO2, width=max(2, int(4 * s)))
    manchas(d, cx, cy + 10 * s, s, 16, verde)
    # cabeça no lado direito, virada pra frente
    cabeca(d, cx + 215 * s, cy + 40 * s, s, T, olho_fechado=olho_fechado)
    return cx


def g_pendurada(d, img, t, T, label=True):
    etiqueta(d)
    galho(d, 60, 1020, 640, T=T)
    preguica(d, 470, 860, 1.25, T, galho_y=640, balanco=1.0)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1160, "SÓ 1 VEZ POR SEMANA", int(60 * k) + 1, AMARELO)


def c_peso(d, img, t, T):
    selo(d)
    # tronco e chão
    d.rectangle([90, 470, 230, 1150], fill=GALHO, outline=O, width=7)
    d.rectangle([0, 1150, 1080, 1290], fill=(95, 70, 40), outline=O, width=6)
    # preguiça no chão, de barriga pra baixo, abraçada no tronco
    w = 6
    d.ellipse([230, 960, 640, 1140], fill=PELO, outline=O, width=w)
    for x0 in (250, 560):
        d.line([(x0 + 40, 1110), (x0 - 10, 1155)], fill=O, width=44)
        d.line([(x0 + 40, 1110), (x0 - 10, 1155)], fill=PELO2, width=32)
    d.line([(300, 1000), (220, 900)], fill=O, width=46)
    d.line([(300, 1000), (220, 900)], fill=PELO2, width=34)
    garras(d, 222, 880, 1.0, para_cima=False)
    cabeca(d, 640, 990, 0.95, T, olho_fechado=(t > 0.8))
    # montinho de cocô
    g = ease(min(1, t / 1.0))
    for i in range(int(3 + 9 * g)):
        x = 560 - (i % 4) * 34 + (i // 4) * 16
        y = 1140 - (i // 4) * 26
        d.ellipse([x - 22, y - 16, x + 22, y + 16], fill=(90, 60, 30), outline=O, width=3)
    # medidor de peso: 3 blocos, um some
    bx, by = 760, 560
    for k in range(3):
        y0 = by + k * 120
        sumiu = (k == 0 and t > 1.0)
        cor = (70, 70, 80) if sumiu else (120, 220, 150)
        d.rounded_rectangle([bx, y0, bx + 220, y0 + 100], radius=16, fill=cor, outline=O, width=6)
    if t > 1.0:
        rotulo(d, bx + 110, by + 50, "-1/3", 58, (255, 120, 120), traduzir=False)
    rotulo(d, bx + 110, by + 400, "PESO", 40, (255, 255, 255))
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1230, "QUASE 1/3 DO PESO NUM COCÔ", int(44 * k) + 1, AMARELO)


def c_alga(d, img, t, T):
    selo(d)
    galho(d, -20, 1100, 560, folhas=False)
    g = ease(min(1, t / 1.6))
    preguica(d, 470, 820, 1.25, T, galho_y=560, verde=0.3 + 0.9 * g)
    brilhos(d, 420, 830, 230, T, n=6, cor=(170, 240, 120))
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1140, "ALGA CRESCENDO NO PELO", int(50 * k) + 1, (170, 240, 120))
        rotulo(d, 540, 1225, "PLANTA AMBULANTE!", int(46 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_pendurada(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="COCÔ!", titulo_y=400, desenho=g_pendurada, fundo=(CEU1, CEU2),
         fala="Esse bicho desce da árvore só pra fazer cocô, uma vez por semana!"),
    dict(tipo="fato", titulo="A PREGUIÇA", desenho=c_peso, fundo=((215, 160, 90), (60, 34, 12)),
         fala="É a preguiça: num cocô só, ela perde quase um terço do peso!"),
    dict(tipo="fato", titulo="PELO VERDE", desenho=c_alga, fundo=((90, 110, 170), (16, 20, 48)),
         fala="E no pelo dela cresce alga: fica verdinha! Planta ambulante!"),
    dict(tipo="cta", titulo="COCÔ!", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520,
         desenho=c_cta, fundo=(CEU1, CEU2),
         fala="Segue a Maia: parte dois às seis, mais louca! Porque esse bicho..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "preguica_p1.mp4"))
