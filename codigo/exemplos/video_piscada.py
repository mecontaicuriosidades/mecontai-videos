"""Você passa quase 10% do tempo acordado de olhos fechados (CIÊNCIA BIZARRA #15). ESTRATÉGIA DA SEMANA 30/11
(15–20 s, 1 fato + 1 virada, corpo humano/"você", selo visual sem fala, opinião da MAIA).
Fatos (Nakano et al., PNAS 2012, via Smithsonian Magazine; Bristow et al., Current Biology 2005 (UCL), via phys.org):
a gente pisca em média 15–20 vezes por minuto e, somando, fica de olhos fechados cerca de 10% do tempo acordado;
cada piscada dura uma fração de segundo (~0,1–0,4 s); durante a piscada o cérebro suprime a atividade das áreas
visuais, por isso não percebemos o escuro, e a imagem parece contínua."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, contador, O
import idioma

SERIE = "CIÊNCIA BIZARRA #15"
FUNDO1 = (90, 50, 120); FUNDO2 = (20, 10, 32)
PELE = (240, 190, 150); IRIS = (90, 160, 90)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def olho(d, cx, cy, s, fech):
    """Olho grande; fech de 0 (aberto) a 1 (fechado)."""
    w, h = 300 * s, 170 * s
    d.ellipse([cx - w, cy - h, cx + w, cy + h], fill=PELE, outline=O, width=7)
    ab = h * (1 - fech)
    if ab > 6:
        d.ellipse([cx - w * 0.92, cy - ab * 0.92, cx + w * 0.92, cy + ab * 0.92], fill=(250, 250, 250), outline=O,
                  width=5)
        r = min(105 * s, ab * 0.9)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=IRIS, outline=O, width=5)
        d.ellipse([cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45], fill=O)
        d.ellipse([cx + r * 0.2, cy - r * 0.5, cx + r * 0.45, cy - r * 0.25], fill=(255, 255, 255))
    else:
        d.arc([cx - w * 0.92, cy - 40 * s, cx + w * 0.92, cy + 40 * s], 10, 170, fill=O, width=8)
    # cílios
    for i in range(7):
        a = math.pi + (i + 1) * math.pi / 8
        x0, y0 = cx + math.cos(a) * w * 0.9, cy - ab * 0.9 if ab > 6 else cy + 30 * s
        d.line([(x0, y0), (x0 + math.cos(a) * 30 * s, y0 - 40 * s)], fill=O, width=6)


def piscando(T, per=1.6):
    f = (T % per) / 0.25
    return max(0.0, 1 - abs(f - 0.5) * 2) if f < 1 else 0.0


def g_olho(d, img, t, T, label=True):
    etiqueta(d)
    olho(d, 540, 880, 1.25, piscando(T))
    if label:
        k = pop(min(1, max(0, t - 0.4) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1150, "~10% DO TEMPO", int(64 * k) + 1, AMARELO)
            rotulo(d, 540, 1235, "ACORDADO, DE OLHO FECHADO", int(46 * k) + 1, (255, 255, 255))


def c_conta(d, img, t, T):
    selo(d)
    olho(d, 540, 760, 0.85, piscando(T, 1.1))
    contador(d, 540, 1000, 15, t, dur=1.5, tam=120, sufixo=" POR MINUTO")
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1110, "PISCADAS", int(52 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1200, "CADA UMA = UM APAGÃO", int(44 * k) + 1, (255, 150, 150))


def c_cerebro(d, img, t, T):
    # cérebro com um "botão" que desliga a visão
    cx, cy = 540, 800
    d.ellipse([cx - 250, cy - 180, cx + 250, cy + 170], fill=(245, 160, 180), outline=O, width=7)
    for i in range(5):
        d.arc([cx - 220 + i * 80, cy - 140, cx - 100 + i * 80, cy + 20], 200, 340, fill=(200, 110, 140), width=8)
        d.arc([cx - 200 + i * 75, cy - 10, cx - 90 + i * 75, cy + 130], 20, 160, fill=(200, 110, 140), width=8)
    d.line([(cx, cy - 170), (cx, cy + 160)], fill=(200, 110, 140), width=6)
    # tela que fica preta e volta (a "edição")
    off = piscando(T, 1.3) > 0.3
    tx, ty = 820, 1080
    d.rounded_rectangle([tx - 150, ty - 95, tx + 150, ty + 95], radius=20, fill=(20, 20, 30) if off else (120, 200, 255),
                        outline=O, width=6)
    if not off:
        d.ellipse([tx - 40, ty - 40, tx + 40, ty + 40], fill=AMARELO, outline=O, width=4)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 320, 1060, "DESLIGA", int(50 * k) + 1, AMARELO)
        rotulo(d, 320, 1125, "A VISÃO", int(50 * k) + 1, AMARELO)
        rotulo(d, 540, 1220, "E COLA AS IMAGENS", int(48 * k) + 1, (255, 255, 255))


def c_cta(d, img, t, T):
    g_olho(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="PISCOU!", titulo_y=400, desenho=g_olho, fundo=(FUNDO1, FUNDO2),
         fala="Você passa quase dez por cento do tempo acordado de olhos fechados!"),
    dict(tipo="fato", titulo="A PISCADA", desenho=c_conta, fundo=((40, 80, 120), (10, 18, 32)),
         fala="São umas quinze piscadas por minuto, e cada uma apaga sua visão."),
    dict(tipo="fato", titulo="O EDITOR", desenho=c_cerebro, fundo=((110, 40, 70), (28, 10, 18)),
         fala="E você nem vê o escuro: o cérebro corta e cola as imagens. Edição ao vivo!"),
    dict(tipo="cta", titulo="PISCOU!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520, desenho=c_cta,
         fundo=(FUNDO1, FUNDO2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Porque você..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "piscada.mp4"))
