"""Ornitorrinco, Parte 2 (BICHOS INSANOS #14). Importa desenhos de video_ornitorrinco_p1.
Fatos (Anich et al., Mammalia 2020 — National Geographic/Smithsonian 11/2020; Australian Museum; PBS Nature):
sob luz ultravioleta o pelo do ornitorrinco brilha em verde-azulado (biofluorescência), descoberta publicada em
2020 com exemplares de museu; o ornitorrinco não tem estômago (o esôfago liga direto ao intestino); a fêmea não tem
mamilos: o leite sai por poros em manchas da pele da barriga e os filhotes lambem."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_ornitorrinco_p1 import etiqueta, selo, ornitorrinco, ovo, RIO1, RIO2
import idioma

NEON = (90, 255, 200); UV = (150, 80, 255); NOITE1 = (35, 20, 70); NOITE2 = (8, 4, 22)
LEITE = (250, 250, 240)


def lanterna(d, x, y, ang_ok=True):
    d.rounded_rectangle([x - 40, y - 110, x + 40, y + 60], radius=16, fill=(60, 60, 75), outline=O, width=5)
    d.rectangle([x - 50, y + 50, x + 50, y + 80], fill=UV, outline=O, width=4)


def g_brilha(d, img, t, T, label=True):
    etiqueta(d, "P2")
    k = ease(min(1, t / 0.8))
    lanterna(d, 900, 650)
    # cone de luz UV
    d.polygon([(860, 740), (940, 740), (1000, 1150), (200, 1150)], outline=UV, width=6)
    cor = tuple(int(a + (b - a) * k) for a, b in zip((140, 90, 55), NEON))
    ornitorrinco(d, 520, 930 + math.sin(T * 2) * 6, 1.35, T, brilho=cor)
    if k > 0.6:
        brilhos(d, 520, 930, 260, T, n=10, cor=NEON)
    if label:
        kk = pop(min(1, max(0, t - 0.8) / 0.5))
        if kk > 0.05:
            rotulo(d, 540, 1180, "LUZ ULTRAVIOLETA", int(48 * kk) + 1, UV)


def c_2020(d, img, t, T):
    selo(d)
    # gaveta de museu com o bicho dentro + lâmpada UV
    d.rounded_rectangle([140, 620, 940, 1040], radius=20, fill=(120, 85, 55), outline=O, width=8)
    d.rectangle([180, 660, 900, 1000], fill=(235, 225, 200), outline=O, width=5)
    k = 1 if (T * 1.5) % 2 < 1.4 else 0
    ornitorrinco(d, 520, 830, 0.95, 0.0, olho_fechado=True, brilho=NEON if k else None)
    rotulo(d, 820, 960, "MUSEU", 40, (255, 255, 255))
    kk = pop(min(1, max(0, t - 0.4) / 0.5))
    if kk > 0.05:
        rotulo(d, 540, 1120, "DESCOBERTO EM 2020", int(54 * kk) + 1, AMARELO)


def c_estomago(d, img, t, T):
    selo(d)
    # corpo em "raio-x": tubo que vai direto ao intestino, sem bolsa
    d.ellipse([170, 560, 910, 1140], fill=(40, 40, 70), outline=CIANO, width=8)
    d.line([(860, 700), (620, 760), (480, 820)], fill=(255, 170, 170), width=26)
    # intestino em zigue-zague
    pts = [(480, 820)]
    for i in range(7):
        pts.append((300 + (i % 2) * 300, 860 + i * 34))
    d.line(pts, fill=(255, 140, 150), width=24, joint="curve")
    # estômago que "falta"
    d.ellipse([500, 620, 640, 740], outline=AMARELO, width=6)
    rotulo(d, 570, 680, "?", 70, AMARELO, traduzir=False)
    # comida descendo
    f = (T * 0.6) % 1
    x = 860 + (300 - 860) * f
    y = 700 + (1060 - 700) * f
    d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=(120, 220, 120), outline=O, width=3)
    kk = pop(min(1, max(0, t - 0.4) / 0.5))
    if kk > 0.05:
        rotulo(d, 540, 1210, "DIRETO PRO INTESTINO", int(48 * kk) + 1, (255, 255, 255))


def c_leite(d, img, t, T):
    selo(d)
    ornitorrinco(d, 540, 760, 1.3, T, lado=-1)
    # gotinhas brotando da barriga
    for i in range(5):
        f = (T * 0.7 + i / 5) % 1
        x = 430 + i * 55
        y = 860 + 90 * f
        r = 10 + 6 * (1 - f)
        d.ellipse([x - r, y - r, x + r, y + r], fill=LEITE, outline=O, width=3)
    # filhotes lambendo
    for x in (360, 720):
        d.ellipse([x - 70, 990, x + 70, 1070], fill=(200, 150, 120), outline=O, width=5)
        d.ellipse([x + (40 if x < 540 else -110), 1000, x + (110 if x < 540 else -40), 1035], fill=(80, 80, 90),
                  outline=O, width=4)
    kk = pop(min(1, max(0, t - 0.4) / 0.5))
    if kk > 0.05:
        rotulo(d, 540, 1150, "SEM MAMILOS", int(52 * kk) + 1, AMARELO)
        rotulo(d, 540, 1225, "O FILHOTE LAMBE", int(42 * kk) + 1, (255, 255, 255))


def c_cta(d, img, t, T):
    g_brilha(d, img, t + 2, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ELE BRILHA!", titulo_y=400, desenho=g_brilha, fundo=(NOITE1, NOITE2),
         fala="Esse bicho que bota ovo brilha no escuro! E o fim é o mais louco."),
    dict(tipo="fato", titulo="VERDE NEON", desenho=c_2020, fundo=((40, 30, 80), (10, 8, 25)),
         fala="É o ornitorrinco. Segue a Maia, que tem mais: na luz ultravioleta, o pelo dele fica verde neon!"),
    dict(tipo="fato", titulo="SEM ESTÔMAGO", desenho=c_estomago, fundo=((60, 30, 60), (18, 8, 18)),
         fala="Ele não tem estômago: a comida vai direto pro intestino."),
    dict(tipo="fato", titulo="LEITE NA PELE", desenho=c_leite, fundo=((30, 80, 100), (8, 22, 30)),
         fala="E não tem mamilo: o leite brota da pele e o filhote lambe. Um bicho montado com peças trocadas!"),
    dict(tipo="cta", titulo="ELE BRILHA!", titulo_y=400, subtitulo="Parte 1 no perfil", subtitulo_y=520, desenho=c_cta,
         fundo=(NOITE1, NOITE2),
         fala="Segue pra ver o próximo Bichos Insanos amanhã! Porque esse bicho que bota ovo..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "ornitorrinco_p2.mp4"))
