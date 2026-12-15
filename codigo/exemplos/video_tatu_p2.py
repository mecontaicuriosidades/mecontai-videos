"""Tatu-galinha, Parte 2 (BICHOS INSANOS #30). ESTRATÉGIA DA SEMANA 14/12: "ADIVINHA" (A ou B), Parte 2 independente
(sem recap; "Parte 1 no perfil" só no fim), 15–20 s.
Fatos (Library of Congress "How high can a nine-banded armadillo jump?"; Florida Museum of Natural History "Five facts:
nine-banded armadillo"): ele atravessa riachos andando pelo fundo com as garras e prende a respiração por uns 6 minutos;
ou então engole ar, infla estômago e intestino e atravessa boiando. Pato (A) é só a alternativa errada.
Importa tatu/selo/SERIE de video_tatu_p1 e cartao de video_cavalo_marinho_p1."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_cavalo_marinho_p1 import cartao
from video_tatu_p1 import tatu, selo, SERIE
import idioma

RIO1 = (90, 205, 130); RIO2 = (8, 66, 52)
AGUA = (70, 160, 215); AGUA2 = (40, 110, 175); AREIA = (215, 180, 120)


def etiqueta(d):
    rotulo(d, 540, 300, f"{SERIE} · P2", 44, CIANO)


def pato(d, cx, cy, s, T):
    w = max(3, int(6 * s)); cy += math.sin(T * 3) * 5 * s
    for x in (-20, 35):
        d.line([(cx + x * s, cy + 80 * s), (cx + x * s, cy + 130 * s)], fill=(245, 150, 40), width=int(14 * s))
        d.ellipse([cx + (x - 12) * s, cy + 120 * s, cx + (x + 42) * s, cy + 142 * s], fill=(245, 150, 40), outline=O, width=max(2, w // 2))
    d.polygon([(cx - 100 * s, cy + 10 * s), (cx - 165 * s, cy - 35 * s), (cx - 90 * s, cy + 60 * s)], fill=(235, 225, 205), outline=O)
    d.ellipse([cx - 125 * s, cy - 45 * s, cx + 100 * s, cy + 100 * s], fill=(235, 225, 205), outline=O, width=w)
    d.ellipse([cx - 80 * s, cy - 15 * s, cx + 30 * s, cy + 62 * s], fill=(165, 125, 90), outline=O, width=w)
    d.rectangle([cx + 35 * s, cy - 90 * s, cx + 85 * s, cy + 0 * s], fill=(40, 130, 90))
    d.line([(cx + 33 * s, cy - 10 * s), (cx + 88 * s, cy + 2 * s)], fill=(255, 255, 255), width=int(12 * s))
    d.polygon([(cx + 105 * s, cy - 125 * s), (cx + 172 * s, cy - 100 * s), (cx + 105 * s, cy - 84 * s)], fill=(250, 180, 50), outline=O)
    d.ellipse([cx + 10 * s, cy - 165 * s, cx + 122 * s, cy - 60 * s], fill=(40, 130, 90), outline=O, width=w)
    d.ellipse([cx + 72 * s, cy - 136 * s, cx + 98 * s, cy - 108 * s], fill=(255, 255, 255), outline=O, width=max(2, w // 2))
    d.ellipse([cx + 82 * s, cy - 129 * s, cx + 94 * s, cy - 114 * s], fill=O)


def g_adivinha(d, img, t, T, label=True):
    etiqueta(d)
    cartao(d, 285, 870, "A")
    pato(d, 290, 910, 1.05, T)
    cartao(d, 795, 870, "B")
    tatu(d, 790, 915, 0.68, T, anda=0.4)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 640, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def rio(d, T, topo, fundo_y=None):
    pts = [(x, topo + math.sin(x / 60 + T * 3) * 10) for x in range(0, 1100, 20)]
    d.polygon(pts + [(1080, 1920), (0, 1920)], fill=AGUA)
    d.line(pts, fill=(235, 250, 255), width=10)
    if fundo_y:
        d.rectangle([0, fundo_y, 1080, 1920], fill=AREIA); d.line([(0, fundo_y), (1080, fundo_y)], fill=O, width=8)
        for i in range(7):
            x = (90 + i * 170 - T * 120) % 1200 - 60
            d.ellipse([x - 40, fundo_y - 24, x + 40, fundo_y + 24], fill=(150, 140, 135), outline=O, width=6)


def c_fundo(d, img, t, T):
    selo(d)
    rio(d, T, 560, 1140)
    for i in range(3):  # peixinhos espantados
        x = (1150 - T * 90 + i * 400) % 1250 - 80; y = 660 + i * 45
        d.polygon([(x + 30, y), (x + 62, y - 20), (x + 62, y + 20)], fill=(255, 170, 60), outline=O)
        d.ellipse([x - 38, y - 22, x + 38, y + 22], fill=(255, 170, 60), outline=O, width=5)
        d.ellipse([x - 25, y - 8, x - 13, y + 4], fill=O)
    tatu(d, 440, 1005, 1.05, T, anda=1.0)
    for i in range(5):
        u = (T * .5 + i / 5) % 1
        x = 765 + math.sin(u * 9 + i) * 16; y = 1040 - u * 440; r = 8 + 9 * u
        d.ellipse([x - r, y - r, x + r, y + r], outline=(235, 250, 255), width=5)
    k = pop(min(1, max(0, t - 1.6) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 830, "~6 MIN SEM RESPIRAR", int(58 * k) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 3.0) / 0.5))
    if k2 > 0.05:
        rotulo(d, 540, 1225, "ANDA COM AS GARRAS", int(52 * k2) + 1, AMARELO)


def c_boia(d, img, t, T):
    selo(d)
    g = ease(min(1, max(0, t - 0.8) / 1.4))
    yb = 800 + math.sin(T * 2.5) * 14
    tatu(d, 470, yb, 1.25, T, incha=g, anda=0.5)
    # água na frente: só a parte de baixo fica submersa
    topo = 935
    pts = [(x, topo + math.sin(x / 60 + T * 3) * 10) for x in range(0, 1100, 20)]
    d.polygon(pts + [(1080, 1920), (0, 1920)], fill=AGUA2)
    d.line(pts, fill=(235, 250, 255), width=10)
    for r in range(4):
        y = 1010 + r * 55; x = (r * 260 + T * 60) % 1000
        d.line([(x, y), (x + 110, y)], fill=(90, 165, 225), width=8)
    if g < 1:  # ar entrando
        for i in range(4):
            u = (T * 1.3 + i / 4) % 1
            x = 1050 - u * 190; y = 790 + i * 34
            d.line([(x, y), (x - 60, y)], fill=(255, 255, 255), width=10)
    k = pop(min(1, max(0, t - 0.5) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 560, "ENGOLE AR E INCHA", int(54 * k) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 2.8) / 0.5))
    if k2 > 0.05:
        rotulo(d, 540, 1225, "TATU INFLÁVEL!", int(58 * k2) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="PELO FUNDO", titulo_y=400, desenho=g_adivinha, fundo=(RIO1, RIO2),
         fala="Adivinha: qual desses atravessa o rio andando pelo fundo? A ou B?"),
    dict(tipo="fato", titulo="É O B!", desenho=c_fundo, fundo=((255, 205, 140), (200, 120, 80)),
         fala="É o B, o tatu! Ele prende o ar por uns seis minutos e vai andando com as garras."),
    dict(tipo="fato", titulo="MODO BOIA", desenho=c_boia, fundo=((255, 140, 130), (150, 50, 90)),
         fala="Ou então engole ar, incha a barriga e atravessa boiando. Tatu inflável!"),
    dict(tipo="cta", titulo="PELO FUNDO", titulo_y=400, subtitulo="Parte 1 no perfil", subtitulo_y=520,
         desenho=c_cta, fundo=(RIO1, RIO2),
         fala="Segue pra ver o próximo Bichos Insanos amanhã! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "tatu_p2.mp4"))
