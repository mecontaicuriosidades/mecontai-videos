"""Faz o teste: fala a COR das palavras, não o que está escrito — o cérebro trava (CIÊNCIA BIZARRA #28).
Formato v3 + ESTRATÉGIA DA SEMANA 07/12: avulso "FAZ O TESTE" (a pessoa testa agora, na própria tela, sem risco),
instrução no 1º segundo, 15–20 s, opinião da MAIA, final em loop.
Fatos (J. R. Stroop, "Studies of interference in serial verbal reactions", Journal of Experimental Psychology, 1935;
APA "The Stroop effect"; MacLeod 1991, Psychological Bulletin; Wikipedia "Stroop effect"): quando a palavra de uma
cor está escrita com tinta de outra cor (ex.: "AZUL" em vermelho), dizer a cor da tinta é mais lento e dá mais erro
do que ler a palavra, porque a leitura, em quem lê fluente, é quase automática e atrapalha a resposta; o efeito tem o
nome do psicólogo John Ridley Stroop, que o publicou em 1935."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #28"
CINZA1 = (70, 80, 95); CINZA2 = (14, 16, 24)
VERM = (240, 60, 60); AZUL = (70, 140, 255); VERDE = (60, 210, 90); AMAR = (255, 215, 40); ROSA = (255, 110, 200)

# (palavra, cor da tinta) — sempre diferentes
GRADE = [("AZUL", VERM), ("VERDE", AMAR), ("AMARELO", AZUL),
         ("VERMELHO", VERDE), ("ROSA", AZUL), ("AZUL", VERDE)]


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def cartao(d, x0, y0, x1, y1):
    d.rounded_rectangle([x0, y0, x1, y1], radius=40, fill=(250, 248, 240), outline=O, width=8)


def grade(d, t, T, y0=560, destaque=True):
    cartao(d, 70, y0, 1010, y0 + 600)
    for i, (pal, cor) in enumerate(GRADE):
        col, lin = i % 2, i // 2
        x = 305 + col * 470
        y = y0 + 110 + lin * 190
        ativo = destaque and int(T * 1.6) % len(GRADE) == i
        tam = 84 if ativo else 70
        rotulo(d, x, y, pal, tam, cor)
        if ativo:
            d.rounded_rectangle([x - 215, y - 70, x + 215, y + 70], radius=24, outline=(30, 30, 30), width=6)


def g_cores(d, img, t, T, label=True):
    etiqueta(d)
    grade(d, t, T, destaque=label)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 600, 1230, "NÃO LEIA A PALAVRA!", int(58 * k) + 1, AMARELO)


def cerebro(d, cx, cy, s, T):
    d.ellipse([cx - 230 * s, cy - 160 * s, cx + 230 * s, cy + 160 * s], fill=(250, 160, 180), outline=O, width=8)
    for k in range(5):
        d.arc([cx - 200 * s + k * 70 * s, cy - 120 * s, cx - 100 * s + k * 70 * s, cy + 40 * s], 200, 340, fill=(200, 100, 130), width=7)
    d.line([(cx, cy - 150 * s), (cx, cy + 150 * s)], fill=(200, 100, 130), width=7)
    # olhinhos tontos
    for sx in (-1, 1):
        ex, ey = cx + sx * 70 * s, cy + 40 * s
        a = T * 8 * sx
        d.ellipse([ex - 26 * s, ey - 26 * s, ex + 26 * s, ey + 26 * s], fill=(255, 255, 255), outline=O, width=5)
        d.ellipse([ex + math.cos(a) * 10 * s - 9 * s, ey + math.sin(a) * 10 * s - 9 * s,
                   ex + math.cos(a) * 10 * s + 9 * s, ey + math.sin(a) * 10 * s + 9 * s], fill=O)


def c_trava(d, img, t, T):
    selo(d)
    cerebro(d, 540, 900, 1.0, T)
    # duas "ordens" brigando
    g = pop(min(1, t / 0.5))
    rotulo(d, 250, 640, "AZUL", int(72 * g) + 1, VERM)
    seta(d, 300, 690, 400, 760, cor=(255, 255, 255), w=10)
    rotulo(d, 830, 640, "VERMELHO?", int(60 * g) + 1, (255, 255, 255))
    seta(d, 780, 690, 680, 760, cor=(255, 255, 255), w=10)
    if int(T * 4) % 2 == 0:
        rotulo(d, 540, 700, "!?", 70, AMARELO)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1170, "LER É AUTOMÁTICO", int(54 * k) + 1, AMARELO)


def c_stroop(d, img, t, T):
    selo(d)
    # livro/artigo antigo + cronômetro
    cartao(d, 140, 560, 560, 1080)
    d.rectangle([180, 600, 520, 690], fill=(120, 80, 50))
    rotulo(d, 350, 645, "1935", 70, AMARELO, traduzir=False)
    for i in range(7):
        d.line([(190, 740 + i * 45), (510 - (i % 3) * 40, 740 + i * 45)], fill=(170, 170, 170), width=10)
    # cronômetro
    cx, cy, r = 790, 820, 170
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=O, width=10)
    d.rectangle([cx - 30, cy - r - 50, cx + 30, cy - r], fill=(180, 180, 190), outline=O, width=6)
    a = -math.pi / 2 + t * 1.8
    d.line([(cx, cy), (cx + math.cos(a) * (r - 30), cy + math.sin(a) * (r - 30))], fill=VERM, width=12)
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=O)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 790, 1060, "MAIS LENTO", int(48 * k) + 1, (255, 150, 150))
        rotulo(d, 540, 1200, "EFEITO STROOP", int(60 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_cores(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="FALA A COR", titulo_y=400, desenho=g_cores, fundo=(CINZA1, CINZA2),
         fala="Faz o teste: fala a cor de cada palavra, não o que está escrito!"),
    dict(tipo="fato", titulo="TRAVOU?", desenho=c_trava, fundo=((50, 110, 160), (8, 22, 40)),
         fala="Travou, né? Seu cérebro lê sozinho e atropela a cor."),
    dict(tipo="fato", titulo="TEM NOME", desenho=c_stroop, fundo=((150, 90, 40), (36, 18, 6)),
         fala="É o efeito Stroop, descrito em 1935. Seu cérebro é viciado em ler!"),
    dict(tipo="cta", titulo="FALA A COR", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(CINZA1, CINZA2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Agora tenta de novo..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "stroop.mp4"))
