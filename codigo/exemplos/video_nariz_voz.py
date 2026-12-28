"""Faz o teste: tapa o nariz e fala "minha mãe mandou" — sai algo como "bidha bãe badou" (CIÊNCIA BIZARRA #81).
VAGA OUTLIER (estratégia de 28/12): família BOCA E VOZ (como "fala MAMÃE sem encostar os lábios", 2.184 views), com um
teste NOVO. Sozinho e sem objeto, contagem 3-2-1, sem risco.
Fatos: M, N (e NH) são consoantes nasais: o ar sai pelo nariz; sem esse ar (fala hiponasal, como no nariz entupido) elas
soam como as orais do mesmo lugar: /m/ como /b/, /n/ como /d/ (ASHA, Practice Portal "Resonance Disorders":
denasalização "/b/ for /m/, /d/ for /n/"; Wikipedia "Nasal voice": hiponasal = falta de ar nasal, como na congestão).
Diferente do vídeo do cantarolar (12/12), em que o som de boca fechada morre: aqui as letras trocam."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O

SERIE = "CIÊNCIA BIZARRA #81"
F1 = (255, 150, 170); F2 = (170, 30, 80)
PELE = (175, 115, 80); PELE2 = (140, 85, 55); CABELO = (25, 20, 20); BLUSA = (250, 200, 60)
BALAO = (255, 255, 255); AR = (140, 220, 255)


def etiqueta(d): rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d): rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def el(d, cx, cy, rx, ry, cor, w=7, o=O):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=cor, outline=o if w else None, width=w)


def rosto(d, cx, cy, s, T, tapa=True, fala=0.0, careta=False):
    """Rosto de frente; tapa=True mostra os dedos apertando o nariz; fala (0..1) abre a boca."""
    w = max(5, int(8 * s))
    d.rounded_rectangle([cx - 190 * s, cy + 175 * s, cx + 190 * s, cy + 400 * s], radius=int(90 * s), fill=BLUSA, outline=O, width=w)
    d.rectangle([cx - 45 * s, cy + 140 * s, cx + 45 * s, cy + 200 * s], fill=PELE)
    el(d, cx, cy, 150 * s, 180 * s, PELE, w)
    # cabelo cacheado em cima
    for i in range(9):
        a = math.pi + i / 8 * math.pi
        el(d, cx + math.cos(a) * 140 * s, cy - 60 * s + math.sin(a) * 150 * s, 48 * s, 48 * s, CABELO, 0)
    for k in (-1, 1):
        el(d, cx + k * 152 * s, cy + 15 * s, 22 * s, 36 * s, PELE, w)
    for k in (-1, 1):
        ex, ey = cx + k * 58 * s, cy - 5 * s
        if careta:
            d.arc([ex - 22 * s, ey - 10 * s, ex + 22 * s, ey + 20 * s], 200, 340, fill=O, width=w)
        else:
            el(d, ex, ey, 18 * s, 20 * s, (255, 255, 255), max(3, w - 3)); el(d, ex, ey + 3 * s, 9 * s, 10 * s, O, 0)
    # nariz
    el(d, cx, cy + 55 * s, 28 * s, 22 * s, PELE2, max(3, w - 3))
    # boca
    by = cy + 115 * s
    ab = 8 + 30 * fala
    el(d, cx, by, 40 * s, ab * s, (150, 40, 50), max(3, w - 3))
    if tapa:
        # mão de baixo, polegar e indicador apertando o nariz
        d.rounded_rectangle([cx + 40 * s, cy + 120 * s, cx + 180 * s, cy + 300 * s], radius=int(50 * s), fill=PELE2, outline=O, width=w)
        for k, xx in ((-1, cx - 30 * s), (1, cx + 30 * s)):
            d.line([(cx + 70 * s, cy + 150 * s), (xx, cy + 70 * s), (xx, cy + 35 * s)], fill=O, width=int(44 * s), joint="curve")
            d.line([(cx + 70 * s, cy + 150 * s), (xx, cy + 70 * s), (xx, cy + 35 * s)], fill=PELE2, width=int(30 * s), joint="curve")


def balao(d, x, y, txt, tam, cor=O, borda=O, fundo=BALAO, larg=820):
    d.rounded_rectangle([x - larg / 2, y - 70, x + larg / 2, y + 70], radius=50, fill=fundo, outline=borda, width=8)
    d.polygon([(x - 120, y + 62), (x - 60, y + 62), (x - 140, y + 140)], fill=fundo, outline=borda)
    d.line([(x - 118, y + 64), (x - 62, y + 64)], fill=fundo, width=10)
    rotulo(d, x, y, txt, tam, AMARELO)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    rosto(d, 540, 900, 1.1, T, tapa=True, fala=abs(math.sin(T * 5)))
    if label:
        k = pop(min(1, max(0, t - .2) / .5))
        if k > .05: balao(d, 540, 575, "\"MINHA MÃE MANDOU\"", int(54 * k) + 1, fundo=(60, 30, 90))
        k = pop(min(1, max(0, t - .6) / .5))
        if k > .05: rotulo(d, 540, 1245, "TAPA O NARIZ E FALA!", int(56 * k) + 1, AMARELO)


def c_contagem(d, img, t, T):
    selo(d)
    if t < 1.5:
        n = 3 - int(t / .5); u = (t % .5) / .5
        rotulo(d, 540, 850, str(max(1, n)), int(380 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    u = t - 1.5
    rosto(d, 540, 960, 1.0, T, tapa=True, fala=abs(math.sin(T * 6)) * (u < 2.0), careta=u > 2.0)
    k = pop(min(1, u / .4))
    if k > .05: balao(d, 540, 590, "\"BIDHA BÃE BADOU?!\"", int(54 * k) + 1, fundo=(60, 30, 90))
    k = pop(min(1, max(0, u - 1.4) / .4))
    if k > .05:
        rotulo(d, 200, 1240, "M VIRA B", int(56 * k) + 1, (255, 255, 255))
        rotulo(d, 880, 1240, "N VIRA D", int(56 * k) + 1, (255, 255, 255))


def cabeca_lado(d, cx, cy, s, T, tapado=False):
    """Cabeça de perfil (olhando para a direita) com o caminho do ar: garganta -> nariz."""
    w = max(5, int(8 * s))
    el(d, cx, cy, 190 * s, 200 * s, PELE, w)
    d.chord([cx - 195 * s, cy - 205 * s, cx + 190 * s, cy + 40 * s], 160, 330, fill=CABELO)
    el(d, cx + 185 * s, cy + 10 * s, 45 * s, 35 * s, PELE, w)  # nariz
    d.rectangle([cx - 70 * s, cy + 150 * s, cx + 60 * s, cy + 300 * s], fill=PELE)
    d.line([(cx - 70 * s, cy + 170 * s), (cx - 70 * s, cy + 300 * s)], fill=O, width=w)
    d.line([(cx + 60 * s, cy + 180 * s), (cx + 60 * s, cy + 300 * s)], fill=O, width=w)
    el(d, cx + 80 * s, cy - 40 * s, 14 * s, 16 * s, O, 0)
    d.line([(cx + 130 * s, cy + 95 * s), (cx + 175 * s, cy + 95 * s)], fill=(150, 40, 50), width=max(6, w))  # boca fechada
    # caminho do ar
    pts = [(cx - 5 * s, cy + 290 * s), (cx - 5 * s, cy + 120 * s), (cx + 40 * s, cy + 30 * s), (cx + 170 * s, cy + 20 * s)]
    d.line(pts, fill=O, width=int(34 * s), joint="curve")
    d.line(pts, fill=AR, width=int(22 * s), joint="curve")
    u = (T * .8) % 1
    i = min(2, int(u * 3)); f = u * 3 - i
    px = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f; py = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
    if not tapado or i < 2:
        el(d, px, py, 16 * s, 16 * s, (255, 255, 255), 4)
    if tapado:
        x, y = cx + 205 * s, cy + 10 * s
        d.line([(x - 50, y - 50), (x + 50, y + 50)], fill=O, width=28); d.line([(x - 50, y - 50), (x + 50, y + 50)], fill=(235, 60, 60), width=16)
        d.line([(x + 50, y - 50), (x - 50, y + 50)], fill=O, width=28); d.line([(x + 50, y - 50), (x - 50, y + 50)], fill=(235, 60, 60), width=16)
    else:
        for r in (1, 2):
            rr = 40 * r
            d.arc([cx + 230 * s - rr, cy + 10 * s - rr, cx + 230 * s + rr, cy + 10 * s + rr], -50, 50, fill=AR, width=8)


def c_motivo(d, img, t, T):
    selo(d)
    tap = t > 2.6
    cabeca_lado(d, 470, 930, 1.05, T, tapado=tap)
    k = pop(min(1, max(0, t - .2) / .4))
    if k > .05:
        rotulo(d, 540, 560, "M E N: SOM DE NARIZ", int(56 * k) + 1, (255, 255, 255))
        rotulo(d, 860, 760, "O AR", int(48 * k) + 1, AR)
        rotulo(d, 860, 815, "SAI AQUI", int(48 * k) + 1, AR)
    if tap:
        k = pop(min(1, (t - 2.6) / .4))
        rotulo(d, 540, 645, "TAPOU: VIRA SOM DE BOCA", int(46 * k) + 1, AMARELO)
    k = pop(min(1, max(0, t - 4.6) / .4))
    if k > .05: rotulo(d, 540, 1245, "GRIPE DE MENTIRINHA!", int(56 * k) + 1, AMARELO)


def c_cta(d, img, t, T): g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="M VIRA B!", titulo_y=400, desenho=g_teste, fundo=(F1, F2),
         fala="Faz o teste: tapa o nariz e fala: minha mãe mandou!"),
    dict(tipo="fato", titulo="MUDOU?", desenho=c_contagem, fundo=((180, 240, 200), (30, 130, 90)),
         fala="Três, dois, um... saiu bidha bãe badou? Sem o nariz, o M vira quase um B, e o N quase um D!"),
    dict(tipo="fato", titulo="O MOTIVO", desenho=c_motivo, fundo=((190, 215, 255), (50, 80, 170)),
         fala="M e N são sons de nariz: o ar sai por ele. Tapou, vira som de boca, igual voz de nariz entupido. Gripe de mentirinha!"),
    dict(tipo="cta", titulo="M VIRA B!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(F1, F2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não mudou? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "nariz_voz.mp4"))
