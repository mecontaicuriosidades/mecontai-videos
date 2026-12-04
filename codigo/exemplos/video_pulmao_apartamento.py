"""Seus pulmões abertos dariam um apartamento (CIÊNCIA BIZARRA #20). Formato v3 + ESTRATÉGIA DA SEMANA 30/11
(15–20 s, corpo humano/"você", selo visual sem fala, 1 frase de opinião da MAIA). Convite sem a palavra proibida.
Fatos: o pulmão humano adulto tem em média ~480 milhões de alvéolos (Ochs et al., Am J Respir Crit Care Med
2004; faixa 274–790 milhões), e a área de troca de gases somada fica por volta de 50 a 100 m², com o valor
de ~70 m² muito citado (Britannica; BioNumbers) — o tamanho de um apartamento de 2 quartos."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, contador, O
import idioma

SERIE = "CIÊNCIA BIZARRA #20"
CEU1 = (40, 120, 160); CEU2 = (8, 26, 40)
ROSA = (245, 140, 160); ROSA2 = (200, 90, 115); TRAQ = (230, 220, 210)
PISO = (230, 200, 150); PAREDE = (90, 70, 60)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def pulmoes(d, cx, cy, s, T):
    resp = 1 + 0.05 * math.sin(T * 2.5)
    # traqueia
    d.rounded_rectangle([cx - 22 * s, cy - 230 * s, cx + 22 * s, cy - 40 * s], radius=int(15 * s), fill=TRAQ,
                        outline=O, width=5)
    for i in range(5):
        y = cy - 210 * s + i * 34 * s
        d.line([(cx - 20 * s, y), (cx + 20 * s, y)], fill=(190, 175, 165), width=max(2, int(5 * s)))
    for k in (-1, 1):
        x0 = cx + k * 40 * s
        w = 170 * s * resp
        bx0, bx1 = (x0 - w, x0) if k < 0 else (x0, x0 + w)
        d.rounded_rectangle([bx0, cy - 170 * s * resp, bx1, cy + 230 * s * resp], radius=int(85 * s), fill=ROSA,
                            outline=O, width=6)
        # brônquios
        bx = cx + k * 20 * s
        d.line([(cx, cy - 40 * s), (cx + k * 90 * s, cy + 20 * s)], fill=ROSA2, width=max(3, int(12 * s)))
        for j in range(3):
            d.line([(cx + k * 90 * s, cy + 20 * s), (cx + k * (110 + j * 25) * s, cy + (90 + j * 50) * s)],
                   fill=ROSA2, width=max(2, int(7 * s)))


def planta(d, x0, y0, w, h, f=1.0, rotulos=True):
    """Planta baixa simples de um apartamento (desenha até a fração f)."""
    d.rectangle([x0, y0, x0 + w * f, y0 + h], fill=PISO, outline=PAREDE, width=10)
    if f > 0.5:
        d.line([(x0 + w * 0.55, y0), (x0 + w * 0.55, y0 + h)], fill=PAREDE, width=8)
        d.line([(x0 + w * 0.55, y0 + h * 0.5), (x0 + w * f, y0 + h * 0.5)], fill=PAREDE, width=8)
    if rotulos and f > 0.95:
        rotulo(d, x0 + w * 0.27, y0 + h * 0.5, "SALA", 40, (255, 255, 255))
        rotulo(d, x0 + w * 0.78, y0 + h * 0.25, "QUARTO", 36, (255, 255, 255))
        rotulo(d, x0 + w * 0.78, y0 + h * 0.75, "QUARTO", 36, (255, 255, 255))


def g_ap(d, img, t, T, label=True):
    etiqueta(d)
    f = ease(min(1, t / 1.0)) if label else 1.0
    planta(d, 90, 620, 900, 520, f=max(0.05, f), rotulos=False)
    pulmoes(d, 540, 880, 0.85, T)
    if label:
        k = pop(min(1, max(0, t - 0.5) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1210, "UM APARTAMENTO!", int(60 * k) + 1, AMARELO)


def c_alveolos(d, img, t, T):
    selo(d)
    # ramo de brônquio terminando em cachos de bolhinhas (alvéolos)
    d.line([(540, 560), (540, 760)], fill=ROSA2, width=26)
    pontas = [(300, 900), (540, 960), (780, 900)]
    for px, py in pontas:
        d.line([(540, 760), (px, py)], fill=ROSA2, width=18)
        for i in range(7):
            a = i * 2 * math.pi / 7 + T * 0.5
            r = 22 + 4 * math.sin(T * 2.5 + i)
            bx, by = px + math.cos(a) * 52, py + math.sin(a) * 52
            d.ellipse([bx - r, by - r, bx + r, by + r], fill=ROSA, outline=O, width=4)
        d.ellipse([px - 26, py - 26, px + 26, py + 26], fill=ROSA, outline=O, width=4)
    contador(d, 540, 1120, 480, t, dur=1.6, tam=88, sufixo=" MILHÕES")
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1210, "DE ALVÉOLOS", int(54 * k) + 1, (255, 255, 255))


def c_aberto(d, img, t, T):
    # as bolhinhas "abrem" e viram piso, preenchendo a planta
    f = ease(min(1, t / 1.8))
    planta(d, 90, 600, 900, 520, f=1.0, rotulos=f > 0.9)
    n = int(f * 40)
    for i in range(n):
        x = 130 + (i % 10) * 86
        y = 640 + (i // 10) * 120
        d.ellipse([x, y, x + 60, y + 60], fill=ROSA, outline=O, width=3)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1210, "~70 M² ABERTOS", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_ap(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="70 M²!", titulo_y=400, desenho=g_ap, fundo=(CEU1, CEU2),
         fala="Seus pulmões, abertos, cobririam um apartamento inteiro!"),
    dict(tipo="fato", titulo="ALVÉOLOS", desenho=c_alveolos, fundo=((150, 60, 90), (34, 12, 22)),
         fala="Lá dentro tem quase quinhentos milhões de bolhinhas de ar, os alvéolos."),
    dict(tipo="fato", titulo="DESDOBRADO", desenho=c_aberto, fundo=((90, 90, 60), (24, 24, 14)),
         fala="Abertas, dão uns setenta metros quadrados. Um dois-quartos dentro do peito!"),
    dict(tipo="cta", titulo="70 M²!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520, desenho=c_cta,
         fundo=(CEU1, CEU2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Porque seus pulmões..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "pulmao_apartamento.mp4"))
