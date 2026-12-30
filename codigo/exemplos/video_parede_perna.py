"""Faz o teste: encosta o OMBRO e o pé do mesmo lado numa parede e tenta levantar a outra PERNA — não sobe
(CIÊNCIA BIZARRA #86). Teste de PERNA/OMBRO, sozinho, só com uma parede, contagem 3-2-1, devagar e sem risco.
Fatos: em pé, o centro de massa fica entre os dois pés; pra ficar num pé só é preciso inclinar o corpo e levar o
centro de massa pra cima do pé que fica no chão. Com o ombro e o pé encostados na parede, não dá pra inclinar pra esse
lado, então a outra perna não sobe (Science Buddies / Scientific American "Balancing Challenges"; University of Guelph,
Physics, "Centre of Mass Wall Tricks"; Univ. of Turku ScienceEd "The wall is in the way", 2023).
Parecido em física com a cadeira (16/12), mas outro teste e outra parte do corpo."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #86"
F1 = (40, 160, 150); F2 = (10, 60, 70)
PELE = (205, 140, 100); CAB = (40, 30, 30); CAMISA = (240, 90, 70); CALCA = (50, 70, 150); TENIS = (250, 250, 250)
TIJOLO = (200, 110, 80); TIJOLO2 = (160, 80, 60); PISO = (90, 60, 50); VERM = (235, 50, 50); VERDE = (60, 200, 90)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def membro(d, pts, larg, cor):
    d.line(pts, fill=O, width=int(larg + 12), joint="curve")
    for x, y in pts:
        r = (larg + 12) / 2; d.ellipse([x - r, y - r, x + r, y + r], fill=O)
    d.line(pts, fill=cor, width=int(larg), joint="curve")
    for x, y in pts:
        r = larg / 2; d.ellipse([x - r, y - r, x + r, y + r], fill=cor)


def parede(d, x, y0=600, y1=1290):
    d.rectangle([x, y0, 1100, y1], fill=TIJOLO, outline=O, width=8)
    for i, y in enumerate(range(y0, y1, 60)):
        d.line([(x, y), (1100, y)], fill=TIJOLO2, width=5)
        off = 45 if i % 2 else 0
        for xx in range(int(x) + off, 1100, 90):
            d.line([(xx, y), (xx, y + 60)], fill=TIJOLO2, width=5)


def chao(d, y=1240):
    d.rectangle([0, y, 1080, 1300], fill=PISO)
    d.line([(0, y), (1080, y)], fill=O, width=8)


def pessoa(d, cx, pe_y, s, T, sobe=0.0, inclina=0.0, esforco=0.0, cm=False, cm_alvo=0.0):
    """Pessoa de frente, lado DIREITO dela (esquerda da tela? não: direita da tela) encostado na parede.
    cx = centro do corpo; pe_y = altura do chão. sobe (0..1) tenta erguer a perna de fora (esquerda da tela);
    inclina (graus) tomba o corpo pra direita; cm mostra o centro do peso. Devolve (x, y) do centro do peso."""
    w = max(4, int(7 * s))
    a = math.radians(inclina)
    tremor = 4 * s * math.sin(T * 40) * esforco
    def P(x, y):  # gira em volta do pé da direita
        px, py = cx + 70 * s, pe_y
        dx, dy = cx + x * s - px, pe_y + y * s - py
        return (px + dx * math.cos(a) - dy * math.sin(a) + tremor, py + dx * math.sin(a) + dy * math.cos(a))
    # perna direita (encostada)
    membro(d, [P(45, -400), P(60, -200), P(70, -30)], 62 * s, CALCA)
    el(d, *P(85, -12), 48 * s, 24 * s, TENIS, w)
    # perna esquerda: tenta subir (joelho dobra pra cima um pouco, quase nada)
    lev = 22 * sobe
    membro(d, [P(-45, -400), P(-65 - 10 * sobe, -200 - lev), P(-70, -30 - lev)], 62 * s, CALCA)
    el(d, *P(-85, -12 - lev), 48 * s, 24 * s, TENIS, w)
    # tronco
    tronco = [P(-95, -660), P(95, -660), P(80, -390), P(-80, -390)]
    d.polygon(tronco, fill=CAMISA, outline=O)
    d.line(tronco + [tronco[0]], fill=O, width=w)
    # braços (o de fora abre um pouco no esforço)
    membro(d, [P(-95, -640), P(-140 - 40 * esforco, -500), P(-150 - 60 * esforco, -380)], 44 * s, PELE)
    membro(d, [P(95, -640), P(110, -500), P(112, -380)], 44 * s, PELE)
    # cabeça
    hx, hy = P(0, -760)
    el(d, hx, hy, 85 * s, 95 * s, PELE, w)
    d.chord([hx - 92 * s, hy - 105 * s, hx + 92 * s, hy + 40 * s], 180, 360, fill=CAB, outline=O, width=w)
    for k in (-1, 1):
        el(d, hx + k * 30 * s, hy + 5 * s, 9 * s, 12 * s, O, 0)
    if esforco > .3:
        d.line([(hx - 25 * s, hy + 50 * s), (hx + 25 * s, hy + 50 * s)], fill=O, width=w)
        for k in (-1, 1):
            d.line([(hx + k * 45 * s, hy - 25 * s), (hx + k * 18 * s, hy - 15 * s)], fill=O, width=w)
    else:
        d.arc([hx - 28 * s, hy + 25 * s, hx + 28 * s, hy + 60 * s], 20, 160, fill=O, width=w)
    cmx, cmy = P(0, -440)
    if cm:
        el(d, cmx, cmy, 26 * s, 26 * s, AMARELO, w)
        d.line([(cmx - 18 * s, cmy), (cmx + 18 * s, cmy)], fill=O, width=max(3, w - 2))
        d.line([(cmx, cmy - 18 * s), (cmx, cmy + 18 * s)], fill=O, width=max(3, w - 2))
    return cmx, cmy


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    parede(d, 628)
    chao(d)
    sobe = (.5 + .5 * math.sin(T * 3)) if label else 0.0
    pessoa(d, 540, 1240, .68, T, sobe=sobe, esforco=sobe)
    if label:
        k = pop(min(1, max(0, t - .4) / .5))
        if k > .05:
            seta(d, 230, 760, 380, 880, AMARELO, 12)
            rotulo(d, 240, 700, "LEVANTA ESSA!", int(46 * k) + 1, AMARELO)
        k = pop(min(1, max(0, t - 1.0) / .5))
        if k > .05: rotulo(d, 880, 560, "OMBRO E PÉ AQUI", int(40 * k) + 1, (255, 255, 255))


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    parede(d, 628)
    chao(d)
    tenta = .5 + .5 * math.sin(u * 5)
    pessoa(d, 540, 1240, .68, T, sobe=.25 * tenta, esforco=1.0)
    k = pop(min(1, max(0, u - .3) / .4))
    if k > .05: rotulo(d, 540, 560, "NÃO SOBE!", int(62 * k) + 1, (255, 255, 255))
    k = pop(min(1, max(0, u - 1.5) / .4))
    if k > .05:
        rotulo(d, 200, 900, "PRESO", int(54 * k) + 1, AMARELO)
        rotulo(d, 200, 965, "NO CHÃO?!", int(54 * k) + 1, AMARELO)


def c_peso(d, img, t, T):
    selo(d)
    k1 = pop(min(1, max(0, t - .2) / .4))
    if k1 > .05: rotulo(d, 540, 520, "O PESO TEM QUE IR PRO PÉ", int(46 * k1) + 1, (255, 255, 255))
    # esquerda: sem parede, inclina e consegue
    chao(d, 1240)
    inc = 9 * ease(min(1, max(0, t - .8) / 1.0))
    sob = ease(min(1, max(0, t - 1.6) / .8))
    cmx, cmy = pessoa(d, 230, 1240, .55, T, sobe=sob * 4, inclina=inc, cm=True)
    d.line([(cmx, cmy), (cmx, 1235)], fill=AMARELO, width=6)
    k2 = pop(min(1, max(0, t - 1.8) / .4))
    if k2 > .05: rotulo(d, 230, 640, "SEM PAREDE: INCLINA", int(36 * k2) + 1, VERDE)
    # direita: parede bloqueia
    parede(d, 868, 650, 1240)
    cmx2, cmy2 = pessoa(d, 790, 1240, .55, T, esforco=.8, cm=True)
    k3 = pop(min(1, max(0, t - 2.6) / .4))
    if k3 > .05:
        seta(d, cmx2, cmy2, cmx2 + 110, cmy2, VERM, 10)
        rotulo(d, 760, 640, "COM PAREDE: TRAVA", int(36 * k3) + 1, VERM)
    k4 = pop(min(1, max(0, t - 4.4) / .4))
    if k4 > .05: rotulo(d, 540, 1170, "PAREDE TRAIÇOEIRA!", int(56 * k4) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="NA PAREDE!", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: encosta o ombro e o pé numa parede. Agora levanta a outra perna!"),
    dict(tipo="fato", titulo="SUBIU?", desenho=c_contagem, fundo=((255, 225, 200), (220, 110, 60)),
         fala="Três, dois, um... não subiu, né? Parece que o pé grudou no chão!"),
    dict(tipo="fato", titulo="O PESO", desenho=c_peso, fundo=((200, 220, 255), (60, 80, 190)),
         fala="Pra ficar num pé só, você joga o peso do corpo pra cima do outro pé. E a parede bloqueia justo esse lado! Parede traiçoeira!"),
    dict(tipo="cta", titulo="NA PAREDE!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Levantou? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "parede_perna.mp4"))
