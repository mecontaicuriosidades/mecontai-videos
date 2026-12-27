"""Barata: vive cerca de uma semana SEM a cabeça (BICHOS INSANOS #42). Vídeo ÚNICO do dia (sem Parte 1/2), "ADIVINHA" A ou B.
A = barata (resposta certa), B = gato (pegadinha). Resposta certa: A.
Fatos (Scientific American, "Fact or Fiction?: A Cockroach Can Live without Its Head", 2007, com o fisiologista Joseph
Kunkel, UMass Amherst): sem a cabeça a barata vive cerca de uma semana; ela respira por furinhos no corpo (espiráculos),
não pela boca nem pelo nariz, e o sangue não tem pressão alta como o nosso, então não sangra até morrer; sem boca ela não
bebe água e acaba morrendo de sede. A barata consegue segurar a respiração por uns 40 minutos (mesma fonte)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_cavalo_marinho_p1 import cartao

SERIE = "BICHOS INSANOS #42"
F1 = (110, 200, 210); F2 = (15, 70, 90)
CASCO = (150, 80, 40); CASCO2 = (110, 55, 25); BRILHO = (210, 140, 90); PERNA = (90, 45, 20)
GATO = (240, 160, 70); GATO2 = (205, 120, 45); ROSA = (250, 170, 180)
AGUA = (120, 200, 255)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def barata(d, cx, cy, s, T, cabeca=True, furos=False, anda=1.0, ang=0.0):
    """Barata vista de cima, cabeça pra cima; (cx, cy) = centro do corpo. cabeca=False tira a cabeça.
    furos=True mostra os furinhos de respirar (espiráculos) na lateral."""
    w = max(4, int(7 * s))
    # 6 pernas
    for i, yy in enumerate((-40, 20, 80)):
        for k in (-1, 1):
            fase = math.sin(T * 10 * anda + i * 2 + (k > 0) * math.pi) * 14 * anda
            x0, y0 = cx + k * 50 * s, cy + yy * s
            x1, y1 = cx + k * 130 * s, cy + (yy - 30 + fase) * s
            x2, y2 = cx + k * 175 * s, cy + (yy + 30 + (i - 1) * 25 + fase) * s
            d.line([(x0, y0), (x1, y1), (x2, y2)], fill=O, width=int(20 * s), joint="curve")
            d.line([(x0, y0), (x1, y1), (x2, y2)], fill=PERNA, width=int(11 * s), joint="curve")
    # abdômen
    el(d, cx, cy + 40 * s, 85 * s, 135 * s, CASCO, w)
    for j in range(5):
        y = cy + (-20 + j * 38) * s
        d.arc([cx - 82 * s, y - 40 * s, cx + 82 * s, y + 40 * s], 20, 160, fill=CASCO2, width=max(3, w - 2))
    d.line([(cx, cy - 60 * s), (cx, cy + 170 * s)], fill=CASCO2, width=max(3, w - 3))
    el(d, cx - 35 * s, cy + 10 * s, 18 * s, 50 * s, BRILHO, 0)
    if furos:
        for j in range(5):
            for k in (-1, 1):
                el(d, cx + k * 70 * s, cy + (-10 + j * 36) * s, 8 * s, 8 * s, (40, 20, 10), 3, o=(255, 230, 120))
    # "escudo" atrás da cabeça (pronoto)
    el(d, cx, cy - 85 * s, 92 * s, 55 * s, CASCO2, w)
    el(d, cx - 30 * s, cy - 95 * s, 25 * s, 14 * s, BRILHO, 0)
    if cabeca:
        hx, hy = cx, cy - 150 * s
        for k in (-1, 1):  # antenas
            a = math.sin(T * 3 + k) * .15
            pts = [(hx + k * 15 * s, hy - 20 * s), (hx + k * (70 + 20 * a * 10) * s, hy - 120 * s), (hx + k * (120 + 30 * a * 10) * s, hy - 230 * s)]
            d.line(pts, fill=O, width=int(12 * s), joint="curve")
            d.line(pts, fill=PERNA, width=int(6 * s), joint="curve")
        el(d, hx, hy, 42 * s, 32 * s, CASCO, w)
        for k in (-1, 1):
            el(d, hx + k * 20 * s, hy - 5 * s, 11 * s, 11 * s, (255, 255, 255), 3)
            el(d, hx + k * 22 * s, hy - 3 * s, 5 * s, 5 * s, O, 0)
    else:
        # pescoço "tampado": curativo
        d.rounded_rectangle([cx - 45 * s, cy - 150 * s, cx + 45 * s, cy - 120 * s], radius=int(12 * s), fill=(250, 220, 180), outline=O, width=max(3, w - 2))
        d.line([(cx - 20 * s, cy - 147 * s), (cx + 20 * s, cy - 123 * s)], fill=(220, 160, 130), width=3)


def gato(d, cx, cy, s, T):
    """Gato sentado de frente; (cx, cy) = centro da barriga."""
    w = max(4, int(7 * s))
    # rabo
    rb = [(cx + 90 * s, cy + 110 * s), (cx + 170 * s, cy + 60 * s + 20 * math.sin(T * 2) * s), (cx + 150 * s, cy - 40 * s)]
    d.line(rb, fill=O, width=int(44 * s), joint="curve"); d.line(rb, fill=GATO, width=int(30 * s), joint="curve")
    el(d, cx, cy + 40 * s, 110 * s, 120 * s, GATO, w)
    el(d, cx, cy + 60 * s, 60 * s, 80 * s, (255, 230, 200), 0)
    for k in (-1, 1):
        el(d, cx + k * 55 * s, cy + 155 * s, 38 * s, 22 * s, GATO, w)
    hx, hy = cx, cy - 130 * s
    for k in (-1, 1):
        d.polygon([(hx + k * 30 * s, hy - 70 * s), (hx + k * 105 * s, hy - 120 * s), (hx + k * 95 * s, hy - 20 * s)], fill=GATO, outline=O)
        d.polygon([(hx + k * 45 * s, hy - 70 * s), (hx + k * 92 * s, hy - 100 * s), (hx + k * 85 * s, hy - 40 * s)], fill=ROSA)
    el(d, hx, hy, 110 * s, 90 * s, GATO, w)
    for k in (-1, 1):
        d.line([(hx + k * 40 * s, hy - 60 * s), (hx + k * 50 * s, hy - 30 * s)], fill=GATO2, width=max(3, w - 2))
    pisca = T % 3.4 < .12
    for k in (-1, 1):
        if pisca:
            d.line([(hx + k * 55 * s, hy - 5 * s), (hx + k * 25 * s, hy - 5 * s)], fill=O, width=w)
        else:
            el(d, hx + k * 40 * s, hy - 5 * s, 20 * s, 24 * s, (190, 230, 90), 4)
            el(d, hx + k * 40 * s, hy - 5 * s, 6 * s, 18 * s, O, 0)
    d.polygon([(hx - 12 * s, hy + 25 * s), (hx + 12 * s, hy + 25 * s), (hx, hy + 38 * s)], fill=ROSA, outline=O)
    d.arc([hx - 25 * s, hy + 30 * s, hx, hy + 55 * s], 0, 180, fill=O, width=4)
    d.arc([hx, hy + 30 * s, hx + 25 * s, hy + 55 * s], 0, 180, fill=O, width=4)
    for k in (-1, 1):
        for j in (-1, 1):
            d.line([(hx + k * 40 * s, hy + 35 * s + j * 6 * s), (hx + k * 120 * s, hy + 25 * s + j * 18 * s)], fill=O, width=3)


def g_adivinha(d, img, t, T, label=True, resposta=0.0):
    etiqueta(d)
    cartao(d, 285, 870, "A", ok=True if resposta else None, k=resposta)
    barata(d, 285, 920, .9, T, anda=.6)
    cartao(d, 795, 870, "B", ok=False if resposta else None, k=resposta)
    gato(d, 795, 905, .95, T)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05: rotulo(d, 540, 1225, "A OU B?", int(64 * k) + 1, AMARELO)


def c_resposta(d, img, t, T):
    selo(d)
    k0 = ease(min(1, max(0, t - .2) / .6))
    cab = t < 1.4
    barata(d, 380, 900, 1.25, T, cabeca=cab, furos=t > 2.0, anda=1.0)
    k = pop(min(1, max(0, t - .2) / .4))
    if k > .05: rotulo(d, 800, 570, "A BARATA!", int(60 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 1.4) / .4))
    if k > .05:
        rotulo(d, 800, 670, "~1 SEMANA", int(56 * k) + 1, AMARELO)
        rotulo(d, 800, 732, "SEM CABEÇA!", int(48 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 2.0) / .4))
    if k > .05:
        seta(d, 760, 960, 490, 960, AMARELO, 12)
        rotulo(d, 820, 1040, "RESPIRA POR", int(44 * k) + 1, (255, 255, 255))
        rotulo(d, 820, 1095, "FURINHOS!", int(44 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - 3.6) / .4))
    if k > .05:
        # gota d'água riscada: sem boca, não bebe
        x, y = 820, 1190
        d.polygon([(x, y - 45), (x - 28, y + 5), (x + 28, y + 5)], fill=AGUA, outline=O)
        el(d, x, y + 8, 28, 28, AGUA, 6)
        d.line([(x - 50, y - 40), (x + 50, y + 45)], fill=O, width=20); d.line([(x - 50, y - 40), (x + 50, y + 45)], fill=(235, 60, 60), width=10)
        rotulo(d, 380, 1240, "MORRE DE SEDE", int(48 * k) + 1, AGUA)


def c_folego(d, img, t, T):
    selo(d)
    # barata embaixo d'água segurando o fôlego, com bochechinha de bolha
    d.rectangle([0, 760, 1080, 1300], fill=(50, 140, 200))
    for i in range(6):
        x = 90 + i * 180
        d.arc([x - 60, 740, x + 60, 790], 200, 340, fill=(180, 230, 255), width=6)
    barata(d, 540, 1075, .95, T, anda=.3)
    for j in range(4):
        by = 900 - ((T * 120 + j * 70) % 280)
        el(d, 560 + 30 * math.sin(T * 3 + j), by + 0, 12 + j * 3, 12 + j * 3, (200, 240, 255), 4)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05: rotulo(d, 540, 545, "SEGURA O FÔLEGO", int(54 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, t - .9) / .4))
    if k > .05: rotulo(d, 540, 630, "~40 MINUTOS!", int(70 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 2.8) / .4))
    if k > .05: rotulo(d, 540, 1238, "RESISTÊNCIA DE TANQUE!", int(50 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_adivinha(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="SEM CABEÇA", titulo_y=400, desenho=g_adivinha, fundo=(F1, F2),
         fala="Adivinha: qual desses bichos vive uma semana sem a cabeça? A ou B?"),
    dict(tipo="fato", titulo="É O A!", desenho=c_resposta, fundo=((255, 215, 140), (200, 110, 40)),
         fala="É o A! A barata! Ela respira por furinhos no corpo, não pela boca. Sem cabeça, só morre porque não consegue beber água!"),
    dict(tipo="fato", titulo="FÔLEGO", desenho=c_folego, fundo=((190, 235, 255), (40, 110, 170)),
         fala="E ela ainda segura a respiração por uns quarenta minutos. Resistência de tanque!"),
    dict(tipo="cta", titulo="SEM CABEÇA", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais bicho insano! E aí, adivinha..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "barata.mp4"))
