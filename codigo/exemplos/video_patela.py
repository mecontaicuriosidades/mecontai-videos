"""Faz o teste: perna esticada e relaxada, mexe a patela de lado — ela desliza; contrai a coxa e ela trava
(CIÊNCIA BIZARRA #78). Teste de JOELHO/COXA, sozinho e sem objeto, sentado, contagem 3-2-1, de leve e sem dor.
Fatos: a patela (rótula) é um osso sesamoide — fica dentro do tendão do músculo da coxa (quadríceps) — e é o maior
osso sesamoide do corpo (Wikipedia "Patella"; Cleveland Clinic "Patella"); com o músculo relaxado ela se mexe de lado,
com a coxa contraída o tendão estica e ela fica presa. Bebês nascem com a patela de cartilagem, que vira osso por volta
dos 2 aos 6 anos (Healthline "Do Babies Have Kneecaps?"; HowStuffWorks). O vídeo NÃO fala de lesões nem de dor."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #78"
F1 = (130, 200, 255); F2 = (20, 70, 170)
PELE = (240, 190, 150); PELE2 = (210, 150, 115); SHORT = (250, 120, 60)
OSSO = (248, 242, 225); TENDAO = (255, 160, 150); CARTI = (150, 220, 255)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def perna_esticada(d, y, T, desliza=0.0, trava=False, mao=True):
    """Perna esticada vista de cima: coxa à esquerda, joelho no meio (x=540), canela à direita.
    desliza (-1..1) move a patela de lado; trava=True deixa a coxa 'dura' (linhas de músculo)."""
    d.rounded_rectangle([-40, y - 120, 260, y + 120], radius=50, fill=SHORT, outline=O, width=8)
    membro(d, [(240, y), (540, y)], 210, PELE)
    membro(d, [(540, y), (900, y + 10)], 160, PELE)
    d.rounded_rectangle([880, y - 70, 1000, y + 90], radius=40, fill=PELE, outline=O, width=7)  # pé
    if trava:
        for k in (-1, 0, 1):
            d.arc([280, y - 80 + k * 40, 480, y - 10 + k * 40], 200, 340, fill=PELE2, width=6)
    px, py = 545, y + desliza * 45
    el(d, px, py, 62, 52, PELE2, 6)
    el(d, px - 10, py - 12, 22, 14, (250, 215, 185), 0)
    if mao:
        # dedo e polegar segurando a patela pelos lados
        d.rounded_rectangle([px - 120, py - 360, px + 130, py - 200], radius=60, fill=PELE2, outline=O, width=7)
        membro(d, [(px - 90, py - 220), (px - 85, py - 40)], 46, PELE2)
        membro(d, [(px + 100, py - 220), (px + 90, py - 40)], 50, PELE2)
    return px, py


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    perna_esticada(d, 960, T, desliza=math.sin(T * 4))
    for k in (-1, 1):
        seta(d, 680, 960 + k * 60, 680, 960 + k * 140, AMARELO, 10)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1250, "MEXE A PATELA DE LADO!", int(52 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    trava = u > 1.9
    perna_esticada(d, 1050, T, desliza=0 if trava else math.sin(T * 5), trava=trava)
    if not trava:
        k = pop(min(1, u / .4))
        if k > .05: rotulo(d, 540, 590, "DESLIZA!", int(70 * k) + 1, (255, 255, 255))
    else:
        k = pop(min(1, (u - 1.9) / .3))
        rotulo(d, 540, 540, "APERTA A COXA...", int(52 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 615, "TRAVOU!", int(72 * k) + 1, AMARELO)
        for a in range(0, 360, 45):
            r = math.radians(a)
            d.line([(545 + math.cos(r) * 85, 1050 + math.sin(r) * 75), (545 + math.cos(r) * 115, 1050 + math.sin(r) * 100)], fill=AMARELO, width=7)


def joelho_raiox(d, cx, cy, s, cartilagem=False):
    """Joelho de lado (raio X): fêmur em cima, tíbia embaixo, tendão na frente com a patela DENTRO."""
    w = max(4, int(7 * s))
    d.rounded_rectangle([cx - 230 * s, cy - 330 * s, cx + 170 * s, cy + 330 * s], radius=int(150 * s), fill=(40, 50, 80), outline=O, width=w)
    d.rounded_rectangle([cx - 80 * s, cy - 300 * s, cx + 30 * s, cy - 30 * s], radius=int(40 * s), fill=OSSO, outline=O, width=w)
    el(d, cx - 25 * s, cy - 40 * s, 80 * s, 50 * s, OSSO, w)
    d.rounded_rectangle([cx - 85 * s, cy + 20 * s, cx + 35 * s, cy + 300 * s], radius=int(30 * s), fill=OSSO, outline=O, width=w)
    # tendão (faixa rosa) passando na frente
    d.line([(cx + 75 * s, cy - 300 * s), (cx + 90 * s, cy - 20 * s), (cx + 40 * s, cy + 160 * s)], fill=O, width=int(48 * s), joint="curve")
    d.line([(cx + 75 * s, cy - 300 * s), (cx + 90 * s, cy - 20 * s), (cx + 40 * s, cy + 160 * s)], fill=TENDAO, width=int(34 * s), joint="curve")
    el(d, cx + 95 * s, cy - 40 * s, 38 * s, 62 * s, CARTI if cartilagem else OSSO, w)


def c_bebe(d, img, t, T):
    selo(d)
    joelho_raiox(d, 300, 970, .95)
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05:
        seta(d, 540, 760, 420, 910, AMARELO, 10)
        rotulo(d, 330, 515, "OSSO DENTRO", int(48 * k) + 1, (255, 255, 255))
        rotulo(d, 330, 580, "DE UM TENDÃO", int(48 * k) + 1, TENDAO)
    k = pop(min(1, max(0, t - 2.4) / .4))
    if k > .05:
        joelho_raiox(d, 800, 940, .6 * k, cartilagem=True)
        rotulo(d, 800, 1170, "BEBÊ: CARTILAGEM", int(42 * k) + 1, CARTI)
    k = pop(min(1, max(0, t - 6.3) / .4))
    if k > .05: rotulo(d, 540, 1255, "JOELHO DE BORRACHA!", int(54 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="DESLIZA!", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: perna esticada e relaxada, e mexe a patela de lado!"),
    dict(tipo="fato", titulo="SOLTA?", desenho=c_contagem, fundo=((255, 190, 210), (190, 50, 110)),
         fala="Três, dois, um... ela desliza! Agora aperta a coxa: travou!"),
    dict(tipo="fato", titulo="NO TENDÃO", desenho=c_bebe, fundo=((200, 230, 170), (60, 120, 50)),
         fala="A patela é um osso dentro de um tendão. E quando você era bebê, ela era só cartilagem: vira osso entre os dois e os seis anos. Joelho de borracha!"),
    dict(tipo="cta", titulo="DESLIZA!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Duvida? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "patela.mp4"))
