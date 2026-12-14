"""Faz o teste: no espelho, olha pro seu olho esquerdo e depois pro direito — você nunca vê seus olhos se mexendo
(CIÊNCIA BIZARRA #40). ESTRATÉGIA DA SEMANA 14/12: avulso "FAZ O TESTE" feito com o PRÓPRIO CORPO (mexer os olhos
num espelho, não é ilusão de tela), instrução no 1º segundo, contagem 3-2-1, 15–20 s, opinião da MAIA, final em loop.
Fatos (Wikipedia "Saccadic masking"; Michael Bach "Saccadic Suppression"; O'Reilly "Mind Hacks" #17 "Glimpse the
Gaps in Your Vision"): durante o movimento rápido do olho (sacada) o cérebro suprime a visão, então no espelho você
não vê os próprios olhos se mexendo, mas outra pessoa olhando vê. Curiosidade, sem conselho de saúde."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, O
import idioma

SERIE = "CIÊNCIA BIZARRA #40"
ROSA1 = (215, 100, 200); ROSA2 = (50, 10, 62)
PELE = (240, 195, 160); CABELO = (60, 40, 30); PRATA = (200, 210, 225)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def olho(d, cx, cy, r, olhar=0.0, borrado=False):
    """olhar -1..1 = pupila pra esquerda/direita."""
    d.ellipse([cx - r, cy - r * 0.62, cx + r, cy + r * 0.62], fill=(255, 255, 255), outline=O, width=max(3, int(r * 0.1)))
    px = cx + olhar * r * 0.45
    if borrado:
        for k in range(5):
            x = cx + (-0.45 + 0.225 * k) * r
            d.ellipse([x - r * 0.3, cy - r * 0.3, x + r * 0.3, cy + r * 0.3], fill=(70, 130, 200, 90))
        return
    d.ellipse([px - r * 0.34, cy - r * 0.34, px + r * 0.34, cy + r * 0.34], fill=(70, 130, 200), outline=O, width=max(2, int(r * 0.06)))
    d.ellipse([px - r * 0.16, cy - r * 0.16, px + r * 0.16, cy + r * 0.16], fill=O)
    d.ellipse([px - r * 0.14, cy - r * 0.27, px - r * 0.02, cy - r * 0.15], fill=(255, 255, 255))


def rosto(d, cx, cy, s, olhar=0.0, borrado=False):
    w = max(3, int(7 * s))
    d.ellipse([cx - 210 * s, cy - 250 * s, cx + 210 * s, cy + 140 * s], fill=CABELO, outline=O, width=w)
    d.ellipse([cx - 170 * s, cy - 190 * s, cx + 170 * s, cy + 210 * s], fill=PELE, outline=O, width=w)
    d.chord([cx - 175 * s, cy - 215 * s, cx + 175 * s, cy - 20 * s], 180, 360, fill=CABELO)
    for sx in (-1, 1):
        olho(d, cx + sx * 75 * s, cy + 10 * s, 52 * s, olhar, borrado)
        d.line([(cx + sx * 40 * s, cy - 55 * s), (cx + sx * 110 * s, cy - 62 * s)], fill=O, width=w)
    d.line([(cx, cy + 40 * s), (cx - 14 * s, cy + 100 * s), (cx + 8 * s, cy + 104 * s)], fill=O, width=w)
    d.arc([cx - 55 * s, cy + 110 * s, cx + 55 * s, cy + 165 * s], 20, 160, fill=O, width=w)


def espelho(d, cx, cy, s):
    d.ellipse([cx - 290 * s, cy - 360 * s, cx + 290 * s, cy + 360 * s], fill=PRATA, outline=O, width=10)
    d.ellipse([cx - 255 * s, cy - 325 * s, cx + 255 * s, cy + 325 * s], fill=(190, 225, 245), outline=O, width=6)
    d.line([(cx + 120 * s, cy - 250 * s), (cx + 200 * s, cy - 140 * s)], fill=(255, 255, 255), width=12)


def pulo(T):
    """Olhar que salta entre esquerda e direita (sacadas rápidas)."""
    f = (T * 0.8) % 1
    return -1 if f < 0.45 else (1 if 0.55 <= f else -1 + 2 * (f - 0.45) / 0.1)


def g_teste(d, img, t, T, label=True):
    etiqueta(d)
    espelho(d, 540, 870, 0.95)
    rosto(d, 540, 870, 0.95, olhar=pulo(T))
    if label:
        k = pop(min(1, max(0, t - 0.3) / 0.5))
        if k > 0.05:
            rotulo(d, 640, 1235, "OLHA UM OLHO, DEPOIS O OUTRO", int(42 * k) + 1, AMARELO)


def c_mexeu(d, img, t, T):
    selo(d)
    if t < 1.6:
        n = 3 - int(t / 0.53)
        u = (t % 0.53) / 0.53
        rotulo(d, 540, 820, str(max(1, n)), int(320 * pop(min(1, u * 2.5))) + 1, AMARELO, traduzir=False)
        return
    # você no espelho (olhos "parados") x quem está do lado (vê mexer)
    for cx, s, lab, cor, mexe in ((300, 0.62, "VOCÊ: NÃO VÊ", (255, 255, 255), False),
                                  (790, 0.62, "OUTRO: VÊ", AMARELO, True)):
        d.rounded_rectangle([cx - 230, 560, cx + 230, 1130], radius=36, fill=(255, 242, 246), outline=O, width=6)
        rosto(d, cx, 830, s, olhar=pulo(T) if mexe else (-1 if (T * 0.8) % 1 < 0.5 else 1))
        if mexe:
            seta(d, cx - 70, 640, cx + 70, 640, CIANO, 8)
        rotulo(d, cx, 1080, lab, 40, cor)
    k = pop(min(1, max(0, t - 1.8) / 0.4))
    if k > 0.05:
        rotulo(d, 540, 1225, "OS OLHOS PULAM ESCONDIDO!", int(46 * k) + 1, AMARELO)


def c_apagao(d, img, t, T):
    selo(d)
    f = (T * 0.8) % 1
    mov = 0.45 <= f < 0.55
    # tela do cérebro: liga/desliga junto com o pulo do olho
    d.rounded_rectangle([170, 560, 910, 900], radius=30, fill=(20, 20, 30) if mov else (190, 225, 245), outline=O, width=8)
    if mov:
        rotulo(d, 540, 730, "APAGADO", 70, (255, 90, 90))
    else:
        rosto(d, 540, 760, 0.5, olhar=pulo(T))
    olho(d, 540, 1060, 110, olhar=pulo(T))
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 540, 960, "NO PULO DO OLHO, O CÉREBRO DESLIGA", int(38 * k) + 1, (255, 255, 255))
    k2 = pop(min(1, max(0, t - 2.4) / 0.5))
    if k2 > 0.05:
        rotulo(d, 540, 1225, "CENSURA AO VIVO!", int(56 * k2) + 1, AMARELO)


def c_cta(d, img, t, T):
    g_teste(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="NO ESPELHO", titulo_y=400, desenho=g_teste, fundo=(ROSA1, ROSA2),
         fala="Faz isso agora: no espelho, olha pra um olho, depois pro outro!"),
    dict(tipo="fato", titulo="MEXEU?", desenho=c_mexeu, fundo=((110, 130, 240), (14, 18, 70)),
         fala="Três, dois, um... Você não vê seus olhos mexendo! Quem tá do lado vê."),
    dict(tipo="fato", titulo="O APAGÃO", desenho=c_apagao, fundo=((150, 150, 165), (24, 24, 34)),
         fala="É que o cérebro desliga a visão no pulo do olho. Censura ao vivo!"),
    dict(tipo="cta", titulo="NO ESPELHO", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520,
         desenho=c_cta, fundo=(ROSA1, ROSA2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Não acredita? Então..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "espelho_olhos.mp4"))
