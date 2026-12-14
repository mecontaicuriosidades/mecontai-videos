"""Cavalo-marinho, Parte 2 (BICHOS INSANOS #29). ESTRATÉGIA DA SEMANA 14/12: "ADIVINHA" (A ou B) no 1º segundo,
Parte 2 independente (abre com o desafio, sem recap; "parte um no perfil" só no fim), 15–20 s.
Fatos: o cavalo-marinho-anão (Hippocampus zosterae) é o peixe mais lento do mundo, ~1,5 m por hora (Guinness World
Records "Slowest fish"; Wikipedia "Dwarf seahorse"); cavalos-marinhos não têm estômago — a comida passa direto pelo
intestino, por isso comem quase o tempo todo (PBS Nature "Seahorse Fact Sheet"; The Conversation "Nine things you
don't know about seahorses"). Baiacu (opção B) é só a alternativa errada.
Importa cavalo_marinho/cartao/algas/selo/SERIE e cores de video_cavalo_marinho_p1."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
import idioma
from video_cavalo_marinho_p1 import cavalo_marinho, cartao, algas, selo, SERIE, LAR, LAR2, VERDE

FUNDO1 = (60, 200, 150); FUNDO2 = (6, 50, 46)
BAI = (240, 215, 90); BAI2 = (190, 160, 50)


def etiqueta(d):
    rotulo(d, 540, 300, f"{SERIE} · P2", 44, CIANO)


def baiacu(d, cx, cy, s, T):
    w = max(3, int(6 * s))
    r = 120 * s * (1 + 0.04 * math.sin(T * 4))
    for k in range(18):  # espinhos
        a = k * math.pi * 2 / 18
        x0, y0 = cx + math.cos(a) * r * 0.9, cy + math.sin(a) * r * 0.9
        x1, y1 = cx + math.cos(a) * (r + 30 * s), cy + math.sin(a) * (r + 30 * s)
        d.line([(x0, y0), (x1, y1)], fill=O, width=max(4, int(9 * s)))
    d.polygon([(cx - r + 10 * s, cy), (cx - r - 60 * s, cy - 45 * s), (cx - r - 60 * s, cy + 45 * s)], fill=BAI2, outline=O)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BAI, outline=O, width=w)
    d.ellipse([cx - r * 0.7, cy + r * 0.1, cx + r * 0.75, cy + r * 0.92], fill=(255, 245, 210))
    for (x, y) in ((-40, -50), (-10, -80), (-70, -10), (20, -55)):
        d.ellipse([cx + x * s - 9 * s, cy + y * s - 9 * s, cx + x * s + 9 * s, cy + y * s + 9 * s], fill=BAI2)
    ex, ey = cx + 50 * s, cy - 35 * s
    d.ellipse([ex - 24 * s, ey - 24 * s, ex + 24 * s, ey + 24 * s], fill=(255, 255, 255), outline=O, width=w)
    d.ellipse([ex - 4 * s, ey - 11 * s, ex + 16 * s, ey + 11 * s], fill=O)
    d.ellipse([cx + r - 30 * s, cy + 5 * s, cx + r + 4 * s, cy + 35 * s], fill=(230, 120, 110), outline=O, width=max(2, int(4 * s)))


def g_adivinha(d, img, t, T, label=True):
    etiqueta(d)
    cartao(d, 285, 870, "A")
    cavalo_marinho(d, 275, 905, 0.95, T, lado=1, cor=(250, 120, 160), cor2=(200, 70, 120))
    cartao(d, 795, 870, "B")
    baiacu(d, 810, 900, 0.95, T)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 640, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def c_lento(d, img, t, T):
    selo(d)
    algas(d, T, cor=(70, 160, 110))
    # régua de 1,5 m e o cavalo-marinho quase parado
    d.rounded_rectangle([90, 1080, 990, 1130], radius=20, fill=(255, 248, 232), outline=O, width=6)
    for i in range(11):
        x = 110 + i * 86
        d.line([(x, 1084), (x, 1104 if i % 5 else 1124)], fill=O, width=4)
    g = min(1, t / 6.0)
    x = 200 + 120 * g
    cavalo_marinho(d, x, 840, 1.05, T, lado=1, cor=(250, 120, 160), cor2=(200, 70, 120))
    # relógio
    cx, cy, r = 800, 760, 120
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=O, width=8)
    a = -math.pi / 2 + T * 1.5
    d.line([(cx, cy), (cx + math.cos(a) * r * 0.8, cy + math.sin(a) * r * 0.8)], fill=O, width=8)
    d.line([(cx, cy), (cx, cy - r * 0.5)], fill=O, width=12)
    k = pop(min(1, max(0, t - 0.6) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1200, "1,5 M POR HORA", int(56 * k) + 1, AMARELO)
    k2 = pop(min(1, max(0, t - 1.6) / 0.5))
    if k2 > 0.05:
        rotulo(d, 800, 930, "PEIXE MAIS LENTO", int(40 * k2) + 1, (255, 255, 255))


def c_estomago(d, img, t, T):
    selo(d)
    bx, by = cavalo_marinho(d, 470, 880, 1.5, T, lado=1, cor=(250, 120, 160), cor2=(200, 70, 120))
    # tubo reto dentro do corpo (sem estômago) com comidinhas passando
    top = (452, 730); bot = (440, 1015)
    d.line([top, bot], fill=O, width=26)
    d.line([top, bot], fill=(255, 235, 200), width=16)
    for i in range(4):
        u = (T * 0.9 + i / 4) % 1
        x = top[0] + (bot[0] - top[0]) * u; y = top[1] + (bot[1] - top[1]) * u
        d.ellipse([x - 12, y - 9, x + 12, y + 9], fill=(240, 110, 80), outline=O, width=3)
    # camarõezinhos chegando
    for i in range(5):
        u = (T * 0.5 + i / 5) % 1
        x = 1000 - u * 300; y = 640 + i * 40
        d.arc([x - 20, y - 12, x + 20, y + 12], 200, 340, fill=(240, 110, 80), width=8)
    k = pop(min(1, max(0, t - 0.4) / 0.5))
    if k > 0.05:
        rotulo(d, 800, 1010, "ZERO ESTÔMAGO", int(46 * k) + 1, (255, 255, 255))
        rotulo(d, 800, 1070, "PASSA DIRETO", int(46 * k) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 2.6) / 0.5))
    if k2 > 0.05:
        rotulo(d, 540, 1225, "LANCHINHO ETERNO!", int(54 * k2) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="MAIS LENTO", titulo_y=400, desenho=g_adivinha, fundo=(FUNDO1, FUNDO2),
         fala="Adivinha: qual desses é o peixe mais lento do mundo? A ou B?"),
    dict(tipo="fato", titulo="É O A!", desenho=c_lento, fundo=((120, 170, 240), (12, 30, 80)),
         fala="É o A, o cavalo-marinho! O anão nada só um metro e meio por hora."),
    dict(tipo="fato", titulo="SEM ESTÔMAGO", desenho=c_estomago, fundo=((250, 180, 90), (90, 40, 10)),
         fala="E ele nem tem estômago: a comida passa direto. Lanchinho eterno!"),
    dict(tipo="cta", titulo="MAIS LENTO", titulo_y=400, subtitulo="Parte 1 no perfil", subtitulo_y=520,
         desenho=c_cta, fundo=(FUNDO1, FUNDO2),
         fala="Segue pra ver o próximo Bichos Insanos amanhã! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "cavalo_marinho_p2.mp4"))
