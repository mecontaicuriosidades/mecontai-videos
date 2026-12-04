"""Sua digital é única (CIÊNCIA BIZARRA #19). Formato v3 + ESTRATÉGIA DA SEMANA 30/11 (15–20 s, corpo humano/"você",
selo visual sem fala, 1 frase de opinião da MAIA). Convite sem a palavra proibida.
Fatos: gêmeos idênticos têm o mesmo DNA mas impressões digitais diferentes, porque as cristas começam a se formar
por volta da 10ª semana de gestação e são moldadas por fatores do ambiente no útero (pressão, posição, líquido
amniótico, comprimento do cordão) (Wertheim & Maceo; NIH/MedlinePlus Genetics). Os coalas têm impressões digitais
muito parecidas com as humanas, difíceis de distinguir até ao microscópio (Henneberg, Lambert & Leigh, Nature 1996;
PBS NOVA)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #19"
ROXO1 = (90, 50, 140); ROXO2 = (20, 10, 36)
PELE = (240, 190, 150); PELE2 = (200, 140, 105)
CINZA = (160, 160, 170); CINZA2 = (110, 110, 120)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def digital(d, cx, cy, s, cor, var=0.0, T=0.0):
    """Impressão digital desenhada com arcos (var muda o desenho = digital diferente)."""
    for i in range(9):
        rx = (25 + i * 16) * s
        ry = (35 + i * 19) * s
        dx = math.sin(i * 1.3 + var * 3) * 8 * s
        a0 = 200 + 30 * math.sin(i + var * 5)
        a1 = 520 - 30 * math.cos(i * 0.7 + var * 4)
        d.arc([cx - rx + dx, cy - ry, cx + rx + dx, cy + ry], a0, a1, fill=cor, width=max(3, int(7 * s)))
    # pequena "ilha" que muda com var
    ix = cx + math.cos(var * 6) * 50 * s
    iy = cy + math.sin(var * 6) * 70 * s
    d.ellipse([ix - 8 * s, iy - 8 * s, ix + 8 * s, iy + 8 * s], fill=cor)


def dedo(d, cx, cy, s, T, var=0.0):
    d.rounded_rectangle([cx - 110 * s, cy - 170 * s, cx + 110 * s, cy + 260 * s], radius=int(110 * s), fill=PELE,
                        outline=O, width=6)
    digital(d, cx, cy - 20 * s, 0.75 * s, PELE2, var=var)


def g_gemeos(d, img, t, T, label=True):
    etiqueta(d)
    dedo(d, 320, 860, 1.0, T, var=0.0)
    dedo(d, 760, 860, 1.0, T, var=0.9)
    rotulo(d, 540, 820, "X", 80, (255, 120, 120), traduzir=False)
    if label:
        k = pop(min(1, max(0, t - 0.5) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1200, "GÊMEOS IDÊNTICOS", int(58 * k) + 1, AMARELO)


def c_barriga(d, img, t, T):
    selo(d)
    # barriga (útero) com bebê pequenininho e a mãozinha em destaque
    d.ellipse([200, 560, 880, 1160], fill=(240, 150, 160), outline=O, width=8)
    d.ellipse([250, 610, 830, 1110], fill=(255, 200, 190))
    # bebê encolhido
    bx, by = 540, 880 + math.sin(T * 2) * 8
    d.ellipse([bx - 130, by - 40, bx + 110, by + 160], fill=PELE, outline=O, width=5)
    d.ellipse([bx - 150, by - 190, bx + 30, by - 10], fill=PELE, outline=O, width=5)
    d.ellipse([bx - 90, by - 120, bx - 70, by - 100], fill=O)
    d.line([(bx + 110, by + 60), (bx + 260, by + 120)], fill=(230, 120, 140), width=16)  # cordão
    # mãozinha + lupa com a digital surgindo
    hx, hy = bx + 40, by - 40
    d.ellipse([hx - 30, hy - 30, hx + 30, hy + 30], fill=PELE, outline=O, width=4)
    lx, ly = 790, 680
    d.line([(hx + 20, hy - 20), (lx - 60, ly + 60)], fill=(255, 255, 255), width=4)
    d.ellipse([lx - 90, ly - 90, lx + 90, ly + 90], fill=(255, 230, 210), outline=O, width=8)
    f = ease(min(1, t / 1.5))
    digital(d, lx, ly, 0.45 * max(0.2, f), PELE2, var=0.3)
    d.line([(lx + 60, ly + 60), (lx + 120, ly + 120)], fill=O, width=16)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1210, "LÁ PELA 10ª SEMANA", int(54 * k) + 1, AMARELO)


def coala(d, cx, cy, s, T):
    # orelhas
    for k in (-1, 1):
        d.ellipse([cx + k * 150 * s - 80 * s, cy - 170 * s, cx + k * 150 * s + 80 * s, cy - 20 * s], fill=CINZA,
                  outline=O, width=6)
        d.ellipse([cx + k * 150 * s - 45 * s, cy - 135 * s, cx + k * 150 * s + 45 * s, cy - 55 * s],
                  fill=(240, 240, 245))
    d.ellipse([cx - 160 * s, cy - 130 * s, cx + 160 * s, cy + 150 * s], fill=CINZA, outline=O, width=6)
    d.ellipse([cx - 45 * s, cy - 10 * s, cx + 45 * s, cy + 90 * s], fill=(50, 45, 50), outline=O, width=4)  # nariz
    pis = int(T * 2) % 5 == 0
    for k in (-1, 1):
        ex, ey = cx + k * 80 * s, cy - 30 * s
        if pis:
            d.line([(ex - 15 * s, ey), (ex + 15 * s, ey)], fill=O, width=5)
        else:
            d.ellipse([ex - 14 * s, ey - 14 * s, ex + 14 * s, ey + 14 * s], fill=O)


def c_coala(d, img, t, T):
    # galho, coala, e lupa comparando o dedo do coala com o humano
    d.line([(0, 1000), (1080, 930)], fill=(110, 75, 40), width=40)
    for i in range(5):
        x = 120 + i * 220
        d.ellipse([x - 50, 930 - 40 + (i % 2) * 20, x + 50, 930 + (i % 2) * 20], fill=(90, 170, 90), outline=O,
                  width=4)
    coala(d, 300, 760, 0.85, T)
    # duas digitais lado a lado
    d.ellipse([600, 600, 800, 800], fill=(220, 220, 228), outline=O, width=6)
    digital(d, 700, 700, 0.5, CINZA2, var=0.5)
    d.ellipse([820, 600, 1020, 800], fill=(255, 225, 200), outline=O, width=6)
    digital(d, 920, 700, 0.5, PELE2, var=0.55)
    rotulo(d, 810, 700, "=", 70, AMARELO, traduzir=False)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 700, 850, "COALA", int(44 * k) + 1, (255, 255, 255))
        rotulo(d, 920, 850, "VOCÊ", int(44 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1120, "QUASE IGUAL!", int(60 * k) + 1, AMARELO)
        rotulo(d, 540, 1200, "ATÉ NO MICROSCÓPIO", int(46 * k) + 1, (150, 240, 255))


def c_cta(d, img, t, T):
    g_gemeos(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ÚNICA!", titulo_y=400, desenho=g_gemeos, fundo=(ROXO1, ROXO2),
         fala="Sua digital é tão única que nem gêmeo idêntico tem igual!"),
    dict(tipo="fato", titulo="NA BARRIGA", desenho=c_barriga, fundo=((140, 60, 90), (34, 12, 22)),
         fala="Ela se forma na barriga da mãe, lá pela décima semana, moldada pelo aperto."),
    dict(tipo="fato", titulo="O COALA", desenho=c_coala, fundo=((60, 130, 170), (12, 30, 44)),
         fala="Mas o coala tem digital quase igual à nossa. Suspeito perfeito!"),
    dict(tipo="cta", titulo="ÚNICA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520, desenho=c_cta,
         fundo=(ROXO1, ROXO2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Porque sua digital..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "digital_unica.mp4"))
