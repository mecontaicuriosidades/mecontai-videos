"""Poraquê, Parte 1 (BICHOS INSANOS #17). Formato v3 + ESTRATÉGIA DA SEMANA 30/11
(15–20 s, 1 fato + 1 virada, selo visual sem fala, 1 frase de opinião da MAIA). Convite sem a palavra proibida.
Fatos (de Santana et al., Nature Communications 2019; Smithsonian/Cornell/FAPESP 2019; Smithsonian National Zoo;
National Geographic): o poraquê (peixe-elétrico, gênero Electrophorus) vive na Amazônia; a espécie Electrophorus
voltai, descrita em 2019, deu um choque medido de 860 volts, o maior de qualquer animal; os órgãos elétricos ocupam
cerca de 80% do corpo; apesar do nome em inglês "electric eel", não é enguia (é um peixe-faca, parente dos bagres);
respira ar: sobe à superfície para tomar fôlego e pode se afogar se não conseguir."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, contador, O
import idioma

SERIE = "BICHOS INSANOS #17"
RIO1 = (40, 90, 70); RIO2 = (8, 24, 18)
CORPO = (90, 85, 60); CORPO2 = (60, 55, 40); BARRIGA = (235, 140, 60); RAIO = (255, 240, 90)
LAMA = (90, 70, 45)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def poraque(d, cx, cy, s, T, comp=1.0, lado=1, choque=0.0, bateria=False):
    """Peixe longo e ondulado (de lado). lado=1 cabeça à direita. choque>0 desenha raios em volta."""
    n = 18
    pts = []
    for i in range(n + 1):
        f = i / n
        x = cx + lado * (f - 0.5) * 760 * s * comp
        y = cy + math.sin(f * 5.5 - T * 4) * 40 * s * (1 - f * 0.6)
        pts.append((x, y))
    # corpo: círculos ao longo da linha (grosso na cabeça, fino na cauda)
    for i, (x, y) in enumerate(pts):
        f = i / n
        r = (22 + 48 * f) * s
        d.ellipse([x - r, y - r, x + r, y + r], fill=CORPO, outline=O, width=4)
    for i, (x, y) in enumerate(pts):
        f = i / n
        r = (22 + 48 * f) * s
        d.ellipse([x - r + 5, y - r + 5, x + r - 5, y + r - 5], fill=CORPO)
        d.chord([x - r * 0.9, y - r * 0.2, x + r * 0.9, y + r * 0.95], 0, 180, fill=BARRIGA)
    # "bateria" (órgão elétrico) nos 80% de trás
    if bateria:
        for i in range(2, int(n * 0.8)):
            x, y = pts[i]
            r = (22 + 48 * i / n) * s
            d.rectangle([x - r * 0.35, y - r * 0.35, x + r * 0.35, y + r * 0.35], fill=RAIO, outline=O, width=2)
    # cabeça
    hx, hy = pts[-1]
    d.ellipse([hx - 80 * s, hy - 62 * s, hx + 80 * s, hy + 62 * s], fill=CORPO, outline=O, width=5)
    d.chord([hx - 72 * s, hy - 10 * s, hx + 72 * s, hy + 58 * s], 0, 180, fill=BARRIGA)
    ex = hx + lado * 35 * s
    d.ellipse([ex - 13 * s, hy - 30 * s, ex + 13 * s, hy - 4 * s], fill=(250, 250, 230), outline=O, width=3)
    d.ellipse([ex - 5 * s, hy - 22 * s, ex + 5 * s, hy - 10 * s], fill=O)
    d.arc([hx + lado * 20 * s - 40 * s, hy, hx + lado * 20 * s + 50 * s, hy + 40 * s], 20, 150, fill=O, width=5)
    # raios do choque
    if choque > 0:
        for i in range(0, n + 1, 3):
            x, y = pts[i]
            a = (i * 1.7 + T * 7) % 6.28
            L = (60 + 50 * math.sin(T * 13 + i)) * s * choque
            x1, y1 = x + math.cos(a) * L, y + math.sin(a) * L
            xm, ym = (x + x1) / 2 + 18 * s, (y + y1) / 2 - 18 * s
            d.line([(x, y), (xm, ym), (x1, y1)], fill=RAIO, width=int(9 * s))


def g_choque(d, img, t, T, label=True):
    etiqueta(d)
    poraque(d, 540, 880, 1.15, T, comp=0.95, choque=1.0)
    if label:
        contador(d, 540, 1150, 860, t, dur=1.2, tam=110, sufixo=" VOLTS")
        k = pop(min(1, max(0, t - 0.6) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1240, "TOMADA DE CASA: 127 OU 220", int(40 * k) + 1, (255, 255, 255))


def c_bateria(d, img, t, T):
    selo(d)
    poraque(d, 540, 820, 1.05, T, comp=0.95, bateria=True)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 420, 640, "BATERIA", int(54 * k) + 1, RAIO)
        seta(d, 420, 670, 420, 780, cor=RAIO)
        rotulo(d, 540, 1040, "~80% DO CORPO", int(56 * k) + 1, AMARELO)
        rotulo(d, 540, 1130, "AMAZÔNIA", int(48 * k) + 1, (150, 255, 170))


def c_ar(d, img, t, T):
    # superfície da água no alto, peixe subindo com a boca para fora
    d.rectangle([0, 560, 1080, 600], fill=(120, 200, 230))
    for i in range(8):
        x = (i * 150 + T * 60) % 1200 - 60
        d.arc([x - 60, 540, x + 60, 610], 200, 340, fill=(230, 250, 255), width=6)
    sub = ease(min(1, t / 1.5))
    # peixe na vertical subindo (desenho simples: corpo em gomos)
    bx, by = 540, 1200 - 470 * sub
    for i in range(12):
        y = by + i * 48
        x = bx + math.sin(i * 0.6 - T * 3) * 30
        r = 60 - i * 3
        d.ellipse([x - r, y - r, x + r, y + r], fill=CORPO, outline=O, width=4)
    d.ellipse([bx - 70, by - 90, bx + 70, by + 40], fill=CORPO, outline=O, width=5)
    d.ellipse([bx - 30, by - 110, bx + 30, by - 70], fill=(60, 30, 30), outline=O, width=4)  # boca aberta
    for k in (-1, 1):
        d.ellipse([bx + k * 35 - 12, by - 55, bx + k * 35 + 12, by - 31], fill=(250, 250, 230), outline=O, width=3)
    # bolhas de ar
    for i in range(5):
        f = (T * 0.7 + i * 0.2) % 1
        y = by - 130 - f * 120
        d.ellipse([bx - 70 + i * 30 - 10, y - 10, bx - 70 + i * 30 + 10, y + 10], outline=(230, 250, 255), width=4)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 820, 760, "SOBE PRA", int(46 * k) + 1, (255, 255, 255))
        rotulo(d, 820, 820, "RESPIRAR!", int(46 * k) + 1, AMARELO)
        rotulo(d, 280, 1000, "NÃO É", int(44 * k) + 1, (255, 255, 255))
        rotulo(d, 280, 1060, "ENGUIA", int(44 * k) + 1, (255, 120, 120))


def c_cta(d, img, t, T):
    g_choque(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="860 VOLTS!", titulo_y=400, desenho=g_choque, fundo=(RIO1, RIO2),
         fala="Esse peixe dá um choque de oitocentos e sessenta volts!"),
    dict(tipo="fato", titulo="PORAQUÊ", desenho=c_bateria, fundo=((30, 70, 90), (6, 16, 24)),
         fala="É o poraquê, da Amazônia. Quase todo o corpo dele é bateria."),
    dict(tipo="fato", titulo="RESPIRA AR", desenho=c_ar, fundo=((30, 90, 110), (6, 20, 30)),
         fala="E nem enguia ele é: sobe pra respirar ar, senão se afoga. Bateria com fôlego!"),
    dict(tipo="cta", titulo="860 VOLTS!", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520, desenho=c_cta,
         fundo=(RIO1, RIO2),
         fala="Segue a Maia pra parte dois às seis, ainda mais louca! Porque esse peixe..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "poraque_p1.mp4"))
