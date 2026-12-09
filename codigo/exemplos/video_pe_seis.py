"""Faz o teste: gira o pé direito em círculo no sentido do relógio e desenha um 6 no ar com a mão direita — o pé
troca de sentido sozinho (CIÊNCIA BIZARRA #29). Formato v3 + ESTRATÉGIA DA SEMANA 07/12: avulso "FAZ O TESTE"
(sentado, 5 s, sem risco), instrução no 1º segundo, 15–20 s, opinião da MAIA, final em loop.
Fatos (Baldissera, Cavallari & Civaschi, "Preferential coupling between voluntary movements of ipsilateral limbs",
Neuroscience Letters 34:95–100, 1982; Baldissera et al., Experimental Brain Research 1991 "Coupling between the
rhythmic movements of ipsilateral hand and foot"; Frontiers in Human Neuroscience 2017 sobre acoplamento mão-pé):
quando mão e pé do MESMO lado se movem em ritmo, o sistema nervoso tende a acoplá-los no mesmo sentido
(isodirecional); mover em sentidos opostos é difícil e o movimento costuma "escorregar" para o mesmo sentido.
Desenhar um 6 é um giro no sentido anti-horário, por isso o pé que girava no sentido do relógio vira junto."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #29"
CORAL1 = (235, 120, 95); CORAL2 = (62, 18, 22)
PELE = (240, 195, 160); PELE2 = (205, 150, 115)
TENIS = (60, 110, 220); SOLA = (245, 245, 245); CALCA = (50, 60, 90)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def pe(d, cx, cy, s, T, sentido=1, vel=2.5):
    """Perna (canela) + tênis de perfil; a ponta do pé descreve um círculo (sentido 1 = relógio)."""
    a = sentido * T * vel
    ox, oy = cx + 40 * s * math.cos(a), cy + 30 * s * math.sin(a)
    # canela vindo de cima
    d.polygon([(cx - 60 * s, cy - 380 * s), (cx + 50 * s, cy - 380 * s), (ox + 50 * s, oy - 40 * s), (ox - 60 * s, oy - 40 * s)],
              fill=CALCA, outline=O)
    # tênis
    d.rounded_rectangle([ox - 80 * s, oy - 60 * s, ox + 170 * s, oy + 40 * s], radius=int(45 * s), fill=TENIS, outline=O, width=max(3, int(7 * s)))
    d.rounded_rectangle([ox - 85 * s, oy + 25 * s, ox + 175 * s, oy + 55 * s], radius=int(15 * s), fill=SOLA, outline=O, width=max(3, int(5 * s)))
    for k in range(3):
        d.line([(ox + 20 * s + k * 30 * s, oy - 45 * s), (ox + 40 * s + k * 30 * s, oy - 20 * s)], fill=SOLA, width=max(2, int(6 * s)))
    return ox, oy


def seta_circulo(d, cx, cy, r, T, sentido=1, cor=AMARELO):
    ini = (T * 120 * sentido) % 360
    d.arc([cx - r, cy - r * 0.6, cx + r, cy + r * 0.6], ini, ini + 280, fill=cor, width=12)
    fim = math.radians(ini + (280 if sentido > 0 else 0))
    px, py = cx + r * math.cos(fim), cy + r * 0.6 * math.sin(fim)
    tg = sentido
    dx, dy = -math.sin(fim) * tg, math.cos(fim) * 0.6 * tg
    n = math.hypot(dx, dy) or 1
    dx, dy = dx / n, dy / n
    d.polygon([(px + dx * 34, py + dy * 34), (px - dy * 22, py + dx * 22), (px + dy * 22, py - dx * 22)], fill=cor, outline=O)


def pontos_seis(cx, cy, esc=1.0):
    pts = []
    for i in range(21):  # traço de cima descendo pela esquerda
        u = i / 20
        x = cx + (55 - 130 * u + 15 * u * u) * esc
        y = cy + (-170 + 210 * u) * esc
        pts.append((x, y))
    for i in range(41):  # laço de baixo
        a = math.radians(180 - 360 * i / 40)
        pts.append((cx + (0 + 62 * math.cos(a) - 0) * esc + (-60 + 60) * esc, cy + (100 + 62 * math.sin(a) - 40 + 0) * esc))
    return pts


def mao(d, x, y, s=1.0):
    """Mão fechada com o indicador apontando pra cima (ponta em x, y)."""
    d.rounded_rectangle([x - 20 * s, y - 6 * s, x + 20 * s, y + 110 * s], radius=int(20 * s), fill=PELE, outline=O, width=max(3, int(6 * s)))
    d.rounded_rectangle([x - 60 * s, y + 80 * s, x + 50 * s, y + 220 * s], radius=int(40 * s), fill=PELE, outline=O, width=max(3, int(7 * s)))
    for k in range(3):
        d.arc([x - 50 * s + k * 30 * s, y + 100 * s, x - 22 * s + k * 30 * s, y + 140 * s], 0, 180, fill=PELE2, width=max(2, int(4 * s)))
    d.rectangle([x - 45 * s, y + 215 * s, x + 35 * s, y + 330 * s], fill=CALCA, outline=O, width=max(3, int(6 * s)))


def seis_desenhando(d, cx, cy, T, esc=1.0, cor=(255, 255, 255)):
    pts = pontos_seis(cx, cy, esc)
    d.line(pts, fill=(150, 90, 90), width=14)
    f = 0.15 + (T * 0.45) % 1.05
    n = max(2, int(len(pts) * min(1, f)))
    d.line(pts[:n], fill=O, width=22)
    d.line(pts[:n], fill=cor, width=12)
    return pts[n - 1]


def g_teste(d, img, t, T, label=True, pe_vira=False):
    etiqueta(d)
    # mão desenhando o 6 (esquerda)
    px, py = seis_desenhando(d, 300, 840, T, esc=1.3)
    mao(d, px, py, 0.8)
    # pé girando (direita)
    sentido = 1
    if pe_vira and (T * 0.45) % 1.2 > 0.25:
        sentido = -1
    pe(d, 760, 1020, 1.0, T, sentido=sentido)
    seta_circulo(d, 820, 1100, 150, T, sentido=sentido, cor=(140, 240, 140) if sentido > 0 else (255, 110, 110))
    if label:
        k = pop(min(1, max(0, t - 0.2) / 0.4))
        if k > 0.05:
            rotulo(d, 760, 600, "PÉ DIREITO GIRANDO", int(40 * k) + 1, (140, 240, 140))
            rotulo(d, 300, 560, "MÃO DIREITA: UM 6", int(40 * k) + 1, (255, 255, 255))
            rotulo(d, 540, 1235, "AO MESMO TEMPO!", int(58 * k) + 1, AMARELO)


def c_virou(d, img, t, T):
    selo(d)
    sentido = 1 if t < 0.9 else -1
    pe(d, 540, 1000, 1.2, T, sentido=sentido)
    seta_circulo(d, 610, 1090, 210, T, sentido=sentido, cor=(140, 240, 140) if sentido > 0 else (255, 110, 110))
    if t > 0.9:
        k = pop(min(1, (t - 0.9) / 0.4))
        rotulo(d, 540, 1235, "O PÉ VIROU SOZINHO!", int(56 * k) + 1, AMARELO)


def c_motivo(d, img, t, T):
    selo(d)
    # cérebro com ligação para mão e pé do mesmo lado
    bx, by = 540, 640
    d.ellipse([bx - 170, by - 110, bx + 170, by + 110], fill=(245, 160, 190), outline=O, width=7)
    for k in range(5):
        d.arc([bx - 150 + k * 60, by - 70, bx - 90 + k * 60, by + 10], 180, 360, fill=(200, 100, 140), width=6)
    d.line([(bx, by - 105), (bx, by + 105)], fill=(200, 100, 140), width=6)
    mao(d, 240, 840, 0.7)
    pe(d, 800, 1120, 0.7, T, sentido=-1)
    pulso = (T * 1.5) % 1
    for (x1, y1) in ((260, 860), (830, 1000)):
        d.line([(bx, by + 60), (x1, y1)], fill=AMARELO, width=10)
        qx, qy = bx + (x1 - bx) * pulso, by + 60 + (y1 - by - 60) * pulso
        d.ellipse([qx - 16, qy - 16, qx + 16, qy + 16], fill=(255, 255, 255), outline=O, width=4)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1235, "MESMO LADO = MESMO SENTIDO", int(46 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False, pe_vira=True)


CENAS = [
    dict(tipo="gancho", titulo="PÉ REBELDE", titulo_y=400, desenho=g_teste, fundo=(CORAL1, CORAL2),
         fala="Faz isso agora: gira o pé direito em círculo e desenha um seis no ar com a mão direita!"),
    dict(tipo="fato", titulo="VIROU!", desenho=c_virou, fundo=((70, 150, 200), (10, 30, 60)),
         fala="O pé troca de sentido sozinho e segue a mão!"),
    dict(tipo="fato", titulo="O MOTIVO", desenho=c_motivo, fundo=((120, 90, 180), (24, 14, 50)),
         fala="Mão e pé do mesmo lado querem girar juntos. Pé desobediente!"),
    dict(tipo="cta", titulo="PÉ REBELDE", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(CORAL1, CORAL2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Duvida? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "pe_seis.mp4"))
