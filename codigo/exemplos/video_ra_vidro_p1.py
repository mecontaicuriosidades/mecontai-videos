"""Rã-de-vidro, Parte 1 (BICHOS INSANOS #16). Formato v3 + ESTRATÉGIA DA SEMANA 30/11
(15–20 s, 1 fato + 1 virada, selo visual sem fala, 1 frase de opinião da MAIA). Convite sem a palavra proibida.
Fatos (Taboada et al., Science 2022; Duke/NIH NIBIB; National Geographic; NPR): as rãs-de-vidro (família
Centrolenidae, ex.: Hyalinobatrachium fleischmanni) vivem nas florestas da América Central e do Sul, têm uns 2–3 cm
(menores que um polegar), a pele da barriga é transparente e dá para ver o coração batendo e os órgãos; de dia
dormem grudadas de cabeça pra baixo embaixo das folhas verdes, quase invisíveis."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "BICHOS INSANOS #16"
VERDE = (150, 225, 110); VERDE2 = (90, 170, 70); VIDRO = (215, 245, 225)
SANGUE = (225, 40, 60); ORGAO = (235, 150, 120); OSSO = (245, 245, 235)
MATA1 = (40, 110, 70); MATA2 = (8, 30, 18); FOLHA = (70, 160, 70); FOLHA2 = (40, 120, 50)


def etiqueta(d, parte="P1"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def ra_barriga(d, cx, cy, s, T, sangue=1.0):
    """Rã-de-vidro vista por baixo: barriga transparente (só contorno), coração batendo, órgãos.
    sangue=1 mostra o sangue no corpo todo; sangue=0 mostra o sangue escondido no fígado."""
    bat = 1 + 0.18 * max(0, math.sin(T * 9))
    # pernas (verdes, por trás)
    for k in (-1, 1):
        d.line([(cx + k * 70 * s, cy + 90 * s), (cx + k * 190 * s, cy + 170 * s), (cx + k * 120 * s, cy + 250 * s)],
               fill=VERDE2, width=int(34 * s), joint="curve")
        d.ellipse([cx + k * 120 * s - 40 * s, cy + 235 * s, cx + k * 120 * s + 40 * s, cy + 275 * s], fill=VERDE,
                  outline=O, width=4)
        d.line([(cx + k * 85 * s, cy - 40 * s), (cx + k * 185 * s, cy + 10 * s), (cx + k * 210 * s, cy - 60 * s)],
               fill=VERDE2, width=int(26 * s), joint="curve")
        d.ellipse([cx + k * 210 * s - 30 * s, cy - 90 * s, cx + k * 210 * s + 30 * s, cy - 40 * s], fill=VERDE,
                  outline=O, width=4)
    # contorno do corpo (barriga de vidro: fundo claro e só contorno)
    d.ellipse([cx - 120 * s, cy - 150 * s, cx + 120 * s, cy + 140 * s], fill=VIDRO, outline=O, width=6)
    # cabeça
    d.ellipse([cx - 105 * s, cy - 230 * s, cx + 105 * s, cy - 100 * s], fill=VERDE, outline=O, width=6)
    for k in (-1, 1):
        ex = cx + k * 70 * s
        d.ellipse([ex - 32 * s, cy - 245 * s, ex + 32 * s, cy - 180 * s], fill=(250, 240, 200), outline=O, width=5)
        d.ellipse([ex - 13 * s, cy - 225 * s, ex + 13 * s, cy - 198 * s], fill=O)
    # ossinhos da coluna (brancos)
    for i in range(6):
        y = cy - 110 * s + i * 38 * s
        d.rounded_rectangle([cx - 10 * s, y, cx + 10 * s, y + 26 * s], radius=int(6 * s), fill=OSSO, outline=O, width=2)
    # intestino (enrolado)
    for i in range(3):
        d.arc([cx - 80 * s + i * 20 * s, cy + 10 * s + i * 22 * s, cx + 20 * s + i * 20 * s, cy + 80 * s + i * 22 * s],
              0, 300, fill=ORGAO, width=int(12 * s))
    # fígado
    fig = (150, 40, 40) if sangue < 0.5 else (170, 90, 80)
    d.ellipse([cx - 95 * s, cy - 55 * s, cx + 35 * s, cy + 5 * s], fill=fig, outline=O, width=4)
    # coração batendo
    r = 30 * s * bat
    hx, hy = cx + 30 * s, cy - 80 * s
    cor_cor = SANGUE if sangue > 0.5 else (240, 170, 175)
    d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=cor_cor, outline=O, width=4)
    # vasos de sangue
    if sangue > 0.5:
        for k in (-1, 1):
            d.line([(hx, hy), (cx + k * 95 * s, cy + 100 * s)], fill=SANGUE, width=int(6 * s))
            d.line([(hx, hy), (cx + k * 150 * s, cy - 30 * s)], fill=SANGUE, width=int(5 * s))


def folha(d, cx, cy, s, ang=0):
    d.polygon([(cx - 330 * s, cy), (cx - 100 * s, cy - 150 * s), (cx + 250 * s, cy - 120 * s), (cx + 380 * s, cy),
               (cx + 250 * s, cy + 120 * s), (cx - 100 * s, cy + 150 * s)], fill=FOLHA, outline=O)
    d.line([(cx - 330 * s, cy), (cx + 380 * s, cy)], fill=FOLHA2, width=int(8 * s))
    for k in range(-2, 3):
        x = cx + k * 110 * s
        d.line([(x, cy), (x + 80 * s, cy - 100 * s)], fill=FOLHA2, width=int(5 * s))
        d.line([(x, cy), (x + 80 * s, cy + 100 * s)], fill=FOLHA2, width=int(5 * s))


def ra_costas(d, cx, cy, s, T, alfa=1.0):
    """Rã vista de cima, verde-clarinha com pintinhas (quase some na folha)."""
    c = tuple(int(VERDE[i] * alfa + FOLHA[i] * (1 - alfa)) for i in range(3))
    d.ellipse([cx - 70 * s, cy - 50 * s, cx + 70 * s, cy + 60 * s], fill=c, outline=FOLHA2, width=3)
    d.ellipse([cx - 55 * s, cy - 95 * s, cx + 55 * s, cy - 30 * s], fill=c, outline=FOLHA2, width=3)
    for k in (-1, 1):
        d.ellipse([cx + k * 38 * s - 16 * s, cy - 105 * s, cx + k * 38 * s + 16 * s, cy - 75 * s],
                  fill=(240, 235, 190), outline=FOLHA2, width=3)
    for (px, py) in ((-25, 0), (20, 20), (5, -20), (35, -5)):
        d.ellipse([cx + px * s - 5 * s, cy + py * s - 5 * s, cx + px * s + 5 * s, cy + py * s + 5 * s],
                  fill=(240, 240, 170))


def g_ra(d, img, t, T, label=True):
    etiqueta(d)
    ra_barriga(d, 540, 950, 1.3, T)
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            rotulo(d, 860, 700, "CORAÇÃO!", int(54 * k) + 1, AMARELO)
            seta(d, 800, 735, 625, 830)
            rotulo(d, 540, 1210, "BARRIGA DE VIDRO", int(48 * k) + 1, (255, 255, 255))


def c_mapa(d, img, t, T):
    selo(d)
    # mapa simplificado das Américas
    d.polygon([(330, 560), (470, 610), (520, 700), (600, 760), (640, 800)], fill=(80, 150, 90), outline=O)
    d.polygon([(600, 790), (720, 830), (820, 900), (800, 1010), (720, 1120), (660, 1220), (620, 1180), (600, 1050),
               (560, 930)], fill=(80, 150, 90), outline=O)
    pulso = 1 + 0.15 * math.sin(T * 6)
    for (x, y) in ((560, 760), (660, 880), (720, 960)):
        r = 22 * pulso
        d.ellipse([x - r, y - r, x + r, y + r], fill=AMARELO, outline=O, width=3)
    # polegar x rã
    d.rounded_rectangle([160, 860, 280, 1140], radius=55, fill=(240, 190, 150), outline=O, width=5)
    d.rounded_rectangle([175, 870, 265, 960], radius=30, fill=(250, 215, 200), outline=O, width=3)
    ra_costas(d, 380, 1080, 0.55, T)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 640, 1230, "AMÉRICA CENTRAL E DO SUL", int(40 * k) + 1, (255, 255, 255))
        rotulo(d, 270, 820, "MENOR QUE", int(40 * k) + 1, AMARELO)
        rotulo(d, 270, 1170, "UM POLEGAR", int(40 * k) + 1, AMARELO)


def c_folha(d, img, t, T):
    folha(d, 540, 850, 1.15)
    a = 1 - 0.6 * ease(t / 2.0)
    ra_costas(d, 600, 860, 1.0, T, alfa=a)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1120, "DORME NA FOLHA", int(52 * k) + 1, AMARELO)
        rotulo(d, 540, 1190, "QUASE INVISÍVEL", int(44 * k) + 1, (255, 255, 255))


def c_cta(d, img, t, T):
    g_ra(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="DE VIDRO!", titulo_y=400, desenho=g_ra, fundo=(MATA1, MATA2),
         fala="Essa rã tem a barriga transparente: dá pra ver o coração batendo!"),
    dict(tipo="fato", titulo="RÃ-DE-VIDRO", desenho=c_mapa, fundo=((40, 80, 120), (10, 20, 35)),
         fala="É a rã-de-vidro, das florestas da América. Menor que um polegar."),
    dict(tipo="fato", titulo="SOME NA FOLHA", desenho=c_folha, fundo=((60, 120, 60), (15, 35, 15)),
         fala="De dia, ela dorme embaixo de uma folha e quase some. Uma rã com janela!"),
    dict(tipo="cta", titulo="DE VIDRO!", titulo_y=400, subtitulo="PARTE 2 ÀS 18H", subtitulo_y=520, desenho=c_cta,
         fundo=(MATA1, MATA2),
         fala="Segue a Maia pra ver a parte dois às seis, com um sumiço! Porque essa rã..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "ra_vidro_p1.mp4"))
