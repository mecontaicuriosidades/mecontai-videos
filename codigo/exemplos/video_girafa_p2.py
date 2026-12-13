"""Girafa, Parte 2 (BICHOS INSANOS #28). ESTRATÉGIA DA SEMANA 07/12: abre com o fato mais forte, sem recap, e só no
fim diz "Parte um no canal". 15–20 s, opinião da MAIA, final em loop. Convite sem a palavra proibida.
Fatos (Discover Wildlife "Giraffe facts"; WorldAtlas "The long neck truth about giraffe bones"; EarthDate "Giraffes have
high blood pressure"; American Scientist "Watchdogs of the Savanna"): o pescoço da girafa (~1,8 m) tem 7 vértebras
cervicais, o mesmo número do pescoço humano, e cada uma pode passar de 25 cm; para bombear sangue até a cabeça o
coração pesa ~11 kg e a pressão arterial é cerca do dobro da humana.
Importa girafa/chao/selo/SERIE e cores de video_girafa_p1."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma
from video_girafa_p1 import girafa, chao, selo, SERIE, AMAR

ROXO1 = (170, 120, 220); ROXO2 = (36, 16, 70)
PELE = (240, 195, 160)
OSSO = (250, 248, 235)


def etiqueta(d, parte="P2"):
    rotulo(d, 540, 300, f"{SERIE} · {parte}", 44, CIANO)


def pescoco_humano(d, cx, cy, s, T):
    """Cabeça e pescoço humanos de perfil com as 7 vértebras aparecendo."""
    w = max(3, int(6 * s))
    d.rounded_rectangle([cx - 55 * s, cy - 20 * s, cx + 55 * s, cy + 200 * s], radius=int(30 * s), fill=PELE, outline=O, width=w)
    d.rounded_rectangle([cx - 150 * s, cy + 170 * s, cx + 150 * s, cy + 300 * s], radius=int(40 * s), fill=(80, 140, 220), outline=O, width=w)
    d.ellipse([cx - 120 * s, cy - 230 * s, cx + 120 * s, cy + 20 * s], fill=PELE, outline=O, width=w)
    d.chord([cx - 120 * s, cy - 230 * s, cx + 120 * s, cy - 40 * s], 180, 360, fill=(70, 45, 30), outline=O, width=w)
    d.ellipse([cx + 35 * s, cy - 120 * s, cx + 60 * s, cy - 95 * s], fill=O)
    for i in range(7):
        y = cy - 5 * s + i * 28 * s
        d.rounded_rectangle([cx - 20 * s, y, cx + 20 * s, y + 22 * s], radius=int(6 * s), fill=OSSO, outline=O, width=max(2, int(3 * s)))


def g_ossos(d, img, t, T, label=True):
    etiqueta(d)
    chao(d, 1200, (120, 170, 90))
    girafa(d, 330, 990, 0.8, T, pescoco_raiox=True)
    pescoco_humano(d, 870, 960, 0.75, T)
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 870, 700, "VOCÊ: 7", int(56 * k) + 1, (255, 255, 255))
            rotulo(d, 540, 1240, "OS MESMOS 7 OSSOS!", int(52 * k) + 1, AMARELO)


def c_vertebra(d, img, t, T):
    selo(d)
    # uma vértebra gigante deitada + régua
    g = pop(min(1, max(0, t - 0.2) / 0.6))
    cx, cy = 540, 820
    wv = 330 * g
    if g > 0.05:
        d.rounded_rectangle([cx - wv, cy - 70, cx + wv, cy + 70], radius=50, fill=OSSO, outline=O, width=8)
        for k in (-1, 1):
            d.ellipse([cx + k * wv - 70, cy - 90, cx + k * wv + 70, cy + 90], fill=OSSO, outline=O, width=8)
        d.polygon([(cx - 60, cy - 70), (cx, cy - 170 * g), (cx + 60, cy - 70)], fill=OSSO, outline=O)
        d.line([(cx - 60, cy - 70), (cx, cy - 170 * g), (cx + 60, cy - 70)], fill=O, width=8)
    k = pop(min(1, max(0, t - 0.9) / 0.5))
    if k > 0.05:
        y = 1000
        d.line([(cx - 330, y), (cx + 330, y)], fill=(255, 255, 255), width=8)
        for xx in (cx - 330, cx + 330):
            d.line([(xx, y - 25), (xx, y + 25)], fill=(255, 255, 255), width=8)
        rotulo(d, cx, 1070, "+25 CM CADA UM", int(56 * k) + 1, AMARELO)
    k2 = pop(min(1, max(0, t - 2.2) / 0.5))
    if k2 > 0.05:
        rotulo(d, 540, 1170, "UM OSSO DO PESCOÇO", int(46 * k2) + 1, (255, 255, 255))


def coracao(d, cx, cy, r, T, cor=(225, 50, 70)):
    b = 1 + 0.08 * max(0, math.sin(T * 7))
    r = r * b
    d.ellipse([cx - r, cy - r * 0.9, cx, cy + r * 0.1], fill=cor, outline=O, width=8)
    d.ellipse([cx, cy - r * 0.9, cx + r, cy + r * 0.1], fill=cor, outline=O, width=8)
    d.polygon([(cx - r * 0.97, cy - r * 0.25), (cx + r * 0.97, cy - r * 0.25), (cx, cy + r * 1.05)], fill=cor, outline=O)
    d.line([(cx - r * 0.97, cy - r * 0.25), (cx, cy + r * 1.05), (cx + r * 0.97, cy - r * 0.25)], fill=O, width=8)
    d.ellipse([cx - r * 0.7, cy - r * 0.7, cx - r * 0.35, cy - r * 0.4], fill=(255, 160, 170))


def c_coracao(d, img, t, T):
    selo(d)
    chao(d, 1200, (200, 150, 90))
    girafa(d, 260, 990, 0.8, T)
    # sangue subindo pelo pescoço
    for i in range(6):
        u = (T * 0.9 + i / 6) % 1
        x = 260 + (180 + 75 * u) * 0.8; y = 990 - (80 + 360 * u) * 0.8
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(230, 50, 70), outline=O, width=3)
    coracao(d, 800, 760, 120, T)
    k = pop(min(1, max(0, t - 0.6) / 0.5))
    if k > 0.05:
        rotulo(d, 800, 820, "~11 KG", int(56 * k) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 1.8) / 0.5))
    if k2 > 0.05:
        rotulo(d, 800, 1000, "PRESSÃO 2x", int(54 * k2) + 1, AMARELO)
        rotulo(d, 800, 1070, "A NOSSA", int(44 * k2) + 1, (255, 255, 255))
    k3 = pop(min(1, max(0, t - 2.6) / 0.5))
    if k3 > 0.05:
        rotulo(d, 540, 1250, "BOMBA DE CAIXA D'ÁGUA!", int(48 * k3) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_ossos(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="7 OSSOS!", titulo_y=400, desenho=g_ossos, fundo=(ROXO1, ROXO2),
         fala="Esse pescoço gigante tem os mesmos sete ossos que o seu!"),
    dict(tipo="fato", titulo="GIRAFA", desenho=c_vertebra, fundo=((90, 180, 200), (10, 40, 60)),
         fala="É a girafa! Cada osso desse pescoço passa de vinte e cinco centímetros."),
    dict(tipo="fato", titulo="O CORAÇÃO", desenho=c_coracao, fundo=((240, 120, 110), (70, 14, 20)),
         fala="E o coração pesa uns onze quilos, com o dobro da nossa pressão! Bomba de caixa d'água!"),
    dict(tipo="cta", titulo="7 OSSOS!", titulo_y=400, subtitulo="Parte 1 no canal", subtitulo_y=520,
         desenho=c_cta, fundo=(ROXO1, ROXO2),
         fala="Parte um no canal. Segue pra ver o próximo Bichos Insanos amanhã! Porque esse pescoço..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "girafa_p2.mp4"))
