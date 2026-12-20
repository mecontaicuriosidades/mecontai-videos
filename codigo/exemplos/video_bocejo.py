"""Faz o teste: tenta NÃO bocejar olhando uma boca bocejando (CIÊNCIA BIZARRA #56). Teste de BOCA/ROSTO, contagem 3-2-1, sem risco.
Fatos: estima-se que 40 a 60% das pessoas "pegam" bocejo só de ver, ouvir, ler ou pensar em bocejo, e o motivo do contágio ainda
não é conhecido (Eric Chudler, University of Washington, "Neuroscience for Kids — Contagious Yawning"); num experimento da equipe
de Platek, universitários bocejaram em 41,5% das vezes vendo vídeos de bocejo x 9% vendo outros vídeos; Robert Provine estudou o
bocejo contagioso desde os anos 1980."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
from video_braco_sobe import membro

SERIE = "CIÊNCIA BIZARRA #56"
T1 = (150, 110, 240); T2 = (40, 20, 100)
PELES = [(240, 195, 160), (190, 130, 90), (120, 80, 55)]
CABS = [(230, 170, 60), (40, 30, 30), (20, 20, 20)]


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def rosto(d, cx, cy, s, T, boc=0.0, i=0):
    """Rosto de frente; boc 0..1 = bocejo (boca abre, olhos espremem)."""
    w = max(5, int(8 * s)); pele = PELES[i % 3]; cab = CABS[i % 3]
    el(d, cx, cy - 20 * s, 150 * s, 150 * s, cab, w)
    for sx in (-1, 1): el(d, cx + sx * 140 * s, cy + 10 * s, 26 * s, 38 * s, pele, w)
    el(d, cx, cy + 14 * s, 132 * s, 146 * s, pele, w)
    d.chord([cx - 136 * s, cy - 150 * s, cx + 136 * s, cy - 20 * s], 180, 360, fill=cab)
    for sx in (-1, 1):
        ex, ey = cx + sx * 50 * s, cy - 6 * s - 10 * s * boc
        if boc > .35:  # olhos espremidos
            d.line([(ex - 26 * s, ey - 8 * s), (ex, ey + 4 * s), (ex + 26 * s, ey - 8 * s)], fill=O, width=w, joint="curve")
            if boc > .7: el(d, ex + sx * 30 * s, ey + 22 * s, 8 * s, 11 * s, (150, 220, 255), 3)
        elif T % 3.2 < .12: d.line([(ex - 22 * s, ey), (ex + 22 * s, ey)], fill=O, width=w)
        else:
            el(d, ex, ey, 24 * s, 28 * s, (255, 255, 255), max(3, w - 3)); el(d, ex + 4 * s, ey + 5 * s, 11 * s, 13 * s, O, 0)
        d.line([(ex - 28 * s, ey - 44 * s - 10 * s * boc), (ex + 24 * s, ey - 50 * s + sx * 6 * s * boc)], fill=O, width=w)
    my = cy + 82 * s + 12 * s * boc
    if boc < .08:
        d.arc([cx - 34 * s, my - 22 * s, cx + 34 * s, my + 14 * s], 15, 165, fill=O, width=w)
    else:
        rx, ry = (26 + 26 * boc) * s, (12 + 62 * boc) * s
        el(d, cx, my, rx, ry, (110, 20, 40), w)
        el(d, cx, my + ry * .55, rx * .6, ry * .35, (240, 110, 130), 0)
    d.arc([cx - 14 * s, cy + 22 * s, cx + 14 * s, cy + 48 * s], 20, 160, fill=O, width=max(3, w - 3))


def bocejo_ciclo(t, periodo=3.0, fase=0.0):
    u = ((t + fase) % periodo) / periodo
    return math.sin(min(1, u / .7) * math.pi) ** .7 if u < .7 else 0.0


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    boc = bocejo_ciclo(T, 2.6) if label else bocejo_ciclo(T, 3.4)
    rosto(d, 540, 900, 1.45, T, boc=boc)
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1238, "NÃO PODE BOCEJAR!", int(60 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    rosto(d, 540, 880, 1.3, T, boc=min(1, u / .5) if u < 2.2 else max(0, 1 - (u - 2.2) / .5), i=1)
    k = pop(min(1, u / .35))
    if k > .05:
        rotulo(d, 220, 640, "AAAH...", int(64 * k) + 1, (255, 220, 255))
    k = pop(min(1, max(0, u - .9) / .4))
    if k > .05: rotulo(d, 540, 1238, "CONTÁGIO SEM VÍRUS!", int(58 * k) + 1, AMARELO)


def icone(d, x, y, tipo):
    if tipo == 0:  # olho
        el(d, x, y, 60, 34, (255, 255, 255), 7); el(d, x, y, 22, 22, (70, 140, 220), 0); el(d, x, y, 10, 10, O, 0)
    elif tipo == 1:  # orelha
        d.arc([x - 40, y - 56, x + 44, y + 56], 270, 110, fill=O, width=30); d.arc([x - 40, y - 56, x + 44, y + 56], 270, 110, fill=(240, 190, 150), width=18)
        d.arc([x - 10, y - 26, x + 24, y + 22], 270, 90, fill=O, width=8)
    else:  # livro
        d.polygon([(x, y - 30), (x - 70, y - 50), (x - 70, y + 40), (x, y + 60)], fill=(255, 255, 255), outline=O)
        d.polygon([(x, y - 30), (x + 70, y - 50), (x + 70, y + 40), (x, y + 60)], fill=(255, 255, 255), outline=O)
        d.line([(x - 70, y - 50), (x, y - 30), (x + 70, y - 50), (x + 70, y + 40), (x, y + 60), (x - 70, y + 40), (x - 70, y - 50)], fill=O, width=7)
        for k in range(3): d.line([(x - 56, y - 26 + k * 22), (x - 14, y - 14 + k * 22)], fill=(150, 150, 170), width=5); d.line([(x + 14, y - 14 + k * 22), (x + 56, y - 26 + k * 22)], fill=(150, 150, 170), width=5)


def c_corrente(d, img, t, T):
    selo(d)
    for j, x in enumerate((200, 540, 880)):  # corrente de bocejos, um depois do outro
        rosto(d, x, 700, .62, T, boc=bocejo_ciclo(t, 3.6, -j * .9) if t > j * .9 else 0, i=j)
    for j in range(2):
        seta(d, 300 + j * 340, 610, 440 + j * 340, 610, (255, 255, 255), 10)
    k = pop(min(1, max(0, t - .4) / .4))
    if k > .05: rotulo(d, 540, 905, "QUASE METADE PEGA!", int(54 * k) + 1, AMARELO)
    for j, (x, nome) in enumerate(((220, "VER"), (540, "OUVIR"), (860, "LER"))):
        k = pop(min(1, max(0, t - 1.4 - j * .35) / .35))
        if k > .05:
            icone(d, x, 1040, j); rotulo(d, x, 1140, nome, int(48 * k) + 1)
    k = pop(min(1, max(0, t - 3.6) / .4))
    if k > .05: rotulo(d, 540, 1238, "E NINGUÉM SABE POR QUÊ!", int(52 * k) + 1, (255, 220, 255))


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="BOCEJOU?", titulo_y=400, desenho=g_teste, fundo=(T1, T2),
         fala="Tenta NÃO bocejar olhando essa boca! Não vale virar o rosto!"),
    dict(tipo="fato", titulo="SEGURA...", desenho=c_contagem, fundo=((255, 150, 190), (150, 40, 100)),
         fala="Três, dois, um... deu vontade, né? Contágio sem vírus!"),
    dict(tipo="fato", titulo="PEGA!", desenho=c_corrente, fundo=((90, 200, 150), (20, 80, 70)),
         fala="Quase metade das pessoas pega bocejo só de ver, ouvir ou ler sobre ele. E ninguém sabe direito por quê!"),
    dict(tipo="cta", titulo="BOCEJOU?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(T1, T2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não bocejou? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "bocejo.mp4"))
