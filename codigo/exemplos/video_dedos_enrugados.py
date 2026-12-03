"""Seus dedos enrugam na água de propósito (CIÊNCIA BIZARRA #17). ESTRATÉGIA DA SEMANA 30/11
(15–20 s, 1 fato + 1 virada, corpo humano/"você", selo visual sem fala, opinião da MAIA).
Fatos (Scientific American; Nature News 2013; National Geographic; PBS NewsHour): o enrugamento dos dedos na água
não é só a pele inchando: é controlado pelo sistema nervoso (simpático), que contrai os vasinhos sob a pele dos
dedos; desde os anos 1930 se sabe que dedos com o nervo cortado NÃO enrugam (hoje isso é até usado como teste de
função nervosa); a hipótese mais citada (Changizi 2011; Kareklas et al., Biology Letters 2013) é que os sulcos
ajudam a segurar coisas molhadas, como os sulcos de um pneu — ainda debatida (um estudo de 2014 não repetiu)."""
import math, sys
from motor import render, pop, ease, AMARELO, CIANO
from desenhos import rotulo, seta, brilhos, O
import idioma

SERIE = "CIÊNCIA BIZARRA #17"
AGUA1 = (40, 120, 170); AGUA2 = (8, 30, 50)
PELE = (240, 190, 150); PELE2 = (215, 160, 125); RUGA = (170, 110, 85)


def etiqueta(d):
    rotulo(d, 540, 300, SERIE, 44, CIANO)


def selo(d):
    rotulo(d, 540, 420, "SEGUE A MAIA +", 52, AMARELO)


def dedo(d, cx, cy, s, rugas=0.0, nervo=True):
    """Ponta de dedo vista de frente (polpa), na vertical. rugas 0..1."""
    w, h = 130 * s, 330 * s
    d.rounded_rectangle([cx - w, cy - h, cx + w, cy + h], radius=int(w), fill=PELE, outline=O, width=7)
    d.ellipse([cx - w * 0.75, cy - h * 0.95, cx + w * 0.75, cy - h * 0.35], fill=PELE2)
    n = int(rugas * 9)
    for i in range(n):
        y = cy - h * 0.8 + i * h * 0.17
        amp = 14 * s * rugas
        pts = [(cx - w * 0.8 + j * w * 0.2, y + (amp if j % 2 else -amp)) for j in range(9)]
        d.line(pts, fill=RUGA, width=int(6 * s))


def gotas(d, T, n=10):
    for i in range(n):
        f = (T * 0.6 + i * 0.1) % 1
        x = 120 + (i * 97) % 860
        y = 560 + f * 700
        d.ellipse([x - 12, y - 18, x + 12, y + 12], fill=(170, 220, 255), outline=O, width=3)


def g_dedo(d, img, t, T, label=True):
    etiqueta(d)
    gotas(d, T)
    r = ease(min(1, t / 1.2)) if label else 1.0
    dedo(d, 540, 900, 0.85, rugas=r)
    if label:
        k = pop(min(1, max(0, t - 0.5) / 0.5))
        if k > 0.05:
            rotulo(d, 540, 1240, "DE PROPÓSITO!", int(64 * k) + 1, AMARELO)


def c_nervo(d, img, t, T):
    selo(d)
    dedo(d, 340, 880, 0.75, rugas=1.0)
    # nervo (linha amarela) chegando ao dedo e vasinhos que apertam
    pulso = abs(math.sin(T * 4))
    d.line([(340, 1150), (340, 1260)], fill=AMARELO, width=10)
    for i in range(4):
        y = 720 + i * 90
        larg = 26 - 14 * pulso
        d.rounded_rectangle([600, y - larg / 2, 960, y + larg / 2], radius=10, fill=(220, 50, 60), outline=O, width=3)
    seta(d, 560, 880, 470, 880, cor=AMARELO)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 780, 640, "VASINHOS", int(48 * k) + 1, (255, 150, 150))
        rotulo(d, 780, 1100, "O NERVO APERTA", int(46 * k) + 1, AMARELO)
        rotulo(d, 780, 1170, "NÃO É ESPONJA", int(42 * k) + 1, (255, 255, 255))


def c_prova(d, img, t, T):
    # dois dedos: com nervo (enrugado) x nervo cortado (liso)
    dedo(d, 300, 830, 0.7, rugas=1.0)
    dedo(d, 780, 830, 0.7, rugas=0.0)
    d.line([(300, 1065), (300, 1180)], fill=AMARELO, width=9)
    d.line([(780, 1065), (780, 1105)], fill=AMARELO, width=9)
    d.line([(780, 1135), (780, 1180)], fill=AMARELO, width=9)
    d.line([(740, 1100), (820, 1140)], fill=(255, 90, 90), width=8)
    d.line([(740, 1140), (820, 1100)], fill=(255, 90, 90), width=8)
    k = pop(min(1, max(0, t - 0.3) / 0.5))
    if k > 0.05:
        rotulo(d, 300, 520, "NERVO OK", int(46 * k) + 1, (150, 255, 170))
        rotulo(d, 780, 520, "NERVO CORTADO", int(46 * k) + 1, (255, 120, 120))
        rotulo(d, 780, 1230, "NÃO ENRUGA!", int(46 * k) + 1, AMARELO)
    if t > 2.2:
        kk = pop(min(1, (t - 2.2) / 0.4))
        rotulo(d, 300, 1230, "PNEU DE CHUVA?", int(40 * kk) + 1, CIANO)


def c_cta(d, img, t, T):
    g_dedo(d, img, t, T, label=False)


CENAS = [
    dict(tipo="gancho", titulo="ENRUGOU!", titulo_y=400, desenho=g_dedo, fundo=(AGUA1, AGUA2),
         fala="Seus dedos enrugam na água de propósito!"),
    dict(tipo="fato", titulo="O NERVO", desenho=c_nervo, fundo=((110, 50, 80), (28, 10, 20)),
         fala="Não é a pele inchando: é o seu sistema nervoso apertando os vasinhos do dedo."),
    dict(tipo="fato", titulo="A PROVA", desenho=c_prova, fundo=((40, 80, 120), (10, 18, 32)),
         fala="Com o nervo cortado, o dedo não enruga. E deve ser pra segurar no molhado: pneu de chuva!"),
    dict(tipo="cta", titulo="ENRUGOU!", titulo_y=400, subtitulo="Segue a Maia +", subtitulo_y=520, desenho=c_cta,
         fundo=(AGUA1, AGUA2),
         fala="Segue a Maia: amanhã tem mais Ciência Bizarra! Porque seus dedos..."),
]

if __name__ == "__main__":
    print("duração:", render(CENAS, sys.argv[1] if len(sys.argv) > 1 else "dedos_enrugados.mp4"))
