"""Rato-toupeira-pelado, Parte 2 (BICHOS INSANOS #15). Formato v3 + ESTRATÉGIA DA SEMANA 30/11 (15–20 s).
Fatos (Park et al., Science 2017; Univ. Illinois Chicago; PBS NewsHour; National Geographic; Smithsonian): em
laboratório, ratos-toupeira-pelados sobreviveram 18 minutos sem nenhum oxigênio e se recuperaram sem dano aparente;
sem oxigênio o corpo passa a queimar frutose (um caminho de energia que lembra o das plantas), o coração cai de
~200 para ~50 batidas por minuto e eles ficam imóveis, como desmaiados. Importa desenhos de video_rato_toupeira_p1."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, contador, O
import idioma
from video_rato_toupeira_p1 import rato_pelado, selo, SERIE, PELE, PELE2, TERRA1, TERRA2, TUNEL

AZUL1 = (40, 70, 120); AZUL2 = (10, 18, 40); FRUTA = (235, 70, 80); FOLHA = (90, 190, 90)


def etiqueta(d, parte="P2"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def bolha_o2(d, x, y, r, riscada=True):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(120, 200, 255), outline=O, width=5)
    rotulo(d, x, y, "O2", int(r * 0.8), (255, 255, 255), traduzir=False)
    if riscada:
        d.line([(x - r, y + r), (x + r, y - r)], fill=(235, 50, 50), width=12)


def cronometro(d, cx, cy, r, T):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 250, 250), outline=O, width=7)
    d.rectangle([cx - 18, cy - r - 30, cx + 18, cy - r], fill=(200, 200, 210), outline=O, width=4)
    a = T * 2.2
    d.line([(cx, cy), (cx + math.sin(a) * r * 0.8, cy - math.cos(a) * r * 0.8)], fill=(235, 50, 50), width=8)
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=O)


def g_semar(d, img, t, T, label=True):
    etiqueta(d)
    # câmara de vidro (só contorno) com o rato dormindo dentro
    d.rounded_rectangle([140, 640, 940, 1180], radius=40, outline=(200, 235, 255), width=10)
    rato_pelado(d, 500, 960, 1.05, T * 0.15, olho_fechado=True)
    bolha_o2(d, 820, 720, 60)
    cronometro(d, 260, 760, 75, T)
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1120, "ZERO OXIGÊNIO", int(52 * k) + 1, AMARELO)


def c_recap(d, img, t, T):
    selo(d)
    # rato num túnel com placa "37 ANOS"
    d.rectangle([60, 620, 1020, 1200], fill=TERRA2, outline=O, width=6)
    d.line([(60, 900), (1020, 900)], fill=TUNEL, width=200)
    andar = (T * 0.12) % 1
    rato_pelado(d, 300 + 400 * andar, 900, 0.85, T)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 680, "O DE 37 ANOS", int(56 * k) + 1, AMARELO)


def c_planta(d, img, t, T):
    # rato de lado ligado a uma "bateria" de frutose + coração lento
    rato_pelado(d, 330, 760, 0.85, T * 0.2, olho_fechado=True)
    # frutas/planta
    fx, fy = 830, 720
    d.line([(fx, fy + 140), (fx, fy - 40)], fill=(70, 140, 60), width=14)
    d.ellipse([fx - 110, fy - 40, fx - 10, fy + 20], fill=FOLHA, outline=O, width=5)
    d.ellipse([fx + 10, fy - 10, fx + 110, fy + 50], fill=FOLHA, outline=O, width=5)
    for dx, dy in ((-50, 60), (45, 95)):
        d.ellipse([fx + dx - 38, fy + dy - 38, fx + dx + 38, fy + dy + 38], fill=FRUTA, outline=O, width=5)
    seta(d, 720, 770, 520, 770, AMARELO, 14)
    # coração e número de batidas caindo
    cx, cy = 330, 1030
    b = 1 + 0.08 * max(0, math.sin(T * 2.5))
    d.polygon([(cx, cy + 60 * b), (cx - 70 * b, cy - 5), (cx - 40 * b, cy - 50 * b), (cx, cy - 25 * b),
               (cx + 40 * b, cy - 50 * b), (cx + 70 * b, cy - 5)], fill=(225, 50, 70), outline=O)
    n = 200 - 150 * ease(t / 2.5)
    rotulo(d, 640, 1030, idioma.num(n, 0), 90, (255, 255, 255), traduzir=False)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 830, 960, "FRUTOSE", int(50 * k) + 1, FRUTA)
        rotulo(d, 640, 1110, "BATIDAS POR MINUTO", int(36 * k) + 1, CIANO)


def c_cta(d, img, t, T):
    g_semar(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="18 MINUTOS!", titulo_y=400, desenho=g_semar, fundo=(AZUL1, AZUL2),
         fala="Esse rato pelado aguenta dezoito minutos sem oxigênio!"),
    dict(tipo="fato", titulo="O DENTUÇO", desenho=c_recap, fundo=((90, 60, 40), (25, 15, 8)),
         fala="É o rato-toupeira, aquele que vive trinta e sete anos."),
    dict(tipo="fato", titulo="MODO PLANTA", desenho=c_planta, fundo=((40, 90, 60), (10, 25, 15)),
         fala="Sem ar, ele queima frutose, igual planta, e o coração quase para. Depois acorda inteiro!"),
    dict(tipo="cta", titulo="18 MINUTOS!", titulo_y=400, subtitulo="Parte 1 no perfil", subtitulo_y=520,
         desenho=c_cta, fundo=(AZUL1, AZUL2),
         fala="Um rato movido a fruta! Segue pra ver o próximo Bichos Insanos amanhã! Porque esse rato..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "rato_toupeira_p2.mp4"))
