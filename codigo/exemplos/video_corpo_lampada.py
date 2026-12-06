"""Seu corpo esquenta como uma lâmpada de 100 watts (CIÊNCIA BIZARRA #24). Formato v3 + ESTRATÉGIA DA SEMANA
30/11 (15–20 s, corpo humano/"você", selo visual sem fala, 1 frase de opinião da MAIA). Convite sem a palavra
proibida. Fatos (taxa metabólica de repouso de um adulto ≈ 80–100 W, quase toda liberada como calor — Physics
Forums/EIU Physics "How much heat does a human body produce", Tel Aviv University quiz 08/98, tabelas de
ASHRAE para carga térmica de ocupantes ≈ 100 W por pessoa sentada): o corpo queima a comida (metabolismo) e
libera calor para manter ~36–37 °C; por isso 10 pessoas paradas numa sala esquentam como um aquecedor de ~1.000 W.
Curiosidade, sem conselho médico."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, termometro, O
import idioma

SERIE = "CIÊNCIA BIZARRA #24"
QUENTE1 = (150, 70, 30); QUENTE2 = (34, 12, 6)
VIDRO = (255, 240, 170); LUZ = (255, 210, 60); PELE = (240, 190, 150)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def lampada(d, cx, cy, s, T, acesa=1.0):
    r = 120 * s
    if acesa > 0.05:
        for i in range(3):
            rr = r + (30 + i * 28) * s * (0.8 + 0.2 * math.sin(T * 4 + i))
            d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=LUZ, width=max(2, int(4 * s)))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=VIDRO if acesa > 0.05 else (200, 200, 190), outline=O,
              width=max(3, int(6 * s)))
    d.line([(cx - 30 * s, cy + 20 * s), (cx - 15 * s, cy - 30 * s), (cx, cy + 20 * s), (cx + 15 * s, cy - 30 * s),
            (cx + 30 * s, cy + 20 * s)], fill=(230, 120, 30), width=max(2, int(5 * s)))
    d.rectangle([cx - 55 * s, cy + r - 10 * s, cx + 55 * s, cy + r + 70 * s], fill=(170, 170, 180), outline=O,
                width=max(2, int(4 * s)))
    for k in range(3):
        y = cy + r + (8 + k * 20) * s
        d.line([(cx - 55 * s, y), (cx + 55 * s, y)], fill=O, width=max(1, int(3 * s)))


def pessoa(d, cx, base, s, cor, T=0.0, calor=True):
    if calor:
        for k in (-1, 0, 1):
            x = cx + k * 40 * s
            pts = [(x + 12 * s * math.sin(T * 4 + j + k), base - 330 * s - j * 25 * s) for j in range(6)]
            d.line(pts, fill=(255, 140, 60), width=max(2, int(6 * s)))
    d.ellipse([cx - 55 * s, base - 310 * s, cx + 55 * s, base - 200 * s], fill=PELE, outline=O, width=4)
    d.rounded_rectangle([cx - 85 * s, base - 200 * s, cx + 85 * s, base], radius=int(40 * s), fill=cor, outline=O,
                        width=4)
    for k in (-1, 1):
        d.ellipse([cx + k * 22 * s - 7 * s, base - 270 * s, cx + k * 22 * s + 7 * s, base - 255 * s], fill=O)


def g_lampada(d, img, t, T, label=True):
    etiqueta(d)
    pessoa(d, 330, 1180, 1.35, (60, 120, 200), T)
    rotulo(d, 540, 900, "=", 90, (255, 255, 255), traduzir=False)
    lampada(d, 780, 860, 1.0, T)
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            rotulo(d, 780, 1150, "~100 WATTS", int(64 * k) + 1, AMARELO)
            rotulo(d, 330, 1235, "PARADO", int(44 * k) + 1, (255, 255, 255))


def c_fornalha(d, img, t, T):
    selo(d)
    # comida entrando, virando calor
    g = (T * 0.6) % 1
    d.ellipse([300, 640, 780, 1120], fill=(200, 90, 60), outline=O, width=8)  # "fornalha" (barriga)
    for i in range(5):
        a = i * 1.25 + T
        x = 540 + 150 * math.cos(a) * g
        y = 880 + 150 * math.sin(a) * g
        d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=(250, 180, 60), outline=O, width=3)
    brilhos(d, 540, 880, 230, T, n=10, cor=(255, 150, 50))
    termometro(d, 900, 1150, 0.75)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 470, 600, "COMIDA VIRA CALOR", int(48 * k) + 1, (255, 255, 255))
        rotulo(d, 900, 680, "~36 °C", int(46 * k) + 1, AMARELO, traduzir=False)


def c_sala(d, img, t, T):
    # sala com 10 pessoas = aquecedor
    d.rectangle([90, 560, 990, 1080], outline=(255, 255, 255), width=6)
    n = min(10, int(1 + t * 6))
    for i in range(n):
        x = 180 + (i % 5) * 180
        base = 820 if i < 5 else 1060
        pessoa(d, x, base, 0.6, [(60, 120, 200), (200, 90, 90), (90, 170, 100), (200, 160, 60)][i % 4], T)
    k = pop(min(1, max(0, t - 1.2) / 0.5))
    if k > 0.05:
        d.rounded_rectangle([300, 1110, 780, 1180], radius=20, fill=(160, 160, 170), outline=O, width=4)
        for j in range(6):
            d.line([(330 + j * 75, 1125), (330 + j * 75, 1165)], fill=(255, 90, 40), width=8)
        rotulo(d, 540, 1240, "10 PESSOAS = 1.000 WATTS", int(50 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_lampada(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="100 WATTS!", titulo_y=400, desenho=g_lampada, fundo=(QUENTE1, QUENTE2),
         fala="Seu corpo, parado, esquenta quase como uma lâmpada de cem watts!"),
    dict(tipo="fato", titulo="A FORNALHA", desenho=c_fornalha, fundo=((120, 40, 40), (30, 8, 8)),
         fala="É você queimando a comida pra se manter nos trinta e seis graus."),
    dict(tipo="fato", titulo="A SALA", desenho=c_sala, fundo=((60, 60, 110), (14, 14, 30)),
         fala="Dez pessoas numa sala esquentam como um aquecedor de mil watts. Aquecedor ambulante!"),
    dict(tipo="cta", titulo="100 WATTS!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(QUENTE1, QUENTE2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Porque seu corpo..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "corpo_lampada.mp4"))
