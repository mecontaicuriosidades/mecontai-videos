"""Seu olho NÃO consegue andar devagar sozinho: passando o olhar devagar pela parede, ele vai aos pulinhos; seguindo a
ponta do próprio dedo, fica lisinho (CIÊNCIA BIZARRA #65). Gancho "IMPOSSÍVEL" da estratégia de 21/12, sozinho e sem
objeto, contagem 3-2-1, sem risco.
Fatos: o movimento suave dos olhos (perseguição suave) precisa de um alvo se mexendo; sem ele, a tentativa vira uma
sequência de saltos (sacadas) — "performing smooth pursuit without a moving visual stimulus is difficult"; seguir o
próprio dedo funciona, até no escuro (Wikipedia "Smooth pursuit"; Purves et al., Neuroscience, "Types of Eye Movements and
Their Functions", NCBI NBK10991; McGill Physiology Virtual Lab, EOG sem alvo). O vídeo diz "quase sempre", não "nunca"."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #65"
F1 = (90, 200, 130); F2 = (20, 90, 60)
PELE = (195, 140, 100); CAB = (30, 22, 20); IRIS = (90, 60, 35)
PAREDE = (250, 235, 205); QUADRO = (120, 180, 255); PULO = (255, 110, 110); LISO = (120, 255, 170)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def olho(d, cx, cy, r, olhar):
    """Olho grande; olhar -1..1 = posição horizontal da íris."""
    el(d, cx, cy, r, r * .7, (255, 255, 255), 8)
    ix = cx + olhar * r * .55
    el(d, ix, cy, r * .38, r * .38, IRIS, 0)
    el(d, ix, cy, r * .18, r * .18, O, 0)
    el(d, ix - r * .12, cy - r * .12, r * .07, r * .07, (255, 255, 255), 0)


def salto(T, n=4, periodo=2.4):
    """Posição -1..1 que anda em degraus (sacadas), indo e voltando."""
    u = (T % periodo) / periodo
    tri = 1 - abs(2 * u - 1)  # 0..1..0
    passo = round(tri * n) / n
    return -1 + 2 * passo


def liso(T, periodo=2.4):
    u = (T % periodo) / periodo
    return -1 + 2 * (1 - abs(2 * u - 1))


def rosto(d, cx, cy, s, T, olhar):
    w = max(5, int(8 * s))
    el(d, cx, cy, 200 * s, 230 * s, PELE, w)
    d.chord([cx - 205 * s, cy - 235 * s, cx + 205 * s, cy - 30 * s], 180, 360, fill=CAB, outline=O, width=w)
    for sx in (-1, 1): olho(d, cx + sx * 80 * s, cy + 10 * s, 58 * s, olhar)
    d.arc([cx - 20 * s, cy + 50 * s, cx + 20 * s, cy + 100 * s], 300, 60, fill=O, width=w)
    d.arc([cx - 50 * s, cy + 110 * s, cx + 50 * s, cy + 160 * s], 20, 160, fill=O, width=w)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    rosto(d, 540, 860, 1.35, T, salto(T))
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: rotulo(d, 540, 1238, "OLHA DEVAGAR PRO LADO!", int(54 * k) + 1, AMARELO)


def trilha(d, y, T, modo):
    """Parede com quadros e o caminho do olhar: degraus (pulinhos) ou linha lisa."""
    d.rounded_rectangle([70, y - 150, 1010, y + 150], radius=30, fill=PAREDE, outline=O, width=7)
    for x in (230, 540, 850):
        d.rectangle([x - 70, y - 100, x + 70, y - 10], fill=QUADRO, outline=O, width=6)
    if modo == "pulo":
        pos = salto(T, n=5)
        for j in range(6):
            x = 140 + j * 160
            el(d, x, y + 70, 16, 16, PULO, 4)
            if j < 5: d.arc([x + 10, y + 20, x + 150, y + 110], 200, 340, fill=PULO, width=6)
        el(d, 540 + pos * 400, y + 70, 30, 30, PULO, 6)
    else:
        pos = liso(T)
        d.line([(140, y + 70), (940, y + 70)], fill=LISO, width=10)
        el(d, 540 + pos * 400, y + 70, 30, 30, LISO, 6)
        # o dedo guiando
        fx = 540 + pos * 400
        d.rounded_rectangle([fx - 24, y + 110, fx + 24, y + 168], radius=22, fill=PELE, outline=O, width=6)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    trilha(d, 670, T, "pulo")
    rotulo(d, 540, 852, "SOZINHO: AOS PULINHOS", 48, PULO)
    if u > 1.1:
        trilha(d, 1030, T, "liso")
        rotulo(d, 540, 1238, "COM O DEDO: LISINHO!", 52, LISO)


def c_nome(d, img, t, T):
    selo(d)
    olho(d, 300, 780, 170, salto(T, n=3, periodo=1.8))
    olho(d, 780, 780, 170, liso(T, periodo=1.8))
    k = pop(min(1, max(0, t - .3) / .4))
    if k > .05:
        rotulo(d, 300, 960, "SACADAS", int(50 * k) + 1, PULO)
        rotulo(d, 300, 1020, "(SALTOS)", int(40 * k) + 1, (255, 220, 220))
    k = pop(min(1, max(0, t - 1.4) / .4))
    if k > .05:
        rotulo(d, 780, 960, "PERSEGUIÇÃO", int(50 * k) + 1, LISO)
        rotulo(d, 780, 1020, "(PRECISA DE ALVO)", int(36 * k) + 1, (220, 255, 230))
    k = pop(min(1, max(0, t - 2.6) / .4))
    if k > .05: rotulo(d, 540, 1238, "OLHO SALTITANTE!", int(58 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="PULINHOS?", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Seu olho quase NÃO consegue andar devagar sozinho! Tenta, olhando a parede."),
    dict(tipo="fato", titulo="PULOU?", desenho=c_contagem, fundo=((255, 160, 190), (150, 40, 90)),
         fala="Três, dois, um... foi aos pulinhos? Agora segue o seu dedo: lisinho!"),
    dict(tipo="fato", titulo="2 MOTORES", desenho=c_nome, fundo=((120, 160, 255), (30, 40, 130)),
         fala="Sem alvo andando, o olho só dá saltos. O dedo liga outro motor!"),
    dict(tipo="cta", titulo="PULINHOS?", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! E lembra..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "olho_pulinhos.mp4"))
