"""Faz o teste: tapa os ouvidos e fala — a voz fica mais alta e mais grossa (CIÊNCIA BIZARRA #26).
Formato v3 + ESTRATÉGIA DA SEMANA 07/12: avulso "FAZ O TESTE", instrução no 1º segundo, 15–20 s, opinião da MAIA,
final em loop.
Fatos (Scientific American, "Why does my voice sound so different when it is recorded and played back?";
Popular Science "Why your voice sounds weird on recordings"; ÉTS Montréal sobre o "efeito de oclusão"): a gente
ouve a própria voz por dois caminhos — pelo ar e pela vibração dos ossos da cabeça (condução óssea), que reforça os
sons graves. Tapando os ouvidos, o som do ar quase some e o da condução óssea fica preso no canal do ouvido (efeito
de oclusão): a voz parece mais alta e mais grossa. A gravação só tem o som que viaja pelo ar — é a voz que os outros
ouvem — por isso ela parece mais fina e estranha pra gente. Curiosidade, sem conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #26"
TEAL1 = (30, 130, 140); TEAL2 = (6, 30, 36)
PELE = (225, 170, 130); PELE2 = (190, 130, 95); CABELO = (50, 35, 30)
OSSO = (250, 245, 225)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def ondas(d, cx, cy, T, n=3, raio=60, cor=(255, 255, 255), a0=-40, a1=40, passo=45):
    for k in range(n):
        r = raio + ((T * 120 + k * passo) % (n * passo))
        d.arc([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=cor, width=8)


def pessoa_tapando(d, cx, cy, s, T):
    """Rosto de frente com as duas mãos tapando os ouvidos, boca falando."""
    # pescoço e ombros
    d.rounded_rectangle([cx - 260 * s, cy + 250 * s, cx + 260 * s, cy + 460 * s], radius=int(110 * s), fill=(80, 110, 200), outline=O, width=8)
    d.rectangle([cx - 60 * s, cy + 170 * s, cx + 60 * s, cy + 270 * s], fill=PELE, outline=O, width=6)
    # cabeça
    d.ellipse([cx - 190 * s, cy - 230 * s, cx + 190 * s, cy + 230 * s], fill=PELE, outline=O, width=8)
    d.chord([cx - 200 * s, cy - 250 * s, cx + 200 * s, cy + 20 * s], 180, 360, fill=CABELO, outline=O)
    # olhos fechadinhos de concentração
    for k in (-1, 1):
        ex = cx + k * 70 * s
        d.arc([ex - 30 * s, cy + 10 * s, ex + 30 * s, cy + 50 * s], 200, 340, fill=O, width=8)
    # boca falando
    ab = 20 + 25 * abs(math.sin(T * 9))
    d.ellipse([cx - 50 * s, cy + 100 * s, cx + 50 * s, cy + (100 + ab) * s], fill=(120, 30, 50), outline=O, width=6)
    # mãos tapando os ouvidos
    for k in (-1, 1):
        hx = cx + k * 205 * s
        d.rounded_rectangle([hx - 60 * s, cy - 40 * s, hx + 60 * s, cy + 150 * s], radius=int(50 * s), fill=PELE2, outline=O, width=7)
        d.line([(hx, cy + 150 * s), (hx + k * 20 * s, cy + 300 * s)], fill=O, width=int(70 * s))
        d.line([(hx, cy + 150 * s), (hx + k * 20 * s, cy + 300 * s)], fill=PELE2, width=int(56 * s))
        for j in range(3):
            d.line([(hx - 40 * s, cy + (0 + j * 40) * s), (hx + 40 * s, cy + (0 + j * 40) * s)], fill=O, width=3)


def g_tapa(d, img, t, T, label=True):
    etiqueta(d)
    pessoa_tapando(d, 540, 800, 1.0, T)
    ondas(d, 540, 960, T, cor=(255, 255, 255), a0=50, a1=130)
    if label:
        k = pop(min(1, max(0, t - 0.2) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1235, "E FALA ALGUMA COISA", int(56 * k) + 1, AMARELO)


def c_ossos(d, img, t, T):
    selo(d)
    # cabeça de perfil com crânio desenhado por dentro
    cx, cy = 500, 840
    d.ellipse([cx - 260, cy - 280, cx + 240, cy + 230], fill=PELE, outline=O, width=8)
    d.polygon([(cx + 200, cy - 20), (cx + 300, cy + 60), (cx + 200, cy + 110)], fill=PELE, outline=O)
    d.ellipse([cx - 215, cy - 235, cx + 195, cy + 170], outline=OSSO, width=26)
    # orelha e ouvido interno
    ox, oy = cx - 70, cy + 10
    d.ellipse([ox - 50, oy - 70, ox + 50, oy + 70], fill=PELE2, outline=O, width=6)
    d.arc([ox - 20, oy - 20, ox + 30, oy + 30], 0, 300, fill=(255, 220, 90), width=10)
    # boca e caminho da vibração pelos ossos (pulsos amarelos andando pelo crânio)
    bx, by = cx + 210, cy + 120
    d.ellipse([bx - 25, by - 15, bx + 25, by + 15], fill=(120, 30, 50), outline=O, width=4)
    for k in range(6):
        u = ((T * 0.8) + k / 6) % 1
        a = math.radians(60 - 170 * u)
        x = cx - 10 + 205 * math.cos(a)
        y = cy - 30 + 202 * math.sin(a) * -1 * -1
        x = bx + (ox - bx) * u
        y = by - 160 * math.sin(math.pi * u) + (oy - by) * u
        r = 16
        d.ellipse([x - r, y - r, x + r, y + r], fill=AMARELO, outline=O, width=3)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 810, 620, "VIBRA NO OSSO", int(44 * k) + 1, (255, 255, 255))
        rotulo(d, 540, 1200, "MAIS ALTA E MAIS GROSSA", int(54 * k) + 1, AMARELO)


def c_gravacao(d, img, t, T):
    # celular tocando a gravação + pessoa fazendo careta
    px, py = 330, 830
    d.rounded_rectangle([px - 150, py - 280, px + 150, py + 280], radius=40, fill=(30, 30, 45), outline=O, width=8)
    d.rounded_rectangle([px - 125, py - 240, px + 125, py + 230], radius=20, fill=(220, 240, 250))
    for i in range(14):
        h = 20 + 80 * abs(math.sin(T * 7 + i * 0.9))
        x = px - 110 + i * 17
        d.line([(x, py - h / 2), (x, py + h / 2)], fill=(40, 150, 200), width=9)
    d.polygon([(px - 30, py + 120), (px - 30, py + 190), (px + 30, py + 155)], fill=(40, 150, 200))
    # rosto estranhando
    fx, fy = 780, 800
    d.ellipse([fx - 150, fy - 170, fx + 150, fy + 170], fill=PELE, outline=O, width=8)
    d.chord([fx - 160, fy - 185, fx + 160, fy + 20], 180, 360, fill=CABELO, outline=O)
    d.ellipse([fx - 75, fy + 5, fx - 35, fy + 45], fill=O)
    d.ellipse([fx + 35, fy + 5, fx + 75, fy + 45], fill=O)
    d.line([(fx - 50, fy + 110), (fx - 15, fy + 95), (fx + 15, fy + 115), (fx + 50, fy + 100)], fill=O, width=8)
    rotulo(d, fx + 110, fy - 210, "?!", 80, AMARELO)
    ondas(d, px + 160, py - 60, T, cor=(255, 255, 255), a0=-50, a1=50)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 1160, "GRAVAÇÃO = A VOZ QUE", int(50 * k) + 1, AMARELO)
        rotulo(d, 540, 1225, "OS OUTROS OUVEM", int(50 * k) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_tapa(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="TAPA E FALA", titulo_y=400, desenho=g_tapa, fundo=(TEAL1, TEAL2),
         fala="Faz isso agora: tapa os ouvidos e fala alguma coisa!"),
    dict(tipo="fato", titulo="PELO OSSO", desenho=c_ossos, fundo=((120, 70, 140), (26, 12, 34)),
         fala="Sua voz fica mais alta e grossa: ela vibra pelos ossos até o ouvido."),
    dict(tipo="fato", titulo="A GRAVAÇÃO", desenho=c_gravacao, fundo=((170, 110, 40), (40, 24, 6)),
         fala="Sua voz gravada soa estranha porque é a que os outros ouvem. Você nunca se ouviu!"),
    dict(tipo="cta", titulo="TAPA E FALA", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(TEAL1, TEAL2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não acredita? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "voz_ossos.mp4"))
