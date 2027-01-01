"""Faz o teste: sentado, puxa o DEDÃO do pé pra cima — o ARCO do pé sobe sozinho (CIÊNCIA BIZARRA #92).
Teste de PÉ, sozinho e sem objeto (só a mão), sentado, de leve, contagem 3-2-1.
Fatos: mecanismo de molinete/guincho ("windlass", Hicks, Journal of Anatomy 1954): a fáscia (aponeurose) plantar é uma
faixa fibrosa que vai do calcanhar até a base dos dedos; levantar o dedão estica essa faixa, que aproxima o calcanhar
da frente do pé e levanta o arco. Sichting & Ebrecht, PLoS ONE 2021 (25 pessoas): levantar o dedão subiu o arco
~6,6 mm em média sentado e ~5,6 mm em pé (PMC8031382). O vídeo não fala de dor nem de fascite."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #92"
F1 = (120, 70, 200); F2 = (35, 15, 80)
PELE = (245, 200, 160); PELE2 = (210, 155, 115); CALCA = (50, 90, 170); CALCA2 = (30, 60, 130)
FASCIA = (255, 240, 120); CHAO = (210, 160, 110); OSSO = (250, 245, 225)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def puxa_fase(T, per=2.6):
    """0..1..0: o dedão sobe e desce uma vez a cada 'per' segundos."""
    u = (T % per) / per
    return math.sin(min(1, u / .6) * math.pi) if u < .6 else 0.0


def pe(d, cx, cy, s, T, puxa=0.0, mao=True, fascia=False, ossos=False):
    """Pé direito visto pelo lado de dentro (calcanhar à esquerda, dedos à direita), apoiado no chão em y = cy.
    puxa (0..1) levanta o dedão e o arco sobe. Devolve (x, y) do ponto mais alto do arco e (x, y) da ponta do dedão."""
    w = max(4, int(7 * s))
    X = lambda x: cx + x * s
    Y = lambda y: cy + y * s
    arco = 38 + 40 * puxa
    # perna (calça) subindo do tornozelo
    d.polygon([(X(-210), Y(-170)), (X(-250), Y(-460)), (X(-40), Y(-460)), (X(-70), Y(-170))], fill=CALCA, outline=O)
    d.line([(X(-210), Y(-170)), (X(-250), Y(-460))], fill=O, width=w)
    d.line([(X(-70), Y(-170)), (X(-40), Y(-460))], fill=O, width=w)
    d.rectangle([X(-220), Y(-200), X(-60), Y(-160)], fill=CALCA2, outline=O, width=w)
    # contorno do pé
    jx, jy = X(230), Y(-30)                                # junta do dedão
    top = [(X(-200), Y(-160)), (X(-70), Y(-150)), (X(60), Y(-95)), (jx, Y(-55))]
    sola = []
    for i in range(21):
        u = i / 20
        x = -230 + u * 460
        y = -arco * math.sin(math.pi * min(1, max(0, (u - .12) / .76)))
        sola.append((X(x), Y(y)))
    pts = [(X(-230), Y(-60))] + top + [(jx, jy)] + list(reversed(sola))
    d.polygon(pts, fill=PELE, outline=O)
    d.line(pts + [pts[0]], fill=O, width=w)
    el(d, X(-175), Y(-25), 60 * s, 40 * s, PELE, 0)        # calcanhar arredondado
    d.arc([X(-235), Y(-85), X(-115), Y(5)], 90, 250, fill=O, width=w)
    # dedão (gira na junta)
    ang = math.radians(-8 - 50 * puxa)
    L = 110 * s
    tx, ty = jx + math.cos(ang) * L, jy + math.sin(ang) * L
    d.line([(jx, jy - 10 * s), (tx, ty - 10 * s)], fill=O, width=int(64 * s))
    d.line([(jx, jy - 10 * s), (tx, ty - 10 * s)], fill=PELE, width=int(50 * s))
    el(d, tx, ty - 10 * s, 30 * s, 28 * s, PELE, w)
    el(d, tx + 4 * s, ty - 28 * s, 14 * s, 9 * s, (255, 235, 225), max(2, w - 4))   # unha
    if ossos:
        for (x0, y0, x1, y1) in ((-190, -80, -60, -110), (-40, -105, 90, -80), (110, -70, 220, -45)):
            d.line([(X(x0), Y(y0 - arco * .3)), (X(x1), Y(y1 - arco * .3))], fill=OSSO, width=int(22 * s))
    if fascia:
        fx = [(X(-185), Y(-15))] + [p for p in sola[3:18]] + [(jx, jy + 5 * s)]
        fx = [(x, y - 14 * s) for (x, y) in fx]
        d.line(fx, fill=O, width=int(22 * s), joint="curve")
        d.line(fx, fill=FASCIA, width=int(12 * s), joint="curve")
        # "carretel" na junta
        el(d, jx, jy - 5 * s, 26 * s, 26 * s, FASCIA, w)
        for k in range(3):
            a = T * 3 * puxa + k * 2.1
            d.line([(jx, jy - 5 * s), (jx + math.cos(a) * 24 * s, jy - 5 * s + math.sin(a) * 24 * s)], fill=O, width=max(2, w - 3))
    if mao:
        # mão pegando a ponta do dedão, vindo de cima
        hx, hy = tx + 10 * s, ty - 50 * s
        d.line([(hx + 160 * s, hy - 330 * s), (hx + 30 * s, hy - 40 * s)], fill=O, width=int(70 * s))
        d.line([(hx + 160 * s, hy - 330 * s), (hx + 30 * s, hy - 40 * s)], fill=PELE2, width=int(54 * s))
        d.rounded_rectangle([hx - 45 * s, hy - 60 * s, hx + 70 * s, hy + 20 * s], radius=int(30 * s), fill=PELE2, outline=O, width=w)
        for i in range(3):
            d.rounded_rectangle([hx - 60 * s + i * 30 * s, hy + 5 * s, hx - 38 * s + i * 30 * s, hy + 45 * s],
                                radius=int(10 * s), fill=PELE2, outline=O, width=max(3, w - 2))
    mx = sola[10]
    return mx, (tx, ty)


def chao(d, y):
    d.rectangle([0, y, 1080, 1400], fill=CHAO)
    d.line([(0, y), (1080, y)], fill=O, width=7)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    chao(d, 1020)
    p = puxa_fase(T) if label else 0.0
    (ax, ay), (tx, ty) = pe(d, 500, 1020, 1.1, T, puxa=p)
    if label:
        k = pop(min(1, max(0, t - .3) / .5))
        if k > .05:
            seta(d, 880, 640, tx + 10, ty - 60, AMARELO, 12)
            rotulo(d, 830, 590, "PUXA O DEDÃO!", int(48 * k) + 1, AMARELO)
        k = pop(min(1, max(0, t - 1.2) / .5))
        if k > .05:
            seta(d, 300, 1130, ax, ay + 10, AMARELO, 12)
            rotulo(d, 300, 1175, "OLHA O ARCO", int(46 * k) + 1, (255, 255, 255))


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    chao(d, 1020)
    p = ease(min(1, u / 1.0))
    (ax, ay), (tx, ty) = pe(d, 500, 1020, 1.1, T, puxa=p)
    k = pop(min(1, max(0, u - .6) / .4))
    if k > .05:
        seta(d, ax, 1015 + 0, ax, ay + 15, AMARELO, 12)
        rotulo(d, 540, 560, "O ARCO SUBIU!", int(62 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, u - 1.8) / .4))
    if k > .05: rotulo(d, 540, 1170, "SOZINHO!", int(56 * k) + 1, AMARELO)


def c_guincho(d, img, t, T):
    selo(d)
    chao(d, 1020)
    p = puxa_fase(T, 2.8) if t > .8 else 0.0
    (ax, ay), (tx, ty) = pe(d, 520, 1020, 1.15, T, puxa=p, mao=False, fascia=True, ossos=True)
    k1 = pop(min(1, max(0, t - .2) / .4))
    if k1 > .05: rotulo(d, 540, 520, "UMA CORDA NA SOLA", int(58 * k1) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 1.6) / .4))
    if k2 > .05:
        seta(d, 300, 1130, ax - 60, ay - 10, AMARELO, 12)
        rotulo(d, 330, 1180, "FÁSCIA PLANTAR", int(42 * k2) + 1, FASCIA)
    k3 = pop(min(1, max(0, t - 3.2) / .4))
    if k3 > .05:
        seta(d, 880, 700, tx - 60, ty + 40, AMARELO, 12)
        rotulo(d, 860, 650, "ENROLA AQUI", int(44 * k3) + 1, AMARELO)
    k4 = pop(min(1, max(0, t - 4.8) / .4))
    if k4 > .05: rotulo(d, 540, 760, "PÉ COM GUINCHO!", int(56 * k4) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ARCO SOBE!", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: sentado, puxa o dedão do pé pra cima, e olha o arco do pé."),
    dict(tipo="fato", titulo="SUBIU?", desenho=c_contagem, fundo=((220, 250, 230), (80, 180, 130)),
         fala="Três, dois, um... puxou? O arco subiu sozinho! O pé inteiro ficou mais curvo!"),
    dict(tipo="fato", titulo="O GUINCHO", desenho=c_guincho, fundo=((255, 235, 215), (230, 120, 80)),
         fala="Embaixo do pé tem uma corda, a fáscia plantar. O dedão enrola ela feito um guincho, e puxa o calcanhar. Pé com guincho!"),
    dict(tipo="cta", titulo="ARCO SOBE!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não subiu? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "arco_pe.mp4"))
