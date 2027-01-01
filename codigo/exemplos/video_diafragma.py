"""Faz o teste: uma mão na BARRIGA, outra no PEITO, e puxa o ar devagar — a BARRIGA estufa (CIÊNCIA BIZARRA #91).
Teste de BARRIGA/respiração, sozinho e sem objeto, contagem 3-2-1, respiração lenta pelo nariz, sem prender o ar.
Fatos: ao puxar o ar, o diafragma — músculo fino em forma de cúpula embaixo dos pulmões e do coração — contrai,
achata e desce em direção ao abdômen; o peito se expande e o ar entra; ao soltar, ele relaxa e volta a subir
(Cleveland Clinic "Diaphragm"). Na respiração diafragmática, a mão da barriga sobe e a do peito quase não se mexe
(Cleveland Clinic "Diaphragmatic Breathing"). A barriga estufa porque o diafragma empurra os órgãos pra baixo e pra
frente — o ar não vai pra barriga."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #91"
F1 = (40, 170, 170); F2 = (10, 60, 70)
PELE = (240, 190, 150); PELE2 = (205, 145, 110); CAB = (40, 30, 30); BLUSA = (250, 150, 60); BLUSA2 = (210, 110, 40)
PULMAO = (255, 150, 170); PULMAO2 = (220, 100, 130); DIAF = (200, 60, 70); ORG = (250, 200, 120); AR = (170, 230, 255)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def resp(T, per=3.0):
    """0..1..0 suave: puxa o ar (sobe) e solta, uma vez a cada 'per' segundos."""
    return .5 - .5 * math.cos(2 * math.pi * (T % per) / per)


def mao(d, x, y, s, lado=1):
    """Mão espalmada deitada na roupa, dedos para o lado 'lado'."""
    w = max(4, int(6 * s))
    d.rounded_rectangle([x - 70 * s, y - 40 * s, x + 70 * s, y + 40 * s], radius=int(30 * s), fill=PELE, outline=O, width=w)
    for i in range(4):
        yy = y - 30 * s + i * 20 * s
        d.rounded_rectangle([x + lado * 50 * s - 50 * s, yy - 8 * s, x + lado * 50 * s + 55 * s, yy + 10 * s],
                            radius=int(9 * s), fill=PELE, outline=O, width=max(3, w - 2))


def pessoa(d, cx, cy, s, T, estufa=0.0, maos=True, olho_fechado=False):
    """Pessoa de lado (perfil olhando pra direita), do quadril pra cima; (cx, cy) = centro da cabeça.
    estufa (0..1) = quanto a barriga vai pra frente. Devolve (x, y) da mão do peito e da mão da barriga."""
    w = max(4, int(7 * s))
    X = lambda x: cx + x * s
    Y = lambda y: cy + y * s
    frente_b = 120 + 60 * estufa       # barriga
    frente_p = 105 + 8 * estufa        # peito quase parado
    # tronco de perfil (costas retas à esquerda, frente à direita)
    pts = [(X(-110), Y(150)), (X(-120), Y(720)), (X(frente_b - 20), Y(720)), (X(frente_b), Y(560)),
           (X(frente_b - 10), Y(450)), (X(frente_p), Y(330)), (X(70), Y(160))]
    d.polygon(pts, fill=BLUSA, outline=O)
    d.line(pts + [pts[0]], fill=O, width=w)
    # pescoço e cabeça
    d.rectangle([X(-30), Y(80), X(40), Y(170)], fill=PELE, outline=O, width=w)
    el(d, cx, cy, 120 * s, 125 * s, PELE, w)
    d.chord([X(-135), Y(-145), X(115), Y(40)], 150, 350, fill=CAB, outline=O, width=w)
    el(d, X(-10), Y(0), 22 * s, 30 * s, PELE2, max(3, w - 3))       # orelha
    if olho_fechado: d.arc([X(55), Y(-20), X(85), Y(0)], 0, 180, fill=O, width=w)
    else: el(d, X(70), Y(-15), 10 * s, 12 * s, O, 0)
    d.polygon([(X(115), Y(0)), (X(140), Y(30)), (X(112), Y(38))], fill=PELE, outline=O)   # nariz
    d.arc([X(70), Y(45), X(110), Y(70)], 20, 160, fill=O, width=w)
    mp = (X(frente_p + 30), Y(360)); mb = (X(frente_b + 30), Y(540))
    if maos:
        for (hx, hy) in (mp, mb):
            d.line([(X(-20), Y(230)), (X(-10), hy + 30 * s), (hx - 40 * s, hy)], fill=O, width=int(50 * s), joint="curve")
            d.line([(X(-20), Y(230)), (X(-10), hy + 30 * s), (hx - 40 * s, hy)], fill=BLUSA2, width=int(36 * s), joint="curve")
            mao(d, hx, hy, s, -1)
    return mp, mb


def ar_nariz(d, x, y, T, k):
    for i in range(3):
        u = (T * 1.6 + i / 3) % 1
        xx = x + 150 - u * 140
        d.line([(xx, y + 10 * math.sin(u * 6)), (xx + 40, y + 10 * math.sin(u * 6))], fill=AR, width=int(9 * k) + 1)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    e = resp(T, 3.0) if label else 0.0
    mp, mb = pessoa(d, 400, 650, .82, T, estufa=e)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05:
            rotulo(d, 870, mp[1] - 40, "PEITO", int(48 * k) + 1, (255, 255, 255))
            seta(d, 800, mp[1] - 10, mp[0] + 80, mp[1], AMARELO, 10)
            rotulo(d, 880, mb[1] + 60, "BARRIGA", int(48 * k) + 1, AMARELO)
            seta(d, 800, mb[1] + 40, mb[0] + 80, mb[1], AMARELO, 10)
        k = pop(min(1, max(0, t - 1.2) / .5))
        if k > .05: rotulo(d, 540, 1250, "PUXA O AR DEVAGAR", int(50 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    e = min(1, u / 1.6)
    mp, mb = pessoa(d, 400, 650, .82, T, estufa=e, olho_fechado=True)
    ar_nariz(d, 400 + 130 * .82, 650, T, 1)
    k = pop(min(1, max(0, u - .4) / .4))
    if k > .05:
        seta(d, mb[0] + 100, mb[1] + 90, mb[0] + 200, mb[1] + 90, AMARELO, 12)
        rotulo(d, 540, 1250, "A BARRIGA ESTUFOU!", int(54 * k) + 1, AMARELO)
    k = pop(min(1, max(0, u - 1.4) / .4))
    if k > .05: rotulo(d, 800, mp[1] - 90, "PEITO: QUASE NADA", int(38 * k) + 1, (255, 255, 255))


def corte(d, cx, cy, s, desce):
    """Tronco por dentro, de frente: 2 pulmões, diafragma em cúpula (desce achatando) e órgãos embaixo."""
    w = max(4, int(7 * s))
    X = lambda x: cx + x * s
    Y = lambda y: cy + y * s
    d.rounded_rectangle([X(-300), Y(-330), X(300), Y(380)], radius=int(120 * s), fill=(255, 225, 200), outline=O, width=w)
    dy = 70 * desce
    for k in (-1, 1):
        el(d, X(k * 125), Y(-60 + dy / 2), (110 + 10 * desce) * s, (190 + dy / 2) * s, PULMAO, w)
        for i in range(3):
            d.line([(X(k * 40), Y(-160 + i * 60)), (X(k * (90 + i * 30)), Y(-100 + i * 60 + dy / 2))], fill=PULMAO2, width=max(3, w - 2))
    d.line([(X(0), Y(-330)), (X(0), Y(-180))], fill=PULMAO2, width=int(22 * s))
    # órgãos (empurrados pra baixo e pra fora)
    el(d, X(0), Y(270 + dy * .6), (210 + 30 * desce) * s, (90 - 10 * desce) * s, ORG, w)
    # diafragma: cúpula que achata
    alto = 150 * (1 - .8 * desce)
    base = Y(170 + dy)
    pts = [(X(-290 + 580 * i / 30), base - alto * s * math.sin(math.pi * i / 30)) for i in range(31)]
    d.line(pts, fill=O, width=int(30 * s))
    d.line(pts, fill=DIAF, width=int(18 * s))
    return (X(0), base - alto * s), (X(0), Y(270 + dy * .6))


def c_pistao(d, img, t, T):
    selo(d)
    desce = resp(T + 1.5, 3.2) if t > .6 else 0.0
    (dx, dy), (ox, oy) = corte(d, 540, 900, .95, desce)
    k1 = pop(min(1, max(0, t - .2) / .4))
    if k1 > .05: rotulo(d, 540, 520, "NÃO É AR NA BARRIGA!", int(54 * k1) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 1.6) / .4))
    if k2 > .05:
        seta(d, 880, 700, dx + 190, dy + 40, AMARELO, 12)
        rotulo(d, 860, 650, "DIAFRAGMA", int(48 * k2) + 1, AMARELO)
    k3 = pop(min(1, max(0, t - 3.0) / .4))
    if k3 > .05: rotulo(d, 540, 1250, "PISTÃO EMBAIXO DO PULMÃO!", int(48 * k3) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ESTUFOU?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: uma mão na barriga, outra no peito, e puxa o ar devagar pelo nariz."),
    dict(tipo="fato", titulo="SUBIU QUAL?", desenho=c_contagem, fundo=((255, 240, 210), (240, 170, 90)),
         fala="Três, dois, um... puxa devagar! A barriga estufou? Mas o ar nem foi pra barriga!"),
    dict(tipo="fato", titulo="O PISTÃO", desenho=c_pistao, fundo=((255, 220, 230), (190, 70, 110)),
         fala="Quem empurra é o diafragma, um músculo em forma de cúpula embaixo do pulmão. Ele desce, e o ar entra. Um pistão no peito!"),
    dict(tipo="cta", titulo="ESTUFOU?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não estufou? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "diafragma.mp4"))
